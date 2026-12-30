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
$url = if ($env:KOD_BURADA_URL) { $env:KOD_BURADA_URL } else { 'https://github.com/karadenizsefiri/kod-burada/archive/refs/heads/main.zip' }
$kok = if ($env:CLAUDE_CONFIG_DIR) { $env:CLAUDE_CONFIG_DIR } else { Join-Path $HOME '.claude' }

if ($Skill -contains 'hepsi') { $Skill = $skills }
$bilinmeyen = $Skill | Where-Object { $skills -notcontains $_ }
if (-not $Skill -or $bilinmeyen) { throw 'Kullanım: kur.ps1 <ongun | ozkan | sirbistan | imamoglu | hepsi> [-Guncelle]' }

$tmp = Join-Path ([IO.Path]::GetTempPath()) ('kod-burada-' + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Force $tmp | Out-Null
try {
    [Net.ServicePointManager]::SecurityProtocol = [Net.ServicePointManager]::SecurityProtocol -bor [Net.SecurityProtocolType]::Tls12
    Invoke-WebRequest -UseBasicParsing $url -OutFile (Join-Path $tmp 'depo.zip')
    Expand-Archive (Join-Path $tmp 'depo.zip') (Join-Path $tmp 'depo')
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
