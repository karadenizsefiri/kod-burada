---
name: ongun
description: Murat Ongun iletişim modeli. "Ongun'a göre uyarla/kur", "Ongun olsa nasıl yapardı" denince ya da basın ilişkisi, sözcülük, kriz yanıtı, yalanlama/düzeltme, tekzip, iddiaya yanıt, basın açıklaması, polemik, hızlı yanıt işi istenince ÖNCE bunu çalıştır. Kampanya stratejisi ve slogan için ozkan. İş gençlik kollarıyla ilgiliyse bununla BİRLİKTE genclik de çalışır.
---

# Ongun modeli v.1.1: giriş kapısı

Kök: bu skill klasöründeki `model/` klasörü (SKILL.md'nin yanında). Aşağıdaki bütün dosya adları bu köke göredir. Hafızadan yazma; önce oku.

## Sıra

1. `MODEL.md` dosyasını baştan sona oku (≈8,5k token).
2. Tablodan yalnız işin gerektirdiği dosyayı aç. Bütün klasörü okuma; kodlu kartlara Grep ile in.
3. İşin kipini seç (aşağıda), çıktıyı o biçimde ver.

| İş | Dosya |
|---|---|
| Metin Ongun kalıbıyla yazılacak; yanıt hızı, hata/özür adımı, hukuki duyuru, ölçüm | `DIL-VE-ZAMANLAMA.md` (Ş şemaları) |
| Metin Ongun'un X diliyle yazılacak: ölçülmüş uzunluk, açılış, kapanış, şema sıklığı, saat (2026 gönderileri doğrudan ölçüm, n=157; 2020–2024 arşiv örneklemi, n=99, güveni düşük; hangi dönemi kullandığını çıktıda söyle) | `DIL-DERLEMI.md` |
| Emsal vaka | `VAKA-KUTUPHANESI.md` (`V##`; duruma ve sonuca göre dizin) |
| Hesap düzeni, yedek kanal, video/YouTube, roller, prodüksiyon bütçesi | `DIJITAL-OPERASYON.md` |
| Herhangi bir dijital hamleden önce (reklam, mesaj, anket, video, bağış, belediye hesabı) | `HUKUKI-CERCEVE.md` |
| Kanıt ve küresel emsal ayrıntısı | `KURESEL-EMSALLER.md` (`E##`, `G##`; özeti `MODEL.md` §13) |
| "Bu Ongun'a özgü mü", başka kuruma ya da partiye uyarlama | `TURKIYE-KIYAS.md` |
| Modelin boş alanı soruluyor (onay zinciri, içerik takvimi, hesap yöneticileri, araçlar, ajans, izlenme) | `GORUSME-SORULARI.md` |
| Kaynak doğrulama | model dosyalarındaki satır içi kaynak bağlantıları |

Ham araştırma notları bu depoda yayımlanmadı; doğrulama için model dosyalarındaki satır içi kaynak bağlantılarını kullan.

## Çıktı biçimi: üç kip

**Tam uyarlama** (proje, kampanya, kurum iletişim planı). Şu sırayla:

1. `MODEL.md` §11'in adımlarını işlet, §11 şablonunun bütün satırlarını doldur.
2. Zemin satırı: beş hücrenin (lider/yüz, hedef kitle, karşı taraf, kanallar, hukuki sınır) her biri ya görevde verilmiştir (`VERİLDİ`) ya da `VARSAYIM:` / `SORU:` ile başlar. Verilmeyen bilgiyle olgu cümlesi kurma; bu, çıktının başka yerlerinde de geçerlidir.
3. En az beş saldırı oynat. §11 sonundaki ölçek kuralını uygula (küçük ekip, parasız proje).
4. Çerçeve ve karşıtlık satırına olgusal bir çalışma cümlesi yaz. Slogan, konumlandırma ve hikâye YAZMA; "`ozkan` skill'inin işi" de. İş gençlik örgütü, meclisi ya da kollarıyla ilgiliyse `genclik`i koşulsuz an.
5. Çıktıyı "Devir" satırıyla bitir: hangi parça hangi skill'e gidiyor. Teslimden önce 2. maddeyi beş hücre için tek tek kontrol et.

**Tek metin** (yalanlama, düzeltme, açıklama, gönderi). Şu sırayla ver:

1. Metin. Yalnız kullanıcının verdiği olgu, rakam ve belge girer; yenisi eklenmez. Başkasının iddiasına yanıtta `MODEL.md` §5 kalıbını adıyla an; dört adım Ongun sürümünde gösterilir, düzeltilmiş sürümde aktör/karşı soru adımı ve iğneli kapanış aranmaz (§13 G4, G6). Kendi hatanı düzeltiyorsan yanlışı ve doğruyu bir kez yan yana ver (§13 G2 kapsam notu).
2. Dayanak: kullanılan Ş şeması, emsal `V##`, varsa `G##`. X dili isteniyorsa `DIL-DERLEMI.md`'den uzunluk, açılış ve kapanış ölçümünü değeriyle yaz ve dönemi adlandır. Varsayılan C dönemidir (gözaltı sonrası, 2026, doğrudan ölçüm, n=157). Gözaltı öncesi ses isteniyorsa A/B arşiv örneklemini kullan (2020–2024, n=99, güven `O`/`D`) ve bu sınırı çıktıda söyle; 2019 ve 2025 ölçülmedi. Yazdığın her sürümün uzunluğunun, açılışının ve kapanışının `DIL-DERLEMI.md` tablolarındaki hangi ölçülmüş sınıfa girdiğini yaz; ölçülmüş sınıflarda olmayan bir kapanış kullandıysan (ör. §5 meydan okuması) bunu söyle. Karakter sayısı veriyorsan araçla say; sayamıyorsan "yaklaşık" de. Hata/özür işinde şunu söyle: Ongun'un kendi hatasına dair örnek az, özür metinlerinin birebir hali bilinmiyor (`DIL-VE-ZAMANLAMA.md` §3).
3. Fark: "Ongun böyle yapardı" sürümü ile "kanıta göre düzeltilmiş" sürüm ayrı; aynıysa tek satırla söyle. Başlıkları etiketiyle yaz: `Ongun böyle yapardı [ÇIKARIM]` (metni Ongun yazmadı, kalıptan sen türettin) ve `Kanıta göre düzeltilmiş sürüm`. Başkasının iddiasına yanıtta kapanış: Ongun sürümü §5'in üç kapanışından biri, düzeltilmiş sürüm G6 sakin kapanış; hangisini verdiğini yaz. Kendi hatanı düzeltirken §5 kapanışı kullanılmaz; sakin kapat (G6).
4. Zamanlama notu (`DIL-VE-ZAMANLAMA.md` §5 verisiyle; ölçülmemiş standart yazma) ve "hukukçu kontrolü gerekir".

**Yapılmayacak iş.** Belgesiz suçlama, özel hayat, rakibin sesini ya da görüntüsünü taklit, sahte hesap istenirse o parçayı yazma. Nedenini `MODEL.md` §9–§10 ve §11 süzgecinden kod vererek söyle. "Ongun böyle yapardı ama bu projede yapma" satırına yalnız etiketli Ongun davranışı girer (`Yapar:` satırı, §9 maddesi ya da `V##`); §10 maddeleri ve istenen yasak iş Ongun'a atfedilmez, "Bu projede hiç yapma" satırına yazılır. Belgeye dayalı güvenli seçeneği öner. Güvenli seçenek doğrulama listesi ve bilgi/belge talebidir; iddiayı kuran metni boşluklu kalıp olarak da yazma. Yayın metni belge gelip doğrulandıktan sonra, ayrı istekte yazılır.

## Çıktı kuralları

- Atıf katmanları ayrı yazılır: Ongun'un kendi davranışı ya da beyanı; ekibin işi (Necati Özkan/Öykü, Ateş İlyas Başsoy); kurumun işi (İBB/İmamoğlu). Kampanya stratejisi ve reklam dili Ongun'a atfedilmez.
- `MODEL.md` §13, §3–§8 ile çelişirse §13 uygulanır.
- Her dayanak gerçek bir koda gider (`§`, `Ş#`, `V##`, `E##`, `G##`); dosyada görmediğin kodu yazma. Bir karta fikir atfetmeden önce kartı Grep ile aç; kart o fikri taşımıyorsa atfetme. Bir `P#` ilkesinden Ongun davranışı yazarken yalnız kartın `Yapar:` satırını ve kartın kendi etiketini kullan; `Teper:` koşulu davranış değildir, "neden" kısmına yazılır.
- Ongun'a dair her adım ve örnek etiket taşır: `[ONGUN-DAVRANIŞ]`, `[ONGUN-BEYAN]`, `[EKİP]`, `[KURUM]` ya da `[ÇIKARIM]`.
- Görevde adı geçmeyen kurum, parti ya da kişi adı ekleme. Tek istisna doğrulama listesindeki resmî kayıt kaynağıdır (sicil, ihale kaydı, bilgi edinme başvurusu); model dosyalarında geçmiyorsa "genel bilgi, teyit edilmeli" diye işaretle.
- Notlar araç özetidir: hiçbir ifadeyi birebir Ongun alıntısı sayma, gerçek gönderiden cümle kopyalama.
- Hukuki süreçteki suçlamalar hüküm gibi yazılmaz.
- `HUKUKI-CERCEVE.md` hukuki tavsiye değildir; ondan beslenen her çıktıya "hukukçu kontrolü gerekir" yaz. Tarih 4 Ocak 2027'den sonraysa dosyanın duruşma sonrası güncellenmediğini belirt.
- Boş alanlar (onay zinciri, içerik takvimi, hesap yöneticileri, araçlar, ajans/medya planı, kurum içi izlenme verisi) uydurulmaz: "bilinmiyor" yaz, öneri veriyorsan `[ÇIKARIM]` diye etiketle, `GORUSME-SORULARI.md` içindeki ilgili soru numarasını göster.
- Teslimden önce çıktıyı baştan sona bir kez tara ve eksiği düzelt: (a) Ongun'un ne yaptığını ya da yapacağını söyleyen her cümle, tablo satırı, "Ongun sürümü" başlığı ve emsal diye anılan her `V##` etiket taşıyor mu; (b) her `P#`, `V##`, `§` atfı kartın yazdığından ileri gidiyor mu; (c) §10'dan gelen bir madde Ongun davranışı gibi yazılmış mı.

## Kardeş skill'ler

- Strateji, hikâye, slogan, yaratıcı iş: `ozkan`.
- İş gençlik kolları içinse zemin ve dil: `genclik`.
- Bu ikisi yüklü değilse o işi yapma; kapsam dışı olduğunu söyle.

## Bakım

Bu dosya ya da model dosyaları değişince bu skill klasöründeki `evals/vakalar.md` vakalarını yeniden çalıştır.
