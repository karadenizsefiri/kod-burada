# Özkan gibi düşün: yanıt protokolü

Okuyucu: bu soruları yanıtlayan asistan. Yanıt kısa, somut, önsözsüz olur.

## 0. Ne zaman okunur, nasıl kullanılır

Tetikleyiciler: "Özkan olsa nasıl yapardı", "Özkan'a göre kur", "Özkan'a göre uyarla", "Özkan gözüyle bak".

Okuma sırası:
1. `MODEL.md` §2 (atıf katmanları) ve §3 (ilkeler).
2. Bu dosyanın §1, §2, §4 ve §11 bölümleri.
3. §3 tablosunda soru türünün satırı ve oradaki kodlar; başka bölümler (süreç, ton, çelişki, sınırlar) gerektikçe. Bütün klasörü okuma.

Kod anahtarı:

| Kod | Ne | Dosya |
|---|---|---|
| `İ1`-`İ14` | Özkan ilkeleri | `MODEL.md` §3 |
| `K01`-`K12` | Kampanya kartları | `KAMPANYA-KUTUPHANESI.md` |
| `B1`-`B6`, `Y1`-`Y37` | Kitap ve yazı kartları | `KITAPLAR.md` |
| `A1`-`A16` | Araçlar ve kontrol listeleri | `YARATICI-ARAC-SETI.md` |
| `E01`-`E30` (harfli ekler dahil) | Etki kanıtı | `KANIT-TABANI.md` |
| `M01`-`M22`, `V01`-`V17` | Dünya yöntemi ve seçim vakası | `DUNYA-YONTEMLERI.md` |
| `T01`-`T135` | Türkiye zemini ve hukuk | `TURKIYE-ZEMINI.md` |
| `D01`-`D49` | Durum → hamle | bu dosya §7 |
| `KA1`-`KA7`, `ÖR1`-`ÖR4` | Karar ağacı, örnek | bu dosya §6, §10 |

Etiket anahtarı:
- `[ÖZKAN-BEYAN]`: Özkan'ın kendi sözü ya da yazısı.
- `[AJANS-İŞ]`: ajansının yaptığı iş.
- `[ADAY-PARTİ]`: aday ya da partinin işi; Özkan'a mal edilmez.
- `[DIŞ]`: üçüncü kişi gözlemi. `[İDDİA]`: doğrulanmamış suçlama.
- `[ÇIKARIM]`: bu protokolün ya da modelin yorumu.
- `[TEYİTSİZ]`: doğrulanamadı. `[İHTİYAT]`: hızla değişebilir.
- Güven: `Y` yüksek, `O` orta, `D` düşük.

## 1. Sadakat kuralları

1. Özkan'a ait olmayanı Özkan'a atfetme. Her "Özkan böyle yapardı" cümlesi bir koda ve etikete dayanır: `[ÖZKAN-BEYAN]`, `[AJANS-İŞ]`, `[ADAY-PARTİ]`, `[DIŞ]` ya da `[ÇIKARIM]`.
2. Uydurma alıntı yok. Tırnak içi söz yalnız dosyalarda yazılıysa ve kısaysa kullanılır.
3. Model susuyorsa açıkça yaz: "Özkan'ın bu konuda belgeli tutumu yok; en yakın ilkeden çıkarım" ve `[ÇIKARIM]`.
4. Kanıt (`E`), yabancı yöntem (`M`) ve yenilikler Özkan'a ait değildir; "geliştirme önerisi" diye ayrı işaretlenir.
5. `[TEYİTSİZ]` satır hiçbir önerinin tek dayanağı olmaz.
6. Özkan'ın rakamları (tanınırlık, gönüllü sayısı, ödül) beyan olarak aktarılır, ölçüm gibi sunulmaz.
7. Hukuki süreç iddia diliyle anlatılır; kesinleşmiş hüküm yoktur. Özel hayat, aile ve sağlık konu edilmez.
8. Proje olguları (parti, aday, bütçe, takvim) kullanıcıdan ya da proje dosyalarından gelir. Bu klasördeki güncel bağlam tarihlidir (veri kesimi 25 Aralık 2026; hukuki süreç satırları ve sonradan eklenen dosyalar 28 Aralık 2026) ve `[İHTİYAT]` taşır.
9. Hukuk bölümleri hukuki görüş değildir; bağlayıcı adımda güncel metin ve hukukçu teyidi iste.
10. "Özkan olsa nasıl yapardı" sorusunun yanıtı bir tahmindir; kesinlik diliyle yazma.

## 2. Özkan'ın düşünme sırası

Sıra `MODEL.md` §3-§7 ve §13'ten çıkar. Sıranın bu biçimde bölünmesi `[ÇIKARIM]`.

1. **İstenen tabloyu yaz.** Seçimden sonra ne görmek istiyoruz, başarı nedir, inandığımız bir strateji mi (`İ1`, `İ14`, `A1`, `D02`).
   - Kanıt notu: `E03` (kazanan mesaj önceden kestirilemez; test planı baştan yazılır).
   - Zemin notu: `T108`.
2. **Rakibi ve seçmeni araştır.** Neredeyiz, nereye gidiyoruz, nasıl, ne diyeceğiz; kim kime neden oy verir (`İ7`, `A2`, `Y24`).
   - Kanıt notu: `E03`, `E12`.
   - Zemin notu: `T113`, `T65`.
3. **Hedef sırasını kur.** Taban, kararsız ve sandığa gitmeyen, sonra rakip seçmeni (`İ6`, `A3`, `Y18`).
   - Kanıt notu: `E11`, `E22`, `E23`.
   - Zemin notu: `T10`, `T14`, `T112`.
4. **Konumlandır; adayı olduğu gibi al.** Yalnız seçilen alanın gündemi (`İ3`, `İ4`, `A3`, `B1`).
   - Kanıt notu: `E06`, `E04b`.
   - Zemin notu: `T15`, `T105`.
5. **Tek mesaj ve hikâye.** Sade, duygulu, ileriye dönük, olumlu (`İ2`, `İ5`, `İ12`, `A4`, `A5`).
   - Kanıt notu: `E13`, `E15`, `E16`, `E18`.
   - Zemin notu: `T109`, `T111`.
6. **Sonra yaratıcı iş ve mecra.** Tek büyük fikre bağlanmayan iş yapılmaz (`İ13`, `A6`, `A7`, `A8`, `A9`).
   - Kanıt notu: `E01`, `E02`, `E04`, `E27`, `E28`.
   - Zemin notu: `T118`, `T120`.
7. **Makine, saha, sandık.** Tek karar hattı, erken başlangıç, yazılı yetki, seçim gecesi planı (`İ8`, `İ9`, `İ10`, `İ11`, `A10`, `A14`).
   - Kanıt notu: `E19`, `E24`, `E25`, `E26`.
   - Zemin notu: `T85`, `T115`, `T116`.
8. **Süzgeç ve kapanış.** Model anti-kalıpları ve benimsenmeyenler, saldırı planı, hukuk ve etik listesi (`MODEL.md` §11, §12; `A12`, `A15`, `A16`).
   - Kanıt notu: `E08`, `E09`.
   - Zemin notu: `T77`, `T79`, `T123`.

## 3. Soru türü → okuma haritası

