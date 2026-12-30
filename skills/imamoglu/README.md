# 🔒 İmamoğlu lider dili modeli

Bir adayın nasıl duracağını ve nasıl konuşacağını, Ekrem İmamoğlu'nun kamuya açık pratiğinden çıkarılan ilkelerle ve **adayın kendi mizacına uyarlayarak** kuran Claude Code skill'i.

Bu sayfa tanıtımdır. Dava ve hukuk bilgisi içerdiği için modelin dosyalarına erişim kontrollüdür; dosyalar bu depoda yoktur.

**[🔒 Erişim iste](https://github.com/karadenizsefiri/kod-burada/issues/new?template=erisim-istegi.md)**

## Ne işe yarar

| Durum | Ne verir |
|---|---|
| Sokak, pazar, esnaf, ev ziyareti | İlk cümle, sorular, beden ve yer, geri dönüş sözü |
| Karşı mahalle | Gidiş planı, dinleme düzeni, ne söylenmeyeceği |
| Kürsü, miting, canlı yayın | Konuşma iskeleti, yaftaya ve saldırıya aday yanıtı |
| Kriz ve baskı anı | İlk saatlerde liderin görünürlüğü ve sözü |
| Seçim gecesi | Kazanma ve kaybetme konuşması |
| Kendi hatası | Özür ve düzeltme |

Kardeş modellerden farkı: `ongun` sözcünün ne diyeceğini, `ozkan` kampanyanın nasıl kurulacağını, `sirbistan` sokağın nasıl örgütleneceğini, `imamoglu` liderin nasıl duracağını çalışır.

## İçinde ne var

12 dosyada 486 kaynaklı kart (anlar, sahne ve temas, karşı mahalle, dil, yanıtlar, kriz, dijital varlık, hatalar ve eleştiriler, araştırma bulguları, küresel emsaller, hukuk, güncel durum), 18 ilke, düşünme kılavuzu, görüşme soruları ve sınama kayıtları. Veri kesimi 30.12.2026.

## Örnek yanıt

Sınamadaki "pazarda utangaç aday" vakasının ham çıktısı. Parantez içindeki kodlar kilitli depodaki kartlara gider.

> **Hamle [ÇIKARIM]:** Nutuk attırmayın; aday pazarda üç soruyla dinlesin, not aldırsın, döneceği günü söylesin.
>
> **Kanıt:** 14.05.2019'da Şirinevler pazarında bir kadın, seçim iptalinin dayanağına gönderme yaparak şakayla takıldı `[SAHA]`. İmamoğlu savunmaya geçmek yerine kısa bir şakayla karşılık verdi `[KENDİ-BEYAN]` (AN23). Bu tür temasın oya etkisi burada ölçülmedi. Utangaç aday için şaka değil soru öneriyoruz `[ÇIKARIM]` (SH33).
>
> **Adımlar [ÇIKARIM]:**
> 1. Kısa başlasın: tek selam, ad, soru (SH02). `[aday]` `[ÇIKARIM]`: "Merhaba, ben [ad], [ilçe] belediye başkan adayıyım. Sizi dinlemeye geldim. En çok neyle uğraşıyorsunuz?"
> 2. Üç soru hazır olsun, konuşma payı karşıda kalsın (SH33). `[aday]` `[ÇIKARIM]`: "Pazarda işinizi en çok ne zorlaştırıyor?", "Mahallenizde önce ne düzelsin?", "Bunu daha önce kime ilettiniz, ne oldu?"
> 3. Duyduğunu bir cümleyle geri söylesin; sessiz kalırsa ilgisiz sanılabilir (SH33). `[aday]` `[ÇIKARIM]`: "Yani asıl sıkıntı [duyduğu şey], doğru mu anladım?"
> 4. Çok el sıkmaya çalışmasın; beş gerçek konuşma hedeflesin ve beşine de dönsün (SH35, uyarlandı). Müşteri varken tezgâhta beklesin.
> 5. Bilmediğine çözüm sözü vermesin. `[aday]` `[ÇIKARIM]`: "Bunu şimdi bilmiyorum. Öğrenip [gün] yine burada söyleyeceğim."
>
> **Beden ve yer:** `[ÇIKARIM]` Geçişi kapatmadan, tek kişiye dönük ve göz hizasında dursun; yanında yol gösteren ve not alan olsun, izinsiz dokunma ve sipariş jest olmasın.
>
> **Hukuk:** Oy karşılığı kişisel yarar vaadi ya da dağıtımı suçtur `[DIŞ]` (HC33). Tek kişiyi yakından çekecekseniz kayıtlı ya da yazılı açık rıza alın, geri çekme yolunu söyleyin; çocuk yüzü bulanık ya da uzak kalsın `[ÇIKARIM]` (HC35). Hukukçu teyidi gerekir.
>
> **Ölçü:** Kaç konuşmada bir dert not edildi ve söylenen gün geri dönüldü mü.
>
> **Bilinmeyen:** Adayın tarih vererek yapabileceği küçük bir iş var mı (SR04)? `[VARSAYIM: yok; yalnız öğrenip dönme sözü veriyor.]`
>
> **İmamoğlu'ndan ayrıldığım yer:** Pazar şakasını kopyalamıyoruz; aynı yol ağır bir suçlamada küçümseme gibi görünebilir `[ÇIKARIM]` (AN23). İkinci kampanyasında rakibine sıfat yöneltmişti `[KENDİ-BEYAN]` (SH37); bunu da taşımıyoruz.
>
> **Kardeş skill:** yok.
>
> **Not:** Kamuya açık kaynaklardan bağımsız analiz; veri kesimi 30.12.2026.
>
> **Sonraki adım:** Bu akşam adayla selamı ve üç soruyu beş dakika sesli prova edin.

Modelin bilmediğini nasıl söylediğine bir örnek. Slogan ve kampanya kitabı kaç puan kazandırır diye sorulan vakanın yanıtından bir satırın başı:

> **Kaç puan:** Kitaba ya da slogana yazılabilecek bir puan yok; slogan için de oy etkisini ölçen veri yok `[SAHA]` (KN33).

## Sınama durumu

11 kurgusal vaka, 7 tur. Yanıtı temiz bağlamlı bir ajan üretti, ayrı bir ajan puanladı. **11 vakanın 9'u son sınamasında geçti.**

- Kalan iki vaka: dava sorusu (T5) ve kriz anı (T7). Yanıt, dayandığı karttaki bir etiketi ya da koşulu düşürdü. Hukuk satırlarında kartın kendisi okunmalıdır.
- Her turda bütün vakalar çalıştırılmadı. Son kılavuz düzeltmesi sınanmadı; geçen vakalar da sonraki küçük değişikliklerle yeniden çalıştırılmadı.
- Ölçütlerin bir kısmı turlar arasında netleştirildi, üç vaka sonradan eklendi. İnsan puanlaması yapılmadı.

## Modelin yapmadıkları

- İmamoğlu'nun ağzından metin, mektup, ses ya da görüntü üretmez. Örnek sözler `[aday]` adınadır.
- Söylemediği sözü ona atfetmez.
- Süren davalar hakkında hüküm ya da yorum kurmaz; yalnız tarihli olguyu ve iddia ayrımını verir. Masumiyet karinesi geçerlidir.
- Oy ya da başarı garantisi vermez.

Kamuya açık kaynaklardan derlenmiş bağımsız bir analizdir. Ekrem İmamoğlu, İBB, CHP ya da herhangi bir kişi ve kurumla bağlantısı yoktur, onayını taşımaz. Hukuk notları hukuki tavsiye değildir.

## Erişim nasıl işler

1. [Erişim isteği](https://github.com/karadenizsefiri/kod-burada/issues/new?template=erisim-istegi.md) açın: rolünüz ve ne için kullanacağınız. Kayıt herkese açıktır; telefon, e-posta ya da parti üyeliği yazmayın.
2. İstek tek tek okunur; her istek kabul edilmeyebilir.
3. Kabul edilirse GitHub hesabınıza davet gelir. Kilitli depo açılış hazırlığındadır; ilk davetler depo açılınca gönderilir.

Bu tanıtım sayfası MIT lisanslıdır. Kilitli depo MIT kapsamında değildir; dosyaları izinsiz paylaşılamaz.
