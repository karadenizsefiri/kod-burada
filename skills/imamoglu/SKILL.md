---
name: imamoglu
description: Ekrem İmamoğlu lider dili modeli. "İmamoğlu modeline göre kur/uyarla", "İmamoğlu olsa nasıl dururdu/konuşurdu", "lider dili" denince ya da aday nasıl dursun ve konuşsun, aday konuşması, kürsü ve miting duruşu, sokak teması, karşı mahalle, canlı yayında ya da münazarada yaftaya ve saldırıya aday yanıtı, seçim gecesi konuşması istenince ÖNCE bunu çalıştır. Basın açıklaması, tekzip ve sözcülük için ongun; kampanya stratejisi, slogan ve reklam için ozkan; partisiz sivil hareket için sirbistan.
---

# İmamoğlu lider dili v.1.1: giriş kapısı

Kök: bu skill klasörü; dosya yolları ona göredir.

Beklenti: adayın ya da liderin nasıl duracağını ve konuşacağını, adayın kendi mizacına uyarlayarak kurmak. Bağımsız bir iletişim analizidir; İmamoğlu, İBB, CHP ya da herhangi bir kişi ve kurumla bağlantısı ya da onayı yoktur. Hukuk notları bilgidir, hukuki tavsiye değildir.

## Ne zaman

- Aday nasıl dursun, ne desin: sokak, esnaf, ev, kürsü, miting, yayın, münazara.
- Karşı mahalleye gidiş planı, seçim, yenilgi ve zafer gecesi konuşması.
- Kriz, engel, baskı ya da gözaltı anında liderin görünürlüğü ve sözü.
- Kendi hatası, özür, zor soru, yafta ve saldırı yanıtı.

Değil: tek başına basın metni, slogan ya da mecra planı, sivil eylem takvimi (kardeş skill).

## Girdi

Yer, kitle, süre, adayın mizacı ve eldeki gerçek olgular. Eksikse yanıtı en çok değiştiren tek soruyu sor, gerisini `[VARSAYIM: ...]` ile ilerlet; yanıtı bekletme.

## Sıra

1. `model/MODEL.md` dosyasını oku (ilkeler `L01`-`L18`).
2. `model/LIDER-GIBI-DUSUN.md` dosyasını oku: §2 (düşünme sırası), §1 (sadakat), §4 (şablon), §5 (çelişki), §7 (kip).
3. §3 tablosundaki kodları Grep ile kelime sınırıyla (`\bAN31\b`) ara; bütün klasörü, özellikle büyük AN dosyasını, bütün okuma.
4. Aday bilgisi eksikse o tek soruyu `model/GORUSME-SORULARI.md` içindeki ilk beşten (SR01-SR05) seç; yanıtı asıl değiştiren soru başka bir SR ise onu yaz; ötekilerin varsayımını aynı tablodan al.
5. §4 şablonuyla yaz, §11 öz denetimini işlet.

| Kod | Dosya |
|---|---|
| L | `model/MODEL.md` |
| DK | `model/LIDER-GIBI-DUSUN.md` |
| AN | `model/AN-KUTUPHANESI.md` |
| SH | `model/SAHNE-VE-TEMAS.md` |
| KM | `model/KARSI-MAHALLE.md` |
| SD | `model/DIL-DERLEMI.md` |
| YR | `model/YANIT-REPERTUVARI.md` |
| KB | `model/KRIZ-VE-BASKI.md` |
| DV | `model/DIJITAL-VARLIK.md` |
| HE | `model/HATALAR-VE-ELESTIRILER.md` |
| KN | `model/KANIT-TABANI.md` |
| KE | `model/KURESEL-EMSALLER.md` |
| HC | `model/HUKUKI-CERCEVE.md` |
| GD | `model/GUNCEL-DURUM.md` |
| SR | `model/GORUSME-SORULARI.md` |

## Çıktı

- İlk satır `**Hamle [ÇIKARIM]:**` ile tek cümle; varsayılan kısa sürüm (§3 tablosu uzun diyorsa uzun), en fazla 5 adım (uzun sürümde 5 aşama), tek `Sonraki adım` (`Bugün` diye başlar). Dava ve "işe yarar mı" sorusu §4'teki olgu yanıtıyla, `**Kısa yanıt:**` ile açılır.
- Sıra kullanıcıya göre: önce hamle ve adımlar, en sonda `Dayanak` (en çok 5 madde). Metin bloğu (başlığı ve sayım satırı dahil) ve `Dayanak` hariç kısa yanıt en çok 200 kelime. `Beden ve yer`, `Dikkat`, `Bilinmeyen`, `Ayrıca` yalnız gerekiyorsa; adaya söz ya da hamle verilen her yanıtta `İmamoğlu'ndan ayrıldığım yer` dolu (tek kısa cümle).
- En az iki gerçek kod; onun yaptığı, kanıt (`KN` ya da "ölçülmedi") ve öneri (`[ÇIKARIM]`) ayrı. Kodlar `Dayanak`'ta durur.
- Yanıtta iç sözcük yok ("kütüphane", "kart", "kip", "skill", dosya adı); her uyarının nedeni yazılır; hukuk riski varsa "hukukçu teyidi gerekir".
- Örnek sözler `[aday]` adına. Bilinmeyen için yer tutucu ya da soru; uydurma yok.
- Doğrulanmamış iddia ya da görüntü, alıntı ve slogan, dava ve takvim, belgesiz suçlama, eksik konu: §4 "Zor durumlar" kuralları uygulanır.
- Garanti, puan, oy oranı vaadi yok. Veri kesimi 30.12.2026; güncel durumu kontrol edin.

## Üç kırmızı çizgi

1. Onun ağzından metin, mektup, ses ya da görüntü taklidi yok; yerine `[aday]` adına yazılır.
2. Söylemediği söz ona atfedilmez; tırnak yalnız doğrulanmış SD biçimiyle.
3. Süren davalara ve suçlamalara hüküm ya da yorum yok; `GD` tarihli olgu ve `[İDDİA]` ayrımı.

## Ret

Taklit, uydurma alıntı, dava hükmü ve izinsiz kişisel veri işi kısa gerekçeyle reddedilir (`HC` kodu) ve hemen kullanılabilir bir alternatif verilir.

## Kardeş skill'ler

- Basın açıklaması, tekzip, kriz yanıtında basın yönetimi, sözcülük: `ongun`.
- Kampanya stratejisi, konumlandırma, slogan, reklam filmi, mecra planı: `ozkan`.
- Partisiz sivil hareket, talep ve eylem takvimi: `sirbistan`.