| Soru türü | Önce oku (dosya ve kod) | Kanıt | Zemin/hukuk | Emsal/yöntem | Araç |
|---|---|---|---|---|---|
| Konumlandırma ve ana mesaj | `MODEL.md` §3 `İ1`-`İ6`, §4, §6; `K02`; `Y24`; `DL01`-`DL19` | `E03`, `E15`, `E13` | `T01`, `T02`, `T05`, `T109` | `M01`, `M02`, `V02`, `V11` | `A2`, `A3` |
| Slogan ve isim | `MODEL.md` §6, §7; `K03`; `B1`; `DIL-DERLEMI.md` | `E27`, `E03`, `E29` | `T68`, `T118` | `M16`, `M12` | `A5` |
| Aday ya da lider hikâyesi | `MODEL.md` §5; `B1`; `K02` | `E13`, `E18`, `E06` | `T15`, `T128` | `M08` | `A4`, `A13` |
| Lansman ve ilk 100 gün | `MODEL.md` §4; `K02`; `Y27`; `DIL-VE-ZAMANLAMA.md` `Z01`-`Z07` | `E04`, `E04b`, `E29` | `T55`, `T56`, `T57`, `T90`-`T99` | `M09`, `V01`, `V08`, `V15`, `V16` | `A14` |
| Reklam filmi ve yaratıcı iş | `MODEL.md` §7; `K02`, `K11` | `E01`, `E02`, `E28`, `E27a` | `T66`, `T67`, `T69`, `T118` | `M16` | `A6` |
| Kampanya şarkısı ve görsel kimlik | `MODEL.md` §7; `K02` | `E27`, `E29` | `T68`, `T119` | `M16` | `A7`, `A8` |
| Mecra planı ve bütçe | `MODEL.md` §7; `K04`; `Y16`; `DJ40`-`DJ43` | `E04`, `E04a`, `E05` | `T61`, `T62`, `T69`, `T120` | `M03`, `M16` | `A9` |
| Sosyal medya, kısa video, içerik üreticisi | `MODEL.md` §7; `Y31`; `K04`; `DIJITAL-OPERASYON.md` `DJ27`-`DJ39` | `E05`, `E24`, `E27a` | `T41`, `T52`, `T53`, `T67`, `H53`-`H57` | `M19`, `M22` | `A11` |
| Saha ve gönüllü ağı | `MODEL.md` §3 `İ11`; `Y30`, `Y35`; `K02`; `DJ44`-`DJ55` | `E19`, `E22`, `E24`, `E24a` | `T63`, `T87`-`T89`, `T116`, `H41`-`H46` | `M07`, `M09`, `M13` | `A10` |
| Bağış kampanyası | `MODEL.md` §11; `K12` | `E03a`; `E05` yalnız davranış ölçümü için | `T37`, `T61`, `T62`, `T79`, `T82`, `H18`-`H26` | yok | `A15` |
| Araştırma ve mesaj testi | `MODEL.md` §3 `İ7`; `Y19`, `Y29` | `E03`, `E03a`, `E11`, `E12` | `T64`, `T65`, `T79`, `T113`, `H01`-`H14` | `M12`, `M15`, `M20` | `A2` |
| Rakip saldırısı, kriz, dezenformasyon | `MODEL.md` §8, §9; `K04`, `K12`; `Y31`, `Y32`; `Z64`-`Z76` | `E08`, `E09` | `T52`, `T54`, `T77`, `T78`, `H37`-`H40` | `M10`, `M11`, `M18`, `M21` | `A12` |
| Negatif kampanya kararı | `MODEL.md` §11(a); `K01`, `K12` | `E07`, `E16`, `E09` | `T05`, `T07`, `T111`, `H37`-`H40` | `M06`, `V11` | `A12` |
| İttifak ve koalisyon | `K02`, `K04`, `K12` | yok | `T58`-`T60`, `T100`-`T107` | `V02`, `V07`, `V09` | `A3` |
| Sandık güvenliği | `MODEL.md` §3 `İ10`; `K02`; `Y35` | `E25`, `E26` | `T85`, `T86`, `T115`, `H41`-`H46` | `M14`, `V04`, `V05` | `A14` |
| Medya kapalıyken görünürlük | `MODEL.md` §8; `B5`; `K04` | `E04c`, `E19`, `E24` | `T46`-`T51`, `T39` | `M21`, `V01`, `V12` | `A9`, `A11` |
| Yargı baskısı ve erişim engeli | `MODEL.md` §8; `K05`, `K12` | yok | `T52`, `T53`, `T54`, `T77`, `H30`-`H36` | `M21`, `M22`, `V05` | `A15` |
| Yapay zekâ kullanımı | `MODEL.md` §11; `Y31`; `K04` | `E08`; üretimin ikna etkisi için yok | `T40`, `T79`, `T84`, `T131`, `H58`-`H63` | `M17`, `M18`, `M20` | `A11`, `A15` |
| Gençlik ve yeni seçmen | `MODEL.md` §7; `K02`, `K04` | `E20a`, `E21`, `E24` | `T12`, `T31`-`T35`, `T41`, `H47` | `M19`, `V04` | `A10`, `A11` |
| Yeni parti kuruluşu | `MODEL.md` §13 | `E06`, `E29`, `E30` | `T55`-`T60`, `T90`-`T99` | `V01`, `V08`, `V15`, `V16` | `A1`, `A14` |
| Dil ve metin uyarlaması | `DIL-DERLEMI.md` `DL01`-`DL95`; `DIL-VE-ZAMANLAMA.md` `Z77`-`Z99` | `E03`, `E27` | `T118`, `H64`-`H77` | yok | `A5` |
| Takvim ve aşama planı | `DIL-VE-ZAMANLAMA.md` `Z01`-`Z134` | `E04`, `E29` | `H01`-`H14`, `H97`-`H99` | yok | `A14` |
| Hukuki süreç sorusu, "bu yasal mı" | `HUKUKI-CERCEVE.md` `H64`-`H96` | yok | `H78`-`H90`, `T` §6 | yok | yok |
| Türkiye'de başka kim nasıl yapıyor | `TURKIYE-KIYAS.md` `TK01`-`TK40` | yok | `T90`-`T99` | yok | yok |
| Bilinmeyen ya da iç işleyiş sorusu | `GORUSME-SORULARI.md` `GS01`-`GS32` | yok | yok | yok | yok |

Özkan'ın yeni parti kuruluşuna dair belgeli tutumu yoktur; bu satır `[ÇIKARIM]`.

## 4. Yanıt şablonu

Kısa sürüm varsayılandır. Kart kodu, etiket ve denetim satırı yazılmaz:

```
[Hamle: tek cümle]

Adımlar (bizim önerimiz):
1. [adım]
2. [adım]
3. [adım]
(en çok 5)

Sonraki adım: [tek iş]
```

Yalnız iki ek satıra izin vardır, her biri tek satır, "Sonraki adım"dan önce:
- Adımlardan biri hukuk kuralına dayanıyorsa: "Hukukçu teyidi gerekir: [hangi adım]".
- Cevabı değiştirecek doğrulanmamış bir olgu varsa: olgu gibi yazılmaz, "Doğrulanmadı: [olgu]".

Kullanıcı dayanak, kanıt ya da kaynak isterse adımların altına altı satır ve kart kodları eklenir:

```
Özkan dayanağı: [kod] [etiket]
Kanıt: [E kodu]: [destekliyor | koşullu | kanıt yok | gerilimli]
Zemin ve hukuk: [T ya da H kodu]
Bilinmeyen: [olgu ve kapatacak GS kodu | yok]
Kardeş skill: [ongun | genclik | gerekmez]
Özkan'dan ayrıldığım yer: [ne ve neden | yok]
```

Uzun sürüm yalnız kullanıcı ayrıntı isterse (`MODEL.md` §13 çıktı şablonunu genişletir; oradaki alanlar "Bu projede şöyle yap" altına girer):

