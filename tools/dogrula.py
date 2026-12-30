#!/usr/bin/env python3
"""Depo doğrulaması: zorunlu dosyalar, sürüm, bağlantılar, kart atıfları, kaynak izi, kurulum betikleri.

Kullanım: python tools/dogrula.py   (sorun varsa çıkış kodu 1; yalnız standart kütüphane)
Kaynağın doğru olduğunu değil, gösterildiğini denetler. Dış bağlantılara istek atmaz.
"""
import collections
import pathlib
import re
import sys
import unicodedata
from urllib.parse import unquote

KOK = pathlib.Path(__file__).resolve().parent.parent
SKILLS = sorted(p for p in (KOK / "skills").iterdir() if p.is_dir())
ZORUNLU = ("SKILL.md", "CHANGELOG.md", "model/MODEL.md", "evals/vakalar.md")

SURUM = re.compile(r"\bv\.(\d+)\.(\d+)\b")
BAGLANTI = re.compile(r"\]\(\s*<?([^)>\s]+)>?(?:\s+\"[^\"]*\")?\s*\)|\b(?:src|href)=\"([^\"]+)\"")
DOSYA_ADI = re.compile(r"(?<![\w/.-])((?:model/|evals/)?[A-ZÇĞİÖŞÜ][A-ZÇĞİÖŞÜ-]{3,}\.md|(?:model|evals)/[\w-]+\.md)\b")
KOD = re.compile(r"(?<![\w-])([A-ZÇĞİÖŞÜ]{1,3}-?\d{1,3})(?![\w])")
# tanım: satır başında başlık, tablo hücresi, liste öğesi ya da kalın yazı
TANIM = re.compile(r"^\s*(?:\|\s*|#{1,6}\s+|[-*+]\s+|\d+\.\s+|>\s*)?(?:\*\*|`|\[)?([A-ZÇĞİÖŞÜ]{1,3}-?\d{1,3})\b")
KART = re.compile(r"^(#{2,4})\s+`?([A-ZÇĞİÖŞÜ]{1,3}\d{2,3})\b")
# kaynak izi: bağlantı, etiket, tarih, (yıl), #not, başka karta ya da model dosyasına atıf
IZ = re.compile(r"https?://|\[[A-ZÇĞİÖŞÜ]{3,}|\d{2}\.\d{2}\.20\d{2}|\((?:19|20)\d{2}\)|(?<!\w)#\d+|\b[A-ZÇĞİÖŞÜ]{2}\d{2}\b|[A-Z-]{4,}\.md")
KISISEL = re.compile(r"[A-Za-z]:\\+Users\\+(?!<)\w|/(?:Users|home)/(?!<)[a-z]\w+|[\w.+-]+@(?:gmail|hotmail|outlook|yahoo|icloud)\.\w+")
# kart kodu biçiminde olup kart olmayanlar: yayın adları, belge ve örnek kodları
KOD_DISI = {"*": {"T24", "P24"}, "ongun": {"Ş20"}, "sirbistan": {"K01"}}

sorunlar = []


def sorun(yol, mesaj, satir=None):
    yer = yol.relative_to(KOK).as_posix() + (f":{satir}" if satir else "")
    sorunlar.append(f"{yer}: {mesaj}")


def oku(yol):
    return yol.read_text(encoding="utf-8")


def md_dosyalari(dizin):
    return [p for p in sorted(dizin.rglob("*.md")) if ".git" not in p.relative_to(KOK).parts
            and "ciktilar" not in p.parts]  # ham sınama çıktıları olduğu gibi saklanır


def kodsuz(metin):
    """Kod bloklarını ve satır içi kodu boşaltır; satır sayısı korunur."""
    metin = re.sub(r"^```.*?^```", lambda m: "\n" * m[0].count("\n"), metin, flags=re.M | re.S)
    return re.sub(r"`[^`\n]*`", "", metin)


