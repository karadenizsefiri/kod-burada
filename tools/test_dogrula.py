#!/usr/bin/env python3
"""dogrula.py öz sınaması: deponun kopyasını bilerek bozar, her hatanın yakalandığını denetler.

Kullanım: python tools/test_dogrula.py
"""
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

KOK = pathlib.Path(__file__).resolve().parent.parent
# sürüm her güncellemede arttığı için beklenen değer CHANGELOG'dan okunur
IMAMOGLU = re.search(r"^## (v\.\d+\.\d+)", (KOK / "skills/imamoglu/CHANGELOG.md").read_text(encoding="utf-8"), re.M)[1]
# (dosya, eski, yeni, çıktıda beklenen) ; eski None ise sona eklenir, yeni None ise dosya silinir
BOZMALAR = [
    ("skills/ongun/evals/vakalar.md", "", None, "zorunlu dosya yok: evals/vakalar.md"),
    ("skills/ozkan/SKILL.md", "name: ozkan", "name: baska", "frontmatter `name`"),
    ("skills/sirbistan/CHANGELOG.md", "## v.1.1", "## v.1.10", "ikinci sayı 1-9"),
    ("skills/imamoglu/SKILL.md", IMAMOGLU, "v.9.9", f"sürüm {IMAMOGLU} olmalı"),
    ("README.md", None, "\n[x](yok.md)\n", "bozuk bağlantı: yok.md"),
    ("README.md", None, "\n[x](#olmayan-baslik)\n", "başlık çapası yok: #olmayan-baslik"),
    ("skills/ongun/SKILL.md", None, "\n[x](../../README.md)\n", "skill klasörü dışına"),
    ("skills/ongun/SKILL.md", None, "\n`model/YOK-BOYLE.md`\n", "anılan dosya skill içinde yok"),
    ("skills/imamoglu/SKILL.md", None, "\nBkz. HE999.\n", "tanımsız kart atfı: HE999"),
    ("skills/imamoglu/model/KARSI-MAHALLE.md", None, "\n### KM99. Kaynaksız iddia\nHer zaman işe yarar.\n",
     "KM99 kartında kaynak"),
    ("kur.sh", 'sirbistan imamoglu"', 'sirbistan"', "skill listesi"),
    ("kur.ps1", None, "bom", "BOM olmamalı"),
    ("CONTRIBUTING.md", None, "\nC:\\Users\\ornek\\not.txt\n", "kişisel yol"),
]


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    kacan = []
    for dosya, eski, yeni, beklenen in BOZMALAR:
        with tempfile.TemporaryDirectory() as gecici:
            kopya = pathlib.Path(gecici, "depo")
            shutil.copytree(KOK, kopya, ignore=shutil.ignore_patterns(".git", "__pycache__"))
            yol = kopya / dosya
            if yeni is None:
                yol.unlink()
            elif yeni == "bom":
                yol.write_bytes(b"\xef\xbb\xbf" + yol.read_bytes())
            else:
                metin = yol.read_bytes().decode("utf-8")
                assert eski is None or eski in metin, (dosya, eski)
                metin = metin + yeni if eski is None else metin.replace(eski, yeni, 1)
                yol.write_bytes(metin.encode("utf-8"))
            sonuc = subprocess.run([sys.executable, str(kopya / "tools/dogrula.py")],
                                   capture_output=True, encoding="utf-8")
            if sonuc.returncode != 1 or beklenen not in sonuc.stdout:
                kacan.append(f"{dosya}: '{beklenen}' yakalanmadı\n{sonuc.stdout}{sonuc.stderr}")
    print("\n".join(kacan) or f"{len(BOZMALAR)} bozmanın hepsi yakalandı.")
    return 1 if kacan else 0


if __name__ == "__main__":
    sys.exit(main())