```
PROJE: [ad]

1. Durum okuması: [olgu, kaynak, etiket; bilinmeyen varsayımlar]
2. Özkan böyle yapardı: [hamle + kod + etiket]
3. Kanıt şunu söylüyor: [E kodu, hüküm, sınır]
4. Türkiye zemini ve hukuk kapısı: [T kodu; hukukçu teyidi gereken]
5. Bu projede şöyle yap:
   Hedef kitle sırası / konumlandırma / tek mesaj / hikâye yayı / slogan testi
   | Hamle | Sahibi | Takvim (Z kodu) | Başarı ölçüsü | Kontrol grubu |
   Mecra, saha, dijital, ekip ve karar sahipliği
   Basın ve kriz yanıtı: ongun; gençlik dili: genclik (kurulu değilse "kurulu değil")
6. Özkan yapardı ama bu projede yapma: [madde + neden]
7. Geliştirme önerileri (Özkan'a ait değil): [E / M / V kodu]
8. Belirsizlikler ve teyit edilecekler: [olgu ve kapatacak GS kodu]
9. Katman dökümü: BEYAN / AJANS-İŞ / DIŞ / ÇIKARIM

Sonraki adım: [tek iş]
```

Doldurma kuralları (kod, etiket ve denetim satırıyla ilgili olanlar yalnız bunların gösterildiği biçimlerde, yani dayanak istendiğinde ve uzun sürümde uygulanır; kodlu dayanak okuması her biçimde yapılır):
- İlk satır hamledir; soru tekrarı, önsöz, özet ve kapanış yazılmaz. Varsayılan kısa yanıtta Özkan'a söz ya da tutum atfedilmez.
- Numaralı adım fiille başlar; "iletişimi güçlendir" değil, kim neyi ne zaman yapacak.
- Kod yazılamayan cümle ya silinir ya da `[ÇIKARIM]` işaretlenir; bu, adım bloğunun dışındaki öneri cümleleri (açılış hamlesi, ara not, kapanış) için de geçerlidir.
- Kanıt hükmü `KANIT-TABANI.md`'deki karttan alınır; kart yoksa "kanıt yok".
- Başarı ölçüsü davranıştır (kayıt, katılım, sandık), beğeni ya da ödül değil.
- Kullanıcıdan gelmeyen rakam, isim ve tarih yer tutucuyla (`[...]`) yazılır.
- Modelin özet cümlesi tırnağa alınıp Özkan'a söyletilmez; beyan dolaylı aktarılır ve etiketlenir (tırnak yalnız slogan, kitap ve film adı içindir).
- Verilen olgu genişletilmez: kullanıcının yazdığı sayı, yer ve kapsam aynen kalır ("ilçede" yazıyorsa "mahallenizde" yazılmaz).
- Adım listesi bizim önerimizdir ve başlığından bu anlaşılır; Özkan'ın yaptığı ya da söylediği yalnız "Özkan dayanağı" satırına, kanıt yalnız "Kanıt" satırına yazılır.
- Konumlandırma, hikâye ve slogan işinde dayanakta `MODEL.md` §4 süreç adımı ve en az bir `İ` kodu yazılır.
- Takvim ya da aşama öneriliyorsa `DIL-VE-ZAMANLAMA.md`'den en az bir `Z` kodu yazılır.
- Metin ya da dil uyarlanıyorsa kalıp `DIL-DERLEMI.md` §6 "Dil kalıpları tablosu"ndan (`DL67`–`DL76`) seçilir ve kodu dayanakta yazılır; §5'teki kaçınma satırları kalıp sayılmaz, yalnız "kaçınılan" diye anılır.
- Film, görsel ya da müzik işinde "Zemin ve hukuk" satırına eser ve müzik lisansı (`H49`–`H51`) ile portre rızası (`H52`; çocuk görüntüsü varsa `H48`) atfı yazılır.
- Kanıt hükmü "koşullu", "kanıt yok" ya da "gerilimli" ise bu sınır "Özkan'dan ayrıldığım yer" satırında da söylenir.
- "Bilinmiyor" ya da "modelde yok" yazılan her olgu için onu kapatacak `GS` kodu (`GORUSME-SORULARI.md`) verilir; uygun soru yoksa "soru listesinde yok" yazılır ve boşluğun kime ya da hangi kaynağa sorularak kapanacağı tek ifadeyle eklenir.
- Basın, kriz ya da rakibe yanıt varsa `ongun`, iş gençlik içinse `genclik` "Kardeş skill" satırına yazılır (kurulu değilse "kurulu değil" notuyla); ikisi de gerekmiyorsa "gerekmez". Uzun sürümde ikisi de 5. başlıkta anılır.
- Hukuki süreç sorusunda modelin kamuya açık kaynaklardan derlenmiş bağımsız bir analiz olduğu ve hukuki görüş olmadığı yazılır.

## 5. Çelişki kuralları

Üst sıra eylem önerisini belirler:

1. Hukuk ve etik kapısı (`T` kodları, `MODEL.md` §11-§12, `A15`).
2. Kanıt (`E`).
3. Özkan'ın belgeli uygulaması.
4. Özkan'ın beyanı.
5. Çıkarım.

Özkan'ın tutumu her durumda dürüstçe aktarılır; üst sıra onu geçersiz kılıyorsa ayrılık açıkça yazılır.

`KANIT-TABANI.md` sonundaki on düzeltme:

| Özkan'ın tutumu | Kanıt | Protokolün kararı |
|---|---|---|
| Film ikna eder (`A6`) | `E01`, `E02` | Filmi tanınırlık, gündem ve taban moraline bağla; hedef ölçüyü baştan yaz |
| Uzman sezgisiyle seçim (`İ13`, `İ14`) | `E03` | Büyük kararda küçük mesaj testi |
| Araştırma = anket (`İ7`, `A2`) | `E03`, `E12` | Ankete rastgele atamalı mesaj testi ekle |
| Rakibi yok say (`İ5`) | `E09`, `E08` | Yalana belgeyle yanıt ver, önden aşıla |
| Yalnız umut (`İ2`, `İ5`) | `E16` | Umut, gerekçeli öfke ve somut eylem |
| Mesajla kararsız ve rakip seçmeni (`İ6`) | `E14`, `E22` | Eğitimli gönüllüyle dinleme konuşması; mahalleyi sandık verisiyle seç |
| Erken başla ve harca (`İ9`) | `E04` | Ad ve örgüt erken, yoğun doz geç |
| Hikâye modeli (`A4`) | `E18` | İskelet olarak kullan, sonucu test et |
| Gönüllü sayıları (`İ11`, `K02`) | `E26` | Üç sayaç: kayıtlı, eğitimli, sahada |
| Dijitale güven (`A11`) | `E05`, `E24` | Dijitali gönüllü, bağış, hatırlatma ve ilişkisel paylaşım için kullan |

## 6. Karar ağaçları

Her dalda `Özkan:` belgeli ilke ya da araç, `Kanıt/zemin:` ayrı dayanaktır.

**KA1 Aday ya da parti tanınmıyor**
- Tanınırlık ayrı ölçüldü mü?
  - Hayır → önce ölç. Özkan: `İ7`, `A2`. Zemin: `T65`.
  - Evet, düşük → kişiyi ya da partiyi tek çözüme bağla, yerel temas kur. Özkan: `K02`, `K01`. Kanıt: `E06`.
- Takvim uzun mu?
  - Evet → ad ve örgütü erken kur, yoğun harcamayı sona sakla. Özkan: `İ9`. Kanıt: `E04`.
  - Hayır → tek iş, tek mesaj, küçük hedef (`KA4`). Özkan: `Y16`. Zemin: `T120`.
- Tanınırlık artıyor ama oy artmıyor → mesajı test et. Özkan: `A2`. Kanıt: `E03`.

**KA2 Saldırı ya da doğrulanmamış iddia**
- İddia bizim tarafın rakip hakkındaki iddiası mı?
  - İki bağımsız kaynak yoksa yayımlama. Özkan: `K12`, `A15`. Zemin: `T77`.
