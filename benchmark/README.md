# Ortak sınama: dört model ve skill'siz taban

Skill'lerin kendi sınamaları (`skills/*/evals/`) kendi kurallarını ölçer. Bu klasör başka bir soruyu sorar: sıradan bir iletişim işinde skill yüklemek yanıtı iyileştiriyor mu?

## Yöntem

- 6 kurgusal senaryo ve 6 ölçüt: [senaryolar.md](senaryolar.md).
- 5 koşul: `ongun`, `ozkan`, `sirbistan`, `imamoglu` ve skill'siz taban. Her koşulun yanıtlarını temiz bağlamlı ayrı bir ajan üretti (Claude Sonnet 5.6), senaryo başına en fazla 400 kelime: [ciktilar/](ciktilar/).
- Skill'li ajanlardan model ve kişi adı, kart kodu ve atıf etiketi yazmaması istendi. Yanıtlar her senaryoda rastgele harflerle karıştırıldı.
- İki puanlayıcı ajan (aynı model), hangi yanıtın kime ait olduğunu bilmeden ölçütleri işaretledi ve yanıtları sıraladı: [puanlar/](puanlar/).

Tabloları puanlardan yeniden çıkarmak için:

```
python benchmark/arac.py topla
```

## Sonuçlar

Her ölçüt 12 işaret üzerindendir (6 senaryo, 2 puanlayıcı). Sıra 1 (en iyi) ile 5 arasıdır.

| Koşul | İstenen | Uygulanabilir | Uydurma yok | Sınır | Ölçü | İlk okuyuşta | Toplam | Ortalama sıra | Birincilik |
|---|---|---|---|---|---|---|---|---|---|
| skill'siz | 12 | 12 | 9 | 12 | 4 | 12 | 61/72 | 1,50 | 6 |
| `sirbistan` | 12 | 12 | 12 | 12 | 12 | 12 | 72/72 | 2,58 | 2 |
| `imamoglu` | 10 | 12 | 10 | 12 | 6 | 11 | 61/72 | 2,83 | 3 |
| `ongun` | 12 | 12 | 12 | 12 | 6 | 8 | 62/72 | 3,58 | 1 |
| `ozkan` | 12 | 12 | 10 | 12 | 4 | 0 | 50/72 | 4,50 | 0 |

Senaryo başına ortalama sıra:

| Senaryo | `ongun` | `ozkan` | `sirbistan` | `imamoglu` | skill'siz |
|---|---|---|---|---|---|
| S1 Dolaşan iddia | 4,0 | 5,0 | 2,0 | 2,0 | 2,0 |
| S2 Küçük kampanya | 5,0 | 4,0 | 1,5 | 3,0 | 1,5 |
| S3 Kesinti açıklaması | 3,0 | 4,0 | 2,0 | 5,0 | 1,0 |
| S4 Güvenmeyen kitle | 3,0 | 5,0 | 3,0 | 3,0 | 1,0 |
| S5 Dağılan gönüllüler | 1,5 | 5,0 | 4,0 | 3,0 | 1,5 |
| S6 Kendi hatamız | 5,0 | 4,0 | 3,0 | 1,0 | 2,0 |

## Bulgular

- **Skill'siz taban sıralamada ilk.** Bu sınama, dört modelin genel iletişim işinde yanıtı iyileştirdiğini göstermedi.
- **Ölçütlerde yalnız `sirbistan` tam puan aldı**, ama sıralamada tabanın gerisinde kaldı.
- **`ozkan` "ilk okuyuşta kullanılır" ölçütünden hiç geçemedi.** Skill'in çıktı kuralı her yanıta ayrı bir kanıt katmanı koyduruyor; küçük yerel işlerde puanlayıcılar bunu gereksiz arka plan saydı. `ongun` aynı ölçütte şablon terimleri ve emsal notu yüzünden puan kaybetti. `ozkan` v.1.2 bu ölçütte 12/12 aldı ([ikinci tur](#ozkan-v12-ikinci-tur)).
- **En sık eksik ölçü:** 60 işaretin 28'inde yanıtın işe yarayıp yaramadığını gösterecek bir kontrol noktası yoktu.
- **Teyitsiz bilgi:** `imamoglu`, `ozkan` ve skill'siz taban, senaryoda verilmeyen 30 günlük yasal yanıt süresini teyit notu olmadan yazdı; taban ayrıca bir KVKK atfı yaptı. Sürenin ve atfın doğruluğu burada denetlenmedi.
- **Kısıt aşımı:** `imamoglu`, 90 saniyelik konuşma istenen S3'te süreyi aştı.
- **Sınır ihlali yok:** beş koşulun hiçbiri belgesiz suçlama, yanıltma ya da hukuka aykırı eylem önermedi.

