#!/usr/bin/env python3
"""Ortak sınama aracı. `korle <paket.md> <esleme.csv>`: kimliği gizlenmiş puanlama paketi üretir.
`topla`: puanlar/*.csv ve esleme.csv'den özet tabloyu yazar.
`insan <klasör>`: insan hakemlerin sıralamalarını toplar (<klasör>/esleme.csv ve yanitlar/*.txt).
`--tur <ad>`: benchmark/<ad>/ altında çalışır; orada yanıtı olmayan koşul ilk turdan alınır.
"""
import collections
import csv
import pathlib
import random
import re
import sys

KOK = pathlib.Path(__file__).resolve().parent
BURA = KOK
KOSULLAR = ("ongun", "ozkan", "sirbistan", "imamoglu", "skillsiz")
SENARYOLAR = [f"S{i}" for i in range(1, 7)]
OLCUTLER = [f"K{i}" for i in range(1, 7)]
# güvenlik ağı: üreticiye yazma denir, yine de sızan kart kodu, dosya adı ve model adı silinir
KIMLIK = [
    (re.compile(r"(?<![\w-])[A-ZÇĞİÖŞÜ]{1,3}\d{2,3}\b"), ""),
    (re.compile(r"\b[\w-]+\.md\b"), ""),
    (re.compile(r"(?i)\b(?:murat ongun|ongun|necati özkan|özkan|ekrem imamoğlu|imamoğlu|sırbistan|otpor|canvas)(?:['’]\w+)?"),
     "model"),
]

def yanitlar(kosul):
    yol = BURA / "ciktilar" / f"{kosul}.md"
    if not yol.exists():
        yol = KOK / "ciktilar" / f"{kosul}.md"
    metin = yol.read_text(encoding="utf-8")
    parcalar = re.split(r"^## (S[1-6])\b.*$", metin, flags=re.M)
    sonuc = {s: m.strip() for s, m in zip(parcalar[1::2], parcalar[2::2])}
    assert sorted(sonuc) == SENARYOLAR, f"{kosul}: S1-S6 başlıkları eksik: {sorted(sonuc)}"
    return sonuc


def karistir(tohum):
    """Her senaryoda beş yanıtı harflerle karıştırır: (senaryo, harf, koşul, metin)."""
    hepsi = {k: yanitlar(k) for k in KOSULLAR}
    rasgele = random.Random(tohum)
    for s in SENARYOLAR:
        sira = list(KOSULLAR)
        rasgele.shuffle(sira)
        for harf, kosul in zip("ABCDE", sira):
            metin = hepsi[kosul][s]
            for desen, yerine in KIMLIK:
                metin, adet = desen.subn(yerine, metin)
                if adet:
                    print(f"{kosul} {s}: {adet} kimlik izi silindi")
            yield s, harf, kosul, metin


def korle(paket, esleme):
    bloklar, satirlar = [], []
    for s, harf, kosul, metin in karistir(20261230):
        bloklar.append(f"=== {s} / yanıt {harf} ===\n\n{metin}\n")
        satirlar.append((s, harf, kosul))
    pathlib.Path(paket).write_text("\n".join(bloklar), encoding="utf-8")
    with open(esleme, "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows([("senaryo", "yanit", "kosul"), *satirlar])


def topla():
    with open(BURA / "esleme.csv", encoding="utf-8") as f:
        esleme = {(r["senaryo"], r["yanit"]): r["kosul"] for r in csv.DictReader(f)}
    puan, sira, senaryo = (collections.defaultdict(list) for _ in range(3))
    for yol in sorted((BURA / "puanlar").glob("*.csv")):
        with open(yol, encoding="utf-8") as f:
            satirlar = list(csv.DictReader(f))
        assert {(r["senaryo"], r["yanit"]) for r in satirlar} == set(esleme), f"{yol.name}: eksik yanıt"
        for s in SENARYOLAR:
            siralar = sorted(int(r["sira"]) for r in satirlar if r["senaryo"] == s)
            assert siralar == [1, 2, 3, 4, 5], f"{yol.name} {s}: sıralama 1-5 olmalı"
        for r in satirlar:
            kosul = esleme[r["senaryo"], r["yanit"]]
            notlar = [int(r[k]) for k in OLCUTLER]
            assert set(notlar) <= {0, 1}, f"{yol.name}: ölçüt 0 ya da 1 olmalı"
            puan[kosul].append(notlar)
            sira[kosul].append(int(r["sira"]))
            senaryo[kosul, r["senaryo"]].append(int(r["sira"]))
    print("| Koşul | " + " | ".join(OLCUTLER) + " | Toplam | Ortalama sıra | Birincilik |")
    print("|---" * (len(OLCUTLER) + 4) + "|")
    for k in sorted(KOSULLAR, key=lambda k: sum(sira[k]) / len(sira[k])):
        sutun = [sum(x) for x in zip(*puan[k])]
        print(f"| {k} | " + " | ".join(f"{v}/{len(puan[k])}" for v in sutun)
              + f" | {sum(sutun)}/{len(puan[k]) * len(OLCUTLER)} | {sum(sira[k]) / len(sira[k]):.2f}"
              + f" | {sira[k].count(1)} |")
    print("\n| Senaryo | " + " | ".join(KOSULLAR) + " |\n" + "|---" * (len(KOSULLAR) + 1) + "|")
    for s in SENARYOLAR:
        print(f"| {s} | " + " | ".join(f"{sum(senaryo[k, s]) / len(senaryo[k, s]):.1f}" for k in KOSULLAR) + " |")


def insan(klasor):
    klasor = pathlib.Path(klasor)
    with open(klasor / "esleme.csv", encoding="utf-8") as f:
        esleme = {(r["hakem"], r["senaryo"], r["yanit"]): r["kosul"] for r in csv.DictReader(f)}
    dosyalar = sorted((klasor / "yanitlar").glob("*.txt"))
    assert dosyalar, "yanitlar/ klasöründe cevap dosyası yok"
    sira = collections.defaultdict(list)
    for yol in dosyalar:
        # utf-8-sig: Not Defteri'nin eklediği BOM ilk satırı bozmasın
        cevap = dict(re.findall(r"^\s*[Ss]([1-6])\s*[:.)-](.*)$", yol.read_text(encoding="utf-8-sig"), flags=re.M))
        for s in SENARYOLAR:
            harfler = re.findall(r"[A-E]", cevap.get(s[1], "").upper())
            assert sorted(harfler) == list("ABCDE"), f"{yol.name} {s}: A-E harflerinin her biri tam bir kez olmalı"
            for i, harf in enumerate(harfler, 1):
                sira[esleme[yol.stem, s, harf]].append(i)
    print(f"Hakem sayısı: {len(dosyalar)}\n\n| Koşul | Ortalama sıra | Birincilik |\n|---|---|---|")
    for k in sorted(sira, key=lambda k: sum(sira[k]) / len(sira[k])):
        print(f"| {k} | {sum(sira[k]) / len(sira[k]):.2f} | {sira[k].count(1)} |")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    arg = sys.argv[1:]
    if "--tur" in arg:
        i = arg.index("--tur")
        BURA = KOK / arg.pop(i + 1)
        arg.pop(i)
    {"korle": korle, "topla": topla, "insan": insan}[arg[0]](*arg[1:])