def capalar(yol):
    sayac, sonuc = collections.Counter(), set()
    metin = re.sub(r"^```.*?^```", "", oku(yol), flags=re.M | re.S)
    for baslik in re.findall(r"^#{1,6}\s+(.+?)\s*#*$", metin, flags=re.M):
        duz = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", baslik).replace("`", "").replace("*", "")
        slug = "".join(c for c in duz.lower()
                       if c.isalnum() or c in "-_ " or unicodedata.category(c)[0] == "M").replace(" ", "-")
        sonuc.add(f"{slug}-{sayac[slug]}" if sayac[slug] else slug)
        sayac[slug] += 1
    sonuc.update(re.findall(r"<a\s+(?:id|name)=\"([^\"]+)\"", metin))
    return sonuc


def zorunlu_dosyalar(skill):
    for ad in ZORUNLU:
        if not (skill / ad).is_file():
            sorun(skill, f"zorunlu dosya yok: {ad}")
    giris = skill / "SKILL.md"
    if giris.is_file():
        on = re.match(r"---\r?\n(.*?)\r?\n---", oku(giris), flags=re.S)
        alan = dict(re.findall(r"^(\w+):[ \t]*(.*)$", on[1], flags=re.M)) if on else {}
        if alan.get("name", "").strip() != skill.name:
            sorun(giris, f"frontmatter `name` klasör adıyla aynı olmalı: {skill.name}")
        if not alan.get("description", "").strip():
            sorun(giris, "frontmatter `description` boş")


def surum(skill):
    gunluk = skill / "CHANGELOG.md"
    if not gunluk.is_file():
        return
    liste = [(int(x), int(y)) for x, y in re.findall(r"^## v\.(\d+)\.(\d+)\b", oku(gunluk), flags=re.M)]
    if not liste:
        return sorun(gunluk, "`## v.X.Y` başlığı yok")
    for x, y in liste:
        if not 1 <= y <= 9:
            sorun(gunluk, f"v.{x}.{y}: ikinci sayı 1-9 olmalı (v.1.9 sonrası v.2.1)")
    for (yx, yy), (ex, ey) in zip(liste, liste[1:]):
        beklenen = (ex, ey + 1) if ey < 9 else (ex + 1, 1)
        if (yx, yy) != beklenen:
            sorun(gunluk, f"v.{ex}.{ey} sonrası v.{beklenen[0]}.{beklenen[1]} olmalı, v.{yx}.{yy} yazılmış")
    guncel = liste[0]

    def denetle(yol, satir_no, satir, zorunlu):
        bulunan = [(int(x), int(y)) for x, y in SURUM.findall(satir)]
        if (zorunlu and not bulunan) or any(b != guncel for b in bulunan):
            sorun(yol, f"sürüm v.{guncel[0]}.{guncel[1]} olmalı (CHANGELOG en üst başlığı)", satir_no)

    for ad, zorunlu in (("SKILL.md", True), ("model/MODEL.md", False), ("README.md", False)):
        yol = skill / ad
        if yol.is_file():
            for n, satir in enumerate(oku(yol).splitlines(), 1):
                if satir.startswith("# "):
                    denetle(yol, n, satir, zorunlu)
                    break
    kok = KOK / "README.md"
    basliklar = (f"| `{skill.name}`:", f"### `skills/{skill.name}/`:")
    bulunan = 0
    for n, satir in enumerate(oku(kok).splitlines(), 1):
        if satir.startswith(basliklar):
            bulunan += 1
            denetle(kok, n, satir, True)
    if bulunan < 2:
        sorun(kok, f"{skill.name}: tablo satırı ve `### skills/{skill.name}/` başlığı gerekli")


def baglantilar():
    for yol in md_dosyalari(KOK):
        skill = next((s for s in SKILLS if yol.is_relative_to(s)), None)
        for n, satir in enumerate(kodsuz(oku(yol)).split("\n"), 1):
            for m in BAGLANTI.finditer(satir):
                hedef = m[1] or m[2]
                if re.match(r"[a-z][a-z0-9+.-]*:|//", hedef, flags=re.I):
                    continue
                dosya, _, capa = hedef.partition("#")
                varis = (yol.parent / unquote(dosya)).resolve() if dosya else yol
                if not varis.exists():
                    sorun(yol, f"bozuk bağlantı: {hedef}", n)
                    continue
                # kurulum yalnız skill klasörünü kopyalar: giriş ve model dosyaları dışarı çıkamaz
                if skill and (yol.name == "SKILL.md" or "model" in yol.parts) and not varis.is_relative_to(skill):
                    sorun(yol, f"bağlantı skill klasörü dışına çıkıyor: {hedef}", n)
                if capa and varis.suffix == ".md" and unquote(capa) not in capalar(varis):
                    sorun(yol, f"başlık çapası yok: {hedef}", n)