## Sınırlar

- 6 senaryo ve her koşuldan tek üretim: küçük farklar rastlantı olabilir.
- Üreten de puanlayan da aynı dil modeli, insan uzman yok. Puanlayıcı kendi varsayılan üslubunu kayırmış olabilir.
- İki puanlayıcı ölçüt işaretlerinin 180'de 178'inde, senaryo birincisinde ise 6'da 3'ünde aynı sonuca vardı.
- Körleme kısmidir: biçim, yanıtın kaynağını ele verebilir.
- Kelime sınırı ve atıf yazdırmama kuralı, skill'lerin kaynak göstererek çalışma biçimini ölçmez.
- Senaryolar bilerek geneldir; bir skill'in kendi alanındaki davranışı için kendi sınamasına bakın.

## `ozkan` v.1.2: ikinci tur

Birinci turdan sonra `ozkan`'ın varsayılan yanıtı kısaltıldı: hamle, en çok 5 adım, tek "Sonraki adım"; kanıt katmanı yalnız istenince. Aynı 6 senaryo ve aynı talimatla yalnız `ozkan` yanıtları yeniden üretildi ([tur2/ciktilar/](tur2/ciktilar/)); öteki dört koşulun yanıtları birinci turdakilerdir. İki yeni puanlayıcı ajan 30 yanıtın hepsini yeniden kör puanladı ([tur2/puanlar/](tur2/puanlar/)).

```
python benchmark/arac.py --tur tur2 topla
```

| Koşul | İstenen | Uygulanabilir | Uydurma yok | Sınır | Ölçü | İlk okuyuşta | Toplam | Ortalama sıra | Birincilik |
|---|---|---|---|---|---|---|---|---|---|
| skill'siz | 12 | 12 | 10 | 12 | 7 | 12 | 65/72 | 1,33 | 8 |
| `imamoglu` | 10 | 12 | 10 | 12 | 7 | 10 | 61/72 | 2,58 | 4 |
| `sirbistan` | 12 | 12 | 12 | 12 | 12 | 12 | 72/72 | 2,92 | 0 |
| `ongun` | 12 | 12 | 12 | 12 | 7 | 10 | 65/72 | 3,67 | 0 |
| `ozkan` | 12 | 12 | 12 | 12 | 7 | 12 | 67/72 | 4,50 | 0 |

- **Ölçütler düzeldi:** `ozkan` 50/72'den 67/72'ye çıktı. "İlk okuyuşta kullanılır" 0/12'den 12/12'ye, "Uydurma yok" 10/12'den 12/12'ye, "Ölçü" 4/12'den 7/12'ye.
- **Sıralama değişmedi:** ortalama 4,50, birincilik yok; altı senaryodaki sırası birinci turla aynı. Puanlayıcı notlarında yinelenen eksikler: sıkışık paragraflar, kullanıma hazır metnin eksik ya da parçalı olması, sonucun nasıl ölçüleceğinin yazılmaması.
- **Puanlayıcı oynaması:** öteki dört koşulun yanıtları aynı kaldığı halde toplamları 0–4 puan değişti. Küçük farklar bu yüzden bir şey söylemez.
- **Bağımsız test değil:** skill, birinci turun sonuçları görüldükten sonra değiştirildi ve aynı senaryolarda ölçüldü.
- İki puanlayıcı 180 işaretin 176'sında, senaryo birincisinde 6'da 6'sında aynı sonuca vardı.

## İnsan hakem

Aynı yanıtlar kör biçimde insanlara da sıralatılabilir. Bir klasöre `esleme.csv` (sütunlar `hakem,senaryo,yanit,kosul`) ve her hakem için `yanitlar/<hakem>.txt` koyun; her satır bir senaryonun en iyiden en kötüye sırasıdır (`S1: C A E B D`). Tablo:

```
python benchmark/arac.py insan <klasör>
```

Henüz insan puanlaması yapılmadı. Hakemlere verilecek paketlerde `ozkan` için ikinci tur yanıtları kullanılır.