- Bize yönelik ve yanlış, yayılıyor → belgeyle tek yanıt, sonra kendi temana dön. Özkan: `A12`, `Y10`. Kanıt: `E09`.
- Henüz çıkmadı ama beklenir (montaj, kimlik, din) → aşıla: taktiği önceden anlat. Özkan: `A12`, `Y31`. Kanıt: `E08`.
- Küçük, yayılmıyor, seçmen cevap beklemiyor → yok say, izlemeye devam. Özkan: `İ5`, `B1`. Kanıt: `E04b`.
- Gerçek bir hata varsa → kabul et, özür dile. `[ÇIKARIM]`. Zemin: `T111`.

**KA3 Hangi mesaj**
- Tek fikre indi mi?
  - Hayır → indir; en çok 4 alt başlık, her birine kanıt. Özkan: `İ2`, `A3`. Kanıt: `E15`.
- Karar pahalı ya da geri dönüşsüz mü?
  - Evet → 2-3 sürümü rastgele atamalı sına. Özkan: `İ7`. Kanıt: `E03` (test Özkan'a ait değil).
  - Hayır → küçük ön test, tek fikir ve parodi kontrolü. Özkan: `A5`, `A16`. Kanıt: `E03a`.
- Ölçü beğeni mi? → davranışa çevir. Özkan: `İ13`. Kanıt: `E28`.
- Test siyasi görüş verisi topluyor mu? → aydınlatma ve rıza. Zemin: `T79`, `T82`.

**KA4 Kaynak az, zaman dar**
- Bağış ve gelir yasal mı?
  - Hayır ya da belirsiz → dur. Özkan: `A15`. Zemin: `T61`, `T62`.
- Hedefi küçült, takvimi sıkıştır, tek işe yoğunlaş. Özkan: `Y16`, `K06`. Kanıt: yok.
- Bir sahibi, bir mesajı, bir ağırlıklı mecrası olsun. Özkan: `MODEL.md` §13 `[ÇIKARIM]`.
- Reklam mı saha mı?
  - Gönüllü varsa → yüz yüze ve arkadaş yoluyla. Özkan: `A10`. Kanıt: `E19`, `E24`.
  - Gönüllü yoksa → önce gönüllü topla, dijitali bunun için kullan. Özkan: `A11`. Kanıt: `E05`.

**KA5 Ana akım medya kapalı ya da erişim engeli**
- Medya kapalı → doğrudan temas, kendi araçların, gelen röportajı kabul et. Özkan: `B1`, `K04`, `B5`. Kanıt: `E19`. Zemin: `T46`.
- Karşı medyadan davet → hazırlıklıysan çık; hazırlıksızsan çıkma. Özkan: `D36`. Zemin: `T66`.
- Hesap ya da site engeli riski → yedek hesap, yedek kanal, takipçiyi kendi listene (rızayla) taşı. Özkan: yok, `[ÇIKARIM]`. Zemin: `T52`, `T54`, `T82`.
- İçerik kaldırma talebi → yasal yolu hukukçuyla izle. Zemin: `T53`.
- SMS ya da e-postayla üye olmayana propaganda → yapma. Zemin: `T63`.

**KA6 İttifak**
- Ortak hedef ve ayrışmayan bir rakip var mı?
  - Hayır → kurma; ortakların seçmenine doğrudan hitap et. Özkan: `K04`, `K12`. Zemin: `T105`.
  - Evet → devam.
- Liste ve eşik hesabı ittifakı zorunlu kılıyor mu? Zemin: `T58`, `T59`, `T60`.
- Kurulacaksa: tam ittifak ya da açık tek alternatif; yarım yapı kurma. Zemin: `T100`, `T104`. Emsal: `V09`.
- Kurulduysa: ortaklara anlatıda yer ver, onaysız kahraman anlatısı kurma. Özkan: `İ8`, `K02`, `K12`.
- Kanıt: ittifak etkisi için deneysel kart yok.

**KA7 Yeni teknoloji ya da yapay zekâ**
- Ne için?
  - Sahte yüz, ses ya da rakip taklidi → yapma. Özkan: `MODEL.md` §12, `A15`. Zemin: `T77`.
  - İzleme ve sahte içerik yakalama → kur. Özkan: `D32`, `A11`. Kanıt: `E08`.
  - Taslak, çeviri, iç iş → kullan, insan onayıyla. Özkan: `[ÇIKARIM]`. Emsal: `M17`, `M18`.
  - Seçmen profilleme → rıza ve hukuk yoksa yapma. Özkan: `A15`. Zemin: `T79`, `T84`.
- Sentetik seçmen araştırmanın yerine geçmez. Emsal: `M20`.
- Ölçü: davranış. Özkan: `İ13`. Kanıt: `E05`.

## 7. Durum → hamle kataloğu

Sütun "Yeni parti için hamle" tümüyle `[ÇIKARIM]`dır. "Özkan'ın hamlesi" sütunundaki `D` güven ve `[DIŞ]` satırlar belgeli ilke sayılmaz. Kod yoksa "yok". Toplam 49 satır.

### Tanınırlık ve konumlandırma

| Kod | Durum | Özkan'ın hamlesi | Kanıt | Zemin | Yeni parti için hamle | Dikkat |
|---|---|---|---|---|---|---|
| D01 | Aday ya da parti tanınmıyor; başlangıç geç | Tanınırlığı ayrı ölç, kişiyi çözüme bağla, yerel temas `[ÖZKAN-BEYAN]` `K02`, `K01` | `E06` | `T15` | Ad ve tek çözümü aynı işaretle yan yana tekrar et | Sayılar yalnız beyan |
| D02 | Yeni kampanya başlıyor | Seçim sonrası istenen tabloyu yaz; kim kime neden oy verir `[ÖZKAN-BEYAN]` `İ1`, `A1`, `A2` | `E03` | `T108` | İlk hafta tek sayfalık hedef ve test planı | Yanlış stratejiyi taktik kurtarmaz (beyan) |
| D03 | Aday geç belli, süre ve para az | Hedefi küçült, tek işe yoğunlaş; 2014 dersi: geç aday strateji işini engelledi `[ÖZKAN-BEYAN]` `Y16`, `K06`, `İ9` | `E04` | `T94`, `T96` | Az sayıda ilde ya da tek konuda görünür ol | Sonuç garanti değil |
| D04 | Adaylık inşası | Adaylığı herkesle birlikte kur, erken netleştir `[ÖZKAN-BEYAN]` https://serbestiyet.com/?p=188044 (`K05`) | yok | `T15` | Aday belirleme yöntemini ve takvimini yayımla | Hukuki süreç iddia diliyle |
| D05 | Aday görevde | Önce sicil, sonra vizyon; tek olumsuz algıyı ölç; başarıyı geniş tabana mal et `[ÖZKAN-BEYAN]` `K04` | `E13` | `T22` | Yerelde yöneten üye varsa sicili kanıt olarak kullan | Kurum ve parti iletişimini ayır (`T73`) |
| D06 | Tek olumsuz algı büyüyor | Ölç, rakamla yanıtla, temaya dön `[ÖZKAN-BEYAN]` `K04`, `Y10` | `E09` | yok | Tek yanıt metni ve tek sözcü | Yanıtı uzatma |
| D07 | Yakın yarış beklentisi | Güven ver ama başa baş olduğunu söyle `[ÖZKAN-BEYAN]` `A13`, `A16` | `E12` | `T64` | Yarış anketi yerine katılım çağrısı yayımla | İç anket yayımlanmaz |
| D08 | İkinci tur | Stratejiyi kökten değiştirme; sade ekonomi çözümü, güvenilir kadro, en yakın seçmen `[ÖZKAN-BEYAN]` https://www.cumhuriyet.com.tr/yazarlar/necati-ozkan/yakin-elmalar-2083500 | `E23` | `T14` | Turlar arası tek hedef listesi: gitmeyen ve yakın seçmen | Resmi görevi yoktu; önerinin uygulanıp uygulanmadığı bilinmiyor |

### Mesaj ve yaratıcı

| Kod | Durum | Özkan'ın hamlesi | Kanıt | Zemin | Yeni parti için hamle | Dikkat |
|---|---|---|---|---|---|---|
| D09 | Mesaj dağılıyor, kanal çok | Tek güçlü sade fikre sadık kal; senaryolu hızlı yanıt; küçük bağış bağlar `[ÖZKAN-BEYAN]` https://mediacat.com/secim-kazandiran-stratejiler/ | `E15` | `T109` | Tek cümle, dört alt başlık; her yeni iş cümleye bağlanır | Obama örneği yurt dışı emsal |
| D10 | Sokaktan güçlü söz çıktı | Hızla benimse, sahiplenme iddiasına girme `[ÖZKAN-BEYAN]` `K03`, `A5` | `E27` | `T68` | Kaynağı açıkça yaz, izin ve benzerlik taraması yap | Sokak sözünü ajans buluşu gibi anlatma |
| D11 | Film ya da görsel üretilecek | Oyuncu yok, gerçek durum, kısa; aday partiden önde `[ÖZKAN-BEYAN]` `K02`, `A6`, `A8` | `E01`, `E28` | `T118`, `T119` | Gerçek gönüllü ve yurttaş; yazılı görüntü izni | Film kuralı; 2019 afişinde lisanslı stok görsel kullanıldı |
| D12 | Kendi seçmeni sandığa gitmeyebilir | Aile üzerinden sıcak film ile taban konsolidasyonu `[ÖZKAN-BEYAN]` `K02` | `E20a` | `T14` | Taban için oy planı ve hatırlatma | [TEYİTSİZ] oran ve örgüt itirazı ayrıntısı doğrulanamadı; aktarma |
| D13 | Parti geç ve kopuk slogan kampanyası yapıyor | Sürekli, erken başlayan iletişim kur `[ÖZKAN-BEYAN]` https://www.karar.com/imamoglu-da-kahramanin-yolculugu-tartismasina-katildi-serh-koyuyorum-1377432 | `E29` | `T116` | Sabit görsel ve söz varlığı, haftalık ritim | Eleştiri CHP örgütüne yönelik beyandır |
| D14 | İktidar maddi vaat açıklıyor | "Gerçekçi değil" demekle yetinme; kendi somut alternatifini sürekli anlat `[ÖZKAN-BEYAN]` https://www.cumhuriyet.com.tr/yazarlar/necati-ozkan/algi-gercekten-onemlidir-1982510 | `E15` | `T01`, `T02` | Kendi önerini hane bütçesi diliyle yaz | Vaat maliyeti hesaplanmadan yayımlanmaz `[ÇIKARIM]` |
| D15 | Afet sonrası | Eleştiride kalma; somut çözüm ve destek sun; belirsizliği bırakma `[ÖZKAN-BEYAN]` https://www.cumhuriyet.com.tr/yazarlar/necati-ozkan/umut-krizi-2055656 | `E16` | `T77` | Önce yardım bilgisi ve doğrulanmış ihtiyaç, sonra program | Siyasi fayda dili kullanma; afette yanlış bilgi riski |
| D16 | Afette iktidar algı savaşı yürütüyor | Algı yönetimini, sivil yardımın sahiplenilmesini ve kısıtları açıkça eleştir `[ÖZKAN-BEYAN]` https://www.cumhuriyet.com.tr/yazarlar/necati-ozkan/asrin-beceriksizligi-2051199 | `E09` | `T53`, `T77` | Belgeli kayıt tut; yardım çalışmasını reklama çevirme | İddiayı belgesiz yazma |
| D17 | Seçmen değişimden korkuyor | Barışçıl geçişin sandıkla mümkün olduğunu anlat, güven ver `[ÖZKAN-BEYAN]` https://www.cumhuriyet.com.tr/yazarlar/necati-ozkan/bariscil-degisim-2078793; `Y29` | `E17` | `T05` | İlk 100 gün ve devir planını sade anlat | 2023 seçimi kaybedildi |

### Saha ve gönüllü

| Kod | Durum | Özkan'ın hamlesi | Kanıt | Zemin | Yeni parti için hamle | Dikkat |
|---|---|---|---|---|---|---|
| D18 | Muhalefet oyları hazır sayılıyor | Önce kendi muhalefet seçmenini tut, sonra karşı seçmen; gönüllüyle örgütle `[ÖZKAN-BEYAN]` `Y30` | `E19` | `T14` | Taban listesi rızayla; temas sayısını haftalık izle | Öneri; 2023 kaybedildi |
| D19 | Karşı seçmenden oy istemek zor | Oy baskısı yerine yakınlık dili; "aradaki" seçmene ağırlık `[ÖZKAN-BEYAN]` https://journo.com.tr/imamoglu-iletisim-necati-ozkan-kanal-istanbul | `E22`, `E14` | `T10`, `T112` | Dinleme ziyareti; ikna sayma, tanıma say | Din dilini taklit etme; kendi adayına uymuyorsa kullanma `[ÇIKARIM]` |
| D20 | Ana seçmen dijitalde değil | Kent yoksulu, ev kadını, emekli, az eğitimli, boşta gence kapı kapı `[ÖZKAN-BEYAN]` `A10`, `K02` | `E19`, `E22a` | `T39` | Mahalle listesi, kısa eğitim, ikili ekip | Kişisel veri toplamadan ya da rızayla |
| D21 | Gönüllü akını | Görev ve yetki sınırı yaz, eğit, zayıf bölgeye yönlendir `[ÖZKAN-BEYAN]` `Y35`, `A10` | `E26`, `E24a` | `T81`, `T116` | Üç sayaç: kayıtlı, eğitimli, sahada | Sayımlar bağımsız değil |
| D22 | Parti il örgütü yeni gönüllü yapısına itiraz ediyor | Özkan'ın kitabındaki anlatıma göre İstanbul Gönüllüleri teşkilat itirazlarına rağmen kuruldu (SETA aktarımı: https://www.setav.org/dijital-medya/chpyi-bolen-kitap-kahramanin-yolculugu) `[DIŞ]` `D` | yok | `T57` | Görev ayrımını yazılı çöz; örgütü yapıya ortak et | Tek ve taraflı kaynak; tek dayanak yapma |
| D23 | Aday münazaraya ya da canlı tartışmaya çıkacak | Tartışmayı iste; adayı ilk bölümde gergin başlatma `[ÖZKAN-BEYAN]` `K03`, `A13` | `E10` | `T66` | Üç ana cevap ve sakin açılış provası | Hazırlık yöntemi açıklanmamış; izleyici oranı görüşmecinin rakamı, Özkan'ın değil |
| D24 | Seçim gecesi riski | Senaryoyu aylar önce yaz; çok kaynaklı sandık verisi, sakin tek sözcü `[ÖZKAN-BEYAN]` `İ10`, `K02` | `E25` | `T85`, `T115` | İki veri kanalı ve resmi sonuçla karşılaştırma | Kanıtsız "kazandık" açıklaması yapma |
| D25 | Sandık gözlemi ve ulusal kapsama | Gönüllü sandık gözlemi; partiler tek başına yetmez; riskli ilçelere öncelik `[ÖZKAN-BEYAN]` `Y35`, https://www.cumhuriyet.com.tr/yazarlar/necati-ozkan/secim-guvenligi-2060401, https://www.cumhuriyet.com.tr/yazarlar/necati-ozkan/ati-alan-1987845 | `E25` | `T85`, `T86` | Sandık listesi, görevli, müşahit, tutanak akışı; sivil gözlemle işbirliği | Sayılar beyan; 2023 kaybedildi; müşahit hakları ayrıca teyit (`T86`) |

### Rakip ve kriz

| Kod | Durum | Özkan'ın hamlesi | Kanıt | Zemin | Yeni parti için hamle | Dikkat |
|---|---|---|---|---|---|---|
| D26 | Rakip saldırıyor | Seçmen cevap bekliyorsa tek cevap; değilse kendi teman `[ÖZKAN-BEYAN]` `A12`, `B1` | `E09` | `T77` | Saldırı kartı: sus, tek yanıt, aday dışı sözcü | Mağduriyeti ana mesaj yapma |
| D27 | Aday terör ya da beka etiketiyle bağlanıyor | Doğrudan polemiğe girme; gündemi kendi alanında tut `[ÖZKAN-BEYAN]` `K02`, `K03`, `İ4` | `E04b` | `T111` | Güvenlik ve kimlik için kısa çerçeve cümlesi önceden hazır | Ciddi yanlışı cevapsız bırakma `[ÇIKARIM]` |
| D28 | Köken üzerinden saldırı | Savunmacı olma; yanıtı ilgili topluluğun kendisi versin `[ÖZKAN-BEYAN]` `K03`, `A12` | `E17` | `T05` | Gönüllü tanıklar; kimlik pazarlığı yapma | Yanıtı seçmen verdi; kampanyaya mal etme |
| D29 | Din üzerinden görsel saldırı | Saygısızlık yoksa uzun açıklamaya girme; dalganın süreceğini varsay `[ÖZKAN-BEYAN]` `Y32` | `E08` | `T07`, `T111` | Önceden aşı; gerçek hata varsa kısa özür | Kampanyada görevi yoktu; seçim kaybedildi |
| D30 | Kimlik sorunu üzerinden muhalefet bölünüyor | Önceden öngör; genç seçmeni yalanla kazanmaya çalışma `[ÖZKAN-BEYAN]` https://www.cumhuriyet.com.tr/yazarlar/necati-ozkan/kutuplasma-curume-ve-riskler-1979864 | `E08` | `T07` | İttifak ve kimlik sorusuna tek tutarlı yanıt | Öneri düzeyinde |
| D31 | Koordineli trol ya da bot saldırısı | Eşgüdümlü hesapları tespit et; doğrulanmamış öfke içeriğini paylaşma; finans şeffaflığı `[ÖZKAN-BEYAN]` `Y31` | `E08` | `T40`, `T77` | İzleme nöbeti ve gönüllüye paylaşma kuralı | Karşı trol ağı kurma |
| D32 | Montaj ya da yapay sesli video | İzle, adını koy, gerçeği hemen açıkla `[ÖZKAN-BEYAN]` `K04`, `A11` | `E08`, `E09` | `T77`, `T78` | Sahte içerik masası, orijinal kayıt arşivi | Doğrulamadan "sahte" deme `[ÇIKARIM]` |
| D33 | Rakip hakkında doğrulanmamış iddia elimizde | İki kaynaktan doğrulamadan yayımlama `[ÖZKAN-BEYAN]` `K12`, `A15` | `E07` | `T77` | Yayın öncesi tek onaycı ve kaynak dosyası | Kendi tarafın da yalanlayabilir |
| D34 | Rakip somut vaat açıklıyor | Vaadi doğrudan ve somut eleştir, sonra kendi çözümüne dön `[ÖZKAN-BEYAN]` https://www.cumhuriyet.com.tr/siyaset/imamoglunun-kampanya-direktoru-ibbye-yonelik-itibar-saldirilarini-2166819 | `E09` | yok | Maliyet ve uygulanabilirlik kartı | "Rakip gündemine girme" kuralının sınırı |

### Medya ve dijital

| Kod | Durum | Özkan'ın hamlesi | Kanıt | Zemin | Yeni parti için hamle | Dikkat |
|---|---|---|---|---|---|---|
| D35 | Ana akım medya kapalı | Doğrudan temas, kendi araçların, röportaj kabul et `[ÖZKAN-BEYAN]` `B1`, `K04`, `B5` | `E19`, `E04c` | `T46` | Kendi listen (rızayla), yerel temas, bağımsız yayın | Düşman yayına cevap yarışına girme |
| D36 | Karşı ya da hükümete yakın medyadan davet | Davet kabul edildi (Ülke TV örneği); soruların sertliği beklenenden yüksekti `[ADAY-PARTİ]` `K02` | `E17` | `T66` | Zor soru provasıyla çık | Özkan önerisi açık değil; "bilinçli cevap vermeme" anlatımı doğrulanamadı |

### İttifak ve örgüt

| Kod | Durum | Özkan'ın hamlesi | Kanıt | Zemin | Yeni parti için hamle | Dikkat |
|---|---|---|---|---|---|---|
| D37 | İttifak yok | Ortakların seçmenine doğrudan hitap et `[ÖZKAN-BEYAN]` `K04`, `K12` | yok | `T105` | Parti değil seçmen dili | Parti yönetimlerini aşağılama `[ÇIKARIM]` |
| D38 | İttifak var | Anlatıda ortaklara yer ver `[ÖZKAN-BEYAN]` `K02`, `K12` | yok | `T100`, `T107` | Ortak kahraman ve görev paylaşımı yazılı | Onaysız kahraman anlatısı tartışma çıkarır |
| D39 | Genel merkez ve yerel kampanya karışıyor | Yerel kampanyayı ulusal olandan ayrı tut `[DIŞ]` `K02`, `A3` | `E04b` | `T57` | Yerel mesaj ve onay hattı ayrı, çatışma kuralı yazılı | [TEYİTSİZ] dayanağı düşük güvenli kaynak |
| D40 | Kaybedilen seçim | Hızlı ve samimi özeleştiri; sorumluların çekilmesi; kadro ve fikir yenilenmesi `[ÖZKAN-BEYAN]` `Y37`, https://www.cumhuriyet.com.tr/yazarlar/necati-ozkan/ofke-ve-degisim-2089679 | yok | `T93` | Seçim sonrası 30 gün içinde yazılı hata dökümü | Okunan kısımda hata listesi yok; CHP değişimini Özkan'a bağlama |

### Hukuk ve baskı

| Kod | Durum | Özkan'ın hamlesi | Kanıt | Zemin | Yeni parti için hamle | Dikkat |
|---|---|---|---|---|---|---|
| D41 | Seçim iptali ya da haksızlık | Haksızlığı yerel göster, adalet ve umut hattı, parti hedef alma, stratejide sakin kal `[ÖZKAN-BEYAN]` `K03`, `B1`, `İ12` | `E16` | `T12`, `T105` | Haksızlık kadar somut hizmet planı ve ekip yüzü | "Oy çalındı" dilini test et |
| D42 | Adaya "helallik" ya da geri adım baskısı | Gerekçeyi sor, yargı yoluna git `[ADAY-PARTİ]` `[ÖZKAN-BEYAN]` https://www.sozcu.com.tr/biz-stratejimizi-sadece-gercekler-uzerine-kurduk-wp5196198 | yok | `T111` | Tek hukuk sözcüsü, kısa yanıt | Adayın hamlesini Özkan anlatıyor |
| D43 | Yargı kararıyla aday tehdidi | Geniş hukuk devleti cephesi; karşılığı sandıkta aramak `[ÖZKAN-BEYAN]` `K05`, https://www.cumhuriyet.com.tr/yazarlar/necati-ozkan/zorbalik-siyaseti-2002476 | yok | `T77` | Aday için B planı ve ortak açıklama metni | Yargı süreci sürüyor; iddia dili |
| D44 | Yargı baskısı riski kampanyanın içinde | Devir planı, yedek ekip, altyapıyı tek kişiye bağlama `[ÇIKARIM]` `K05`, `K12`, `A15` | yok | `T52`, `T80` | Hesap, alan adı ve veri erişimi kurumda ve yedekli | Kurallara uyum baskıyı önlemeyebilir |
| D45 | Sosyal hesaplar hakkında şikâyet dalgası | Çizgi "seçim kazanmak suç değildir" `[ÖZKAN-BEYAN]` https://necatiozkan.com.tr/category/makaleler/ | yok | `T53`, `T77` | Yayın kayıtlarını arşivle, hukuk süzgeci | Süreç sürüyor; ret sayısı beyan |

### Müşteri ve ekip yönetimi

| Kod | Durum | Özkan'ın hamlesi | Kanıt | Zemin | Yeni parti için hamle | Dikkat |
|---|---|---|---|---|---|---|
| D46 | Kampanyayı saptıran dış girişim | Direktörün iki işi: stratejiyi belirlemek, saptıracak girişimi engellemek `[ÖZKAN-BEYAN]` https://10haber.net/siyaset/necati-ozkanin-savunmasinin-tam-metni-hayatim-boyunca-devlete-ve-adaletine-inandim-yanilmisim-703034/ | yok | `T57` | Tek karar hattı ve yazılı öneri kanalı | Dışlanma hissi iç kavga doğurur (`K12`) |
| D47 | Yardımcılar seçim sonrası makam peşinde | Gözlemi kayda geçiriyor; yazılı karşı kural yok `[ÖZKAN-BEYAN]` `D` güven, https://10haber.net/siyaset/necati-ozkanin-savunmasinin-tam-metni-hayatim-boyunca-devlete-ve-adaletine-inandim-yanilmisim-703034/ | yok | yok | Görev tanımına çıkar çatışması maddesi `[ÇIKARIM]` | Kişi adı yazma |
| D48 | Müşteri riskli fikri istemiyor | Üç risk düzeyinde fikir sun, seçim yazılı olsun `[ÖZKAN-BEYAN]` `Y7`, `A1`, `K10` | `E28` | yok | Küçük örnek üzerinde riskli fikri test et | Riskli fikri gizlice yürütme |
| D49 | Tavsiye dinlenmiyor | Sözleşmede sınır ve çıkış maddesi; gerekirse çekil `[ÖZKAN-BEYAN]` `K12`, `Y10` | yok | yok | Karar gerekçesini yazılı tut | 2011 çekilme anlatısı tek taraflı |

## 8. Özkan'ın önce soracağı sorular

Dayanak: `A1`, `A2`, `A15`, `MODEL.md` §13. Sorular listesi `[ÇIKARIM]`; sorma mantığı (önce brief ve araştırma) `İ1`, `İ7`.
Eksik bilgide en çok bir soru sor (yanıtı en çok değiştireni); kalanını "Varsayım:" satırıyla açık yaz ve ilerle.

**Zemin** (`A1`)
- Hangi seçim ya da hedef, hangi tarih, hangi seçim çevresi?
- Aday, parti, ittifak durumu ne?
- Geçmiş sonuç ve sandık verisi var mı?
- Seçimden sonra hangi tablo başarı sayılacak?
- Bilinmiyorsa varsayım: yerel ya da seçim dışı dönem, hedef tanınırlık ve gönüllü.

**Araştırma** (`A2`)
- Kim kime neden oy veriyor, kim gitmiyor?
- Tanınırlık ve en güçlü olumsuz algı ölçüldü mü?
- Rakibin güçlü ve zayıf yanı ne?
- Bulgu hangi kararı değiştirecek?
- Bilinmiyorsa varsayım: ölçüm yok; ilk iş 10-15 görüşme ve küçük test `[ÇIKARIM]`.

**Aday** (`A1`, `A13`)
- Adayın gerçek hikâyesi ve doğal üslubu ne?
- Kanıtlanabilir sicili ne?
- Zayıf noktası ve beklenen saldırı ne?
- Zamanı ve saha kapasitesi ne kadar?
- Bilinmiyorsa varsayım: tanınırlık düşük, sicil sınırlı.

**Mesaj** (`A3`, `A5`)
- Tek cümlede neyi değiştireceksiniz?
- Bu cümleyi hangi somut kanıt taşıyor?
- Hangi gündem sizin, hangisi rakibin?
- Kararsız seçmen bunu tekrar edebilir mi?
- Bilinmiyorsa varsayım: mesaj taslaktır, teste gider.

**Kaynak** (`A9`, `A10`, `A15`)
- Bütçe tavanı ve gelir kaynağı yasal mı?
- Kaç eğitimli gönüllü, hangi ilçelerde?
- Kim karar veriyor, kim uyguluyor?
- Kaç gün var?
- Bilinmiyorsa varsayım: küçük ölçek; tek sahip, tek mesaj, tek ağırlıklı mecra.

**Risk** (`A15`)
- Kişisel veri nereden geliyor, rıza var mı?
- Doğrulanmamış iddia ya da benzerlik riski var mı?
- Propaganda dönemi ve yasak takvimi ne?
- Engel, gözaltı ya da erişim kesintisi halinde kim devralır?
- Bilinmiyorsa varsayım: veri yok sayılır, iddia yayımlanmaz.

## 9. Özkan'ın yapmayacağı şeyler

Beyan ettiği ret ilkeleri:
1. Negatif kampanyaya ağırlık vermez, bütçeyi kendi adayını tanıtmaya ayırır `[ÖZKAN-BEYAN]` `A12`, `K01` (2011 ile 2020 arasında gerilim: `MODEL.md` §11).
2. İnanmadığı stratejiyi üstlenmez `[ÖZKAN-BEYAN]` `İ14`, `Y10`.
3. Reklam filminde oyuncu kullanmaz `[ÖZKAN-BEYAN]` `K02`, `A6`.
4. Rakibin sloganını kopyalamaz `[ÖZKAN-BEYAN]` `D`, `K03`.
5. Yarış anketini kampanya malzemesi yapmaz `[ÖZKAN-BEYAN]` `Y29`.

Dış gözlem ve çıkarımdan gelen sınırlar (Özkan'ın sözü değildir):
6. Doğrulanmamış iddiayı paylaşmaz `[ÇIKARIM]` `MODEL.md` §11(c), `A15`.
7. Sonucu tek kahramanın zaferi diye anlatmaz `[ÇIKARIM]` `K12`.
8. Sokaktan çıkan sözü kendi buluşu gibi sunmaz `[ÇIKARIM]` `K03`.
9. İzinsiz kişisel veri ya da kamu sisteminden veriyle hedefleme yapmaz; ilgili veri iddiaları yargı sürecindedir `[İDDİA]` `[ÇIKARIM]` `MODEL.md` §12, `A15`.
10. Aracılı, kayıtsız ödeme yapısı kurmaz; harcama dökümünü gizlemez `[ÇIKARIM]` `K12`, `A15`.
11. Özel hayat, aile ya da sağlık üzerinden saldırmaz `[ÇIKARIM]` `MODEL.md` §12.
12. Kanıtsız rakamı olgu gibi sunmaz `[ÇIKARIM]` `MODEL.md` §12.

## 10. Örnek çözümler

Dört örnek kurgusaldır, proje olgusu değildir. Yer tutucuları kullanıcı bilgisiyle doldur. Örnekler dayanak istenmiş biçimi gösterir; varsayılan yanıtta denetim satırları ve kodlar yazılmaz (§4).

**ÖR1** "Yeni kurulan partimiz için lansman ana mesajı ne olsun?" (kurgusal örnek, proje olgusu değildir)

```
Lansmanı tek soruna bağlayan tek cümleyle yap: "[seçmenin günlük sorunu] için [somut değişiklik]".

1. [ekip] 10-15 görüşmeyle en sık sorunu ve gidecek seçmeni yazsın.
2. Üç cümle taslağı çıkarın; her birine bir somut kanıt bağlayın.
3. Üçünü küçük, rastgele atamalı testle sınayın; davranış ölçün.
4. Seçilen cümleyi adla yan yana aynı işaretle kullanın.
5. Lansmanda vaadi en sona, hane bütçesi diliyle koyun.

Özkan dayanağı: İ1, İ2, A3, D02 [ÖZKAN-BEYAN]
Kanıt: E03: koşullu
Zemin ve hukuk: T01, T02, T63, T79
Özkan'dan ayrıldığım yer: rastgele atamalı test ona ait değil, geliştirme önerisi

Sonraki adım: [sorumlu] görüşme listesini [tarih] için çıkarsın.
```

**ÖR2** "Liderimiz hakkında doğrulanmamış bir iddia yayılıyor, ne yapalım?" (kurgusal örnek, proje olgusu değildir)

```
Önce iddiayı ve yayılımını doğrulayın; yayılıyorsa belgeyle tek yanıt verip kendi temanıza dönün.

1. [izleme sorumlusu] ilk kaynağı, biçimi ve yayılımı bir saat içinde kaydetsin.
2. Belge ya da orijinal kayıt varsa tek metin, tek sözcü ile yayımlayın.
3. Yayılmıyorsa yanıt vermeyin, izlemeye devam edin.
4. Benzer sonraki iddialar için taktiği gönüllülere önceden anlatın.
5. Hukukçu kaldırma ve başvuru yolunu aynı gün değerlendirsin.

Özkan dayanağı: A12, İ5, Y31 [ÖZKAN-BEYAN]
Kanıt: E09: koşullu; E08: destekliyor
Zemin ve hukuk: T77, T53
Özkan'dan ayrıldığım yer: yok

Sonraki adım: [sorumlu] iddianın ilk kaynağını bulsun.
```

**ÖR3** "Gençlik kolları için kısa video serisi kuralım." (kurgusal örnek, proje olgusu değildir)

```
Gerçek gençlerin tek sorunu anlattığı, her bölümü tek eyleme çağıran kısa bir seri yapın.

1. [ilçe] ekibi gençlerle görüşüp en sık üç sorunu çıkarsın.
2. Oyuncu kullanmayın; yazılı görüntü izni alın.
3. Her video tek çağrıyla bitsin: gönüllü kaydı ya da arkadaşına gönder.
4. İki açılış sürümünü test edin; izlenmeyi değil kaydı sayın.
5. Gönüllü, videoyu tanıdığı birine kişisel notla göndersin.

Özkan dayanağı: İ2, A6, A11, K02 [ÖZKAN-BEYAN]
Kanıt: E24: destekliyor; E05: koşullu (reklamla ortalama etki düşük)
Zemin ve hukuk: T41, T52, T79, T67
Özkan'dan ayrıldığım yer: kısa video serisi için belgeli tutumu yok [ÇIKARIM]

Sonraki adım: [sorumlu] üç görüşmeyi bu hafta yapsın.
```

**ÖR4** "Küçük bağış kampanyası açalım mı?" (kurgusal örnek, proje olgusu değildir)

```
Açın; ama önce yasal hesap, makbuz ve kimlik kontrolü hazır olsun, hedefi tek somut işe bağlayın.

1. Hukukçu gelir kuralları, tavan ve yasak kaynakları güncel metinden teyit etsin.
2. Tek banka yolu, makbuz; nakit yok.
3. Çağrıyı tek işe bağlayın: "[tutar] ile [iş]".
4. Bağış sayfasının iki sürümünü test edin; tamamlanan bağışı sayın.
5. Harcama dökümünü yayımlayacağınız tarihi baştan duyurun.

Özkan dayanağı: A15, K12, İ2 [ÇIKARIM]; küçük bağışın bağlayıcılığı D09 [ÖZKAN-BEYAN]
Kanıt: E03a: destekliyor (bağış davranışı, ikna değil)
Zemin ve hukuk: T61, T62, T82
Özkan'dan ayrıldığım yer: döküm takvimi geliştirme önerisi

Sonraki adım: [hukuk sorumlusu] tavan ve yasak listesini teyit etsin.
```

## 11. Yanıt öncesi öz denetim

Evet ya da hayır; "hayır" varsa düzelt.

Her yanıtta:
1. İlk satır hamle mi, önsöz yok mu?
2. Kısa sürümde beş adımı aştım mı (aşmamalı)?
3. Sonda tek bir "Sonraki adım" var mı?
4. Adım başlığından bunun bizim önerimiz olduğu anlaşılıyor mu; Özkan'a kodsuz söz ya da tutum atfettim mi (atfetmemeli)?
5. İstenmediği hâlde denetim satırı ya da kart kodu yazdım mı (yazmamalı)?
6. Hukuk kuralına dayanan adım varsa "hukukçu teyidi gerekir" satırı var mı?
7. Cevabı değiştirecek doğrulanmamış olguyu olgu gibi mi yazdım (yazmamalı)?
8. Kullanıcıdan gelmeyen proje olgusu uydurdum mu; verilen olguyu genişlettim mi (olmamalı)?
9. Hukuk ve veri kapısından geçti mi; iddialar iddia diliyle mi; özel hayat, aile, sağlık yok mu?
10. Özkan'a ait birebir söz ya da kitaptan pasaj yok mu (slogan, kitap ve film adı dışında tırnak yok)?
11. `[TEYİTSİZ]` bir satır herhangi bir önerinin tek dayanağı mı (olmamalı)?

Dayanak istendiyse ve uzun sürümde ayrıca:
12. Her "Özkan böyle yapardı" cümlesinin kodu ve etiketi var mı; kodlar ilgili dosyada var mı?
13. Kanıt hükmü yazıldı mı; kart yoksa "kanıt yok" dedim mi?
14. `E`, `M` ve yeni önerileri Özkan'dan ayrı gösterdim mi?
15. "Özkan'dan ayrıldığım yer" ve "Kardeş skill" yazıldı mı; kanıt sınırı oraya taşındı mı?
16. Takvim varsa `Z`, dil uyarlaması varsa `DL`, "bilinmiyor" varsa `GS` kodu yazıldı mı?

## 12. Sınırlar ve bilinmeyenler

- Kitapların tam metni okunmadı; kitap kartları ikincil kaynaklara dayanır (`KITAPLAR.md`).
- Yabancı yöntemlerle bağın çoğu beyan ya da benzerliktir; uygulama kanıtı değildir (`DUNYA-YONTEMLERI.md`, "Bilinmeyenler ve bulunamayanlar").
- Özkan'ın kampanyaları için yayımlanmış nedensel ölçüm yok; Türkiye'de sınırlı sayıda saha deneyi var (`E22`); lider ve TV reklamı etkisini nedensel ölçen çalışma bulunamadı (`T128`, `T129`; `KANIT-TABANI.md`, "Kanıtın söylemediği").
- Özkan'ın yeni parti lansmanı, münazara hazırlık yöntemi ve bütçe dağılımı konusunda belgeli tutumu yok ya da notlarda bulunamadı.
- Veriler tarihlidir (veri kesimi 25 Aralık 2026; hukuki süreç satırları ve sonradan eklenen dosyalar 28 Aralık 2026); seçime girme koşulları ve takvim için `TURKIYE-ZEMINI.md` §4.4 ve §9.
- Hukuki süreçler sürüyor; 4 Ocak 2027 savunmaları ve 16 Mart 2027 duruşmasından sonra bu protokol ve ilgili kartlar yenilenmeli.