def dosya_adlari(skill):
    var = {p.name for p in skill.rglob("*.md")}
    for yol in md_dosyalari(skill):
        for n, satir in enumerate(oku(yol).splitlines(), 1):
            for ad in DOSYA_ADI.findall(re.sub(r"https?://\S+", "", satir)):
                if not ((skill / ad).is_file() or ad in var):
                    sorun(yol, f"anılan dosya skill içinde yok: {ad}", n)


def kart_atiflari(skill):
    tanim, anilan = set(), {}
    for yol in md_dosyalari(skill):
        for n, satir in enumerate(oku(yol).splitlines(), 1):
            satir = re.sub(r"https?://\S+", "", satir)
            if m := TANIM.match(satir):
                tanim.add(m[1])
            for kod in KOD.findall(satir):
                anilan.setdefault(kod, (yol, n))
    onek = collections.Counter(re.sub(r"\d", "", k) for k in tanim)
    disi = KOD_DISI["*"] | KOD_DISI.get(skill.name, set())
    for kod, (yol, n) in sorted(anilan.items()):
        # en az 5 kartı tanımlı önekler kart ailesi sayılır
        if kod not in tanim and kod not in disi and onek[re.sub(r"\d", "", kod)] >= 5:
            sorun(yol, f"tanımsız kart atfı: {kod}", n)


def kaynak_izi(skill):
    for yol in sorted((skill / "model").glob("*.md")):
        satirlar = oku(yol).splitlines()
        for i, satir in enumerate(satirlar):
            m = KART.match(satir)
            if not m:
                continue
            j = i + 1
            while j < len(satirlar) and not re.match(r"#{1,%d}\s" % len(m[1]), satirlar[j]):
                j += 1
            # kartın kendi kodu iz sayılmaz
            if not IZ.search("\n".join([satir.replace(m[2], "", 1), *satirlar[i + 1:j]])):
                sorun(yol, f"{m[2]} kartında kaynak, etiket ya da atıf yok", i + 1)


def kurulum_betikleri():
    adlar = {s.name for s in SKILLS}
    sh, ps = KOK / "kur.sh", KOK / "kur.ps1"
    for yol, desen in ((sh, r'^SKILLS="([^"]+)"'), (ps, r"^\$skills = (.+)$")):
        m = re.search(desen, oku(yol), flags=re.M)
        if not m or set(re.findall(r"[a-z][a-z-]*", m[1])) != adlar:
            sorun(yol, f"skill listesi skills/ ile aynı olmalı: {', '.join(sorted(adlar))}")
    if ps.read_bytes().startswith(b"\xef\xbb\xbf"):
        sorun(ps, "BOM olmamalı (tek komutla kurulum bozulur)")
    if b"\r\n" in sh.read_bytes() and "eol=lf" not in oku(KOK / ".gitattributes"):
        sorun(sh, "CRLF satır sonu: .gitattributes `eol=lf` istemeli")


def kisisel_iz():
    for yol in sorted(KOK.rglob("*")):
        # tools/ kalıbın kendisini ve bozma örneklerini içerir
        if {".git", "tools"} & set(yol.relative_to(KOK).parts) or not yol.is_file():
            continue
        if yol.suffix in {".md", ".sh", ".ps1", ".py", ".yml", ".svg"}:
            for n, satir in enumerate(oku(yol).splitlines(), 1):
                if m := KISISEL.search(satir):
                    sorun(yol, f"kişisel yol ya da e-posta: {m[0]}", n)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    for skill in SKILLS:
        zorunlu_dosyalar(skill)
        surum(skill)
        dosya_adlari(skill)
        kart_atiflari(skill)
        kaynak_izi(skill)
    baglantilar()
    kurulum_betikleri()
    kisisel_iz()
    for s in sorunlar:
        print(s)
    print(f"{len(SKILLS)} skill denetlendi, {len(sorunlar)} sorun.")
    return 1 if sorunlar else 0


if __name__ == "__main__":
    sys.exit(main())
