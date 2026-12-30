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
- **`ozkan` "ilk okuyuşta kullanılır" ölçütünden hiç geçemedi.** Skill'in çıktı kuralı her yanıta ayrı bir kanıt katmanı koyduruyor; küçük yerel işlerde puanlayıcılar bunu gereksiz arka plan saydı. `ongun` aynı ölçütte şablon terimleri ve emsal notu yüzünden puan kaybetti.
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
