# Kod Burada kurulumu: .\kur.ps1 <skill...|hepsi> [-Guncelle]
param(
    [Parameter(ValueFromRemainingArguments = $true)][string[]]$Skill,
    [switch]$Guncelle
)
# BOM bilerek yok (tek komutu bozar). PowerShell 5.1 yerel dosyayı ANSI okur, UTF-8 olarak yeniden çalıştırılır.
if ($PSCommandPath -and 'ı'.Length -ne 1) {
    & ([scriptblock]::Create([IO.File]::ReadAllText($PSCommandPath, [Text.Encoding]::UTF8))) @PSBoundParameters
    return
}
$ErrorActionPreference = 'Stop'
$ProgressPreference = 'SilentlyContinue'

$skills = 'ongun', 'ozkan', 'sirbistan', 'imamoglu'
$depoAdi = 'karadenizsefiri/kod-burada'
$url = $env:KOD_BURADA_URL
$kok = if ($env:CLAUDE_CONFIG_DIR) { $env:CLAUDE_CONFIG_DIR } else { Join-Path $HOME '.claude' }

if ($Skill -contains 'hepsi') { $Skill = $skills }
$bilinmeyen = $Skill | Where-Object { $skills -notcontains $_ }
if (-not $Skill -or $bilinmeyen) { throw 'Kullanım: kur.ps1 <ongun | ozkan | sirbistan | imamoglu | hepsi> [-Guncelle]' }

[Net.ServicePointManager]::SecurityProtocol = [Net.ServicePointManager]::SecurityProtocol -bor [Net.SecurityProtocolType]::Tls12

# main değil son sürüm kurulur. API yerine yönlendirme: oran sınırı yok.
if (-not $url) {
    $son = ''
    try {
        # WebRequest: son adres 5.1 ve 7'de aynı özellikten okunur.
        $istek = [Net.WebRequest]::Create("https://github.com/$depoAdi/releases/latest")
        $istek.Method = 'HEAD'
        $yanit = $istek.GetResponse()
        $son = $yanit.ResponseUri.AbsoluteUri
        $yanit.Close()
    }
    catch { Write-Verbose "$_" }
    if ($son -cnotmatch '/releases/tag/(v\.?[0-9][0-9.]*)\z') {
        throw "Son sürüm etiketi çözülemedi (https://github.com/$depoAdi/releases/latest). Bağlantınızı denetleyip yeniden deneyin."
    }
    $etiket = $Matches[1]
    Write-Host "Sürüm etiketi: $etiket"
    $url = "https://codeload.github.com/$depoAdi/tar.gz/refs/tags/$etiket"
}

$tmp = Join-Path ([IO.Path]::GetTempPath()) ('kod-burada-' + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Force $tmp | Out-Null
try {
    Invoke-WebRequest -UseBasicParsing $url -OutFile (Join-Path $tmp 'depo.tar.gz')
    New-Item -ItemType Directory (Join-Path $tmp 'depo') | Out-Null
    # Göreli yollar: PATH'te GNU tar varsa "C:" önekini uzak makine sanıyor.
    Push-Location $tmp
    try { tar -xzf depo.tar.gz -C depo; if ($LASTEXITCODE) { throw 'Arşiv açılamadı.' } }
    finally { Pop-Location }
    $depo = (Get-ChildItem (Join-Path $tmp 'depo') -Directory | Select-Object -First 1).FullName

    foreach ($ad in ($skills | Where-Object { $Skill -contains $_ })) {
        $kaynak = Join-Path $depo "skills/$ad"
        $hedef = Join-Path $kok "skills/$ad"
        if (-not (Test-Path (Join-Path $kaynak 'SKILL.md'))) { throw "Arşivde bulunamadı: $ad" }
        if (Test-Path $hedef) {
            if (-not $Guncelle) { Write-Host "$ad zaten kurulu, dokunulmadı (güncellemek için -Guncelle)."; continue }
            # Yedek skills/ dışında durur, yoksa ikinci bir skill olarak yüklenir.
            $yedek = Join-Path $kok "skills-yedek/$ad-$(Get-Date -Format yyyyMMdd-HHmmss)"
            New-Item -ItemType Directory -Force (Split-Path $yedek) | Out-Null
            Move-Item $hedef $yedek
            Write-Host "Eski kopya: $yedek"
        }
        New-Item -ItemType Directory -Force (Split-Path $hedef) | Out-Null
        Copy-Item -Recurse $kaynak $hedef
        $surum = (Select-String -Path (Join-Path $hedef 'CHANGELOG.md') -Pattern '^## (v\.\d\.\d)' | Select-Object -First 1).Matches[0].Groups[1].Value
        Write-Host "$ad $surum kuruldu: $hedef"
    }
}
finally { Remove-Item -Recurse -Force $tmp }
