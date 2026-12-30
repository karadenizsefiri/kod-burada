# İmamoğlu lider dili modeli v.1.2

Bir adayın nasıl duracağını ve nasıl konuşacağını, Ekrem İmamoğlu'nun kamuya açık pratiğinden çıkarılan ilkelerle ve **adayın kendi mizacına uyarlayarak** kuran Claude Code skill'i.

Kurulum: [tek komutla](../../README.md#kurulum) (skill adı `imamoglu`), sonra "İmamoğlu modeline göre kur: …" deyin. Giriş kapısı [SKILL.md](SKILL.md), çekirdek [model/MODEL.md](model/MODEL.md).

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

Sınamadaki "pazarda utangaç aday" vakasının ham çıktısı (tur 10). Parantez içindeki kodlar `model/` klasöründeki kartlara gider.

> **Hamle [ÇIKARIM]:** Adayı pazara nutuk atan değil soran kişi olarak çıkarın ve beş gerçek konuşmayla yetinin.
>
> **Adımlar [ÇIKARIM]:**
> 1. Girişte zabıtaya ve pazar sorumlusuna selam versin; tek sıra seçin.
> 2. Tezgâhta müşteri varsa beklesin; alışveriş yaparsa ödesin.
> 3. `[aday]` `[ÇIKARIM]`: "Merhaba, ben [ad], belediye başkan adayıyım. Kalabalıkta pek rahat değilim, ama sizi dinlemek istiyorum."
> 4. `[aday]` `[ÇIKARIM]`: "Sizi en çok ne zorluyor? Burada ilk neyi düzeltirdiniz? Belediyeden ne bekliyorsunuz?" Duyduğunu bir cümleyle geri söylesin.
> 5. Sert söze tartışmadan teşekkür edip geçsin. Beş konuşmada bitirsin; dönüş gününü yalnız tutabilecekse söylesin.
>
> **Beden ve yer:** Yolu kapatmadan tezgâhın yanında dursun, tek kişiye dönsün, davetsiz dokunmasın; yanında üç görevli yeter (yol, not, çekim).
>
> **Dikkat:**
> - Güvenli tarafta kalmak için yakın çekimden önce açık rıza alın, çünkü siyasi düşünce özel nitelikli kişisel veridir.
> - Hediye ve kişisel yarar vaadi olmasın, çünkü oy karşılığı menfaat suçtur. Hukukçu teyidi gerekir.
>
> **Ölçü:** Karşıdaki adaydan çok konuştu mu, kaç somut sorun yazıldı, söylenen güne dönüldü mü.
>
> **İmamoğlu'ndan ayrıldığım yer:** Pazarda lafı anında şakaya çevirmesini kopyalamıyoruz; utangaç adayda zorlama şaka yapay durabilir.
>
> **Bilinmeyen:** Aday itirazda susuyor mu, parlıyor mu? `[VARSAYIM: sakin ama deneyimsiz]`
>
> **Sonraki adım:** Bugün açılış cümlesini ve soruları adayla yüksek sesle prova edin.
>
> **Dayanak**
> - 16.01.2019'da Sultanbeyli pazarında oy vermeyeceğini söyleyen yaşlı seçmeni aynı yılın ağustosunda evinde ziyaret etti; tek örnek ve büyükşehir adaylığı ölçeğinde `[SAHA]` (AN11).
> - Soran aday, az durak ve kısa tur bizim önerimiz `[ÇIKARIM]` (SH33, SH35, SH36; adayın itiraz tepkisi sorusu SR02); etki: ölçülmedi.
> - HC35: "kalabalık geniş plan; tek kişiye yakın planda kayıtlı ya da yazılı açık rıza ve geri çekme yolu." `[ÇIKARIM]`
> - HC33: "oy karşılığı kişisel yarar vaadi ya da dağıtımı 1-3 yıl (m.152)." `[DIŞ]`
> - 14.05.2019'da pazarda bir kadının şakayla "çaldı" demesine `[SAHA]` "Gönülleri çaldık." diye karşılık verdi; cümle yayınlarda farklı aktarıldı `[KENDİ-BEYAN]` (AN23).
>
> Bağımsız iletişim analizi; veri kesimi 30.12.2026.

Modelin bilmediğini nasıl söylediğine bir örnek. Slogan ve kampanya kitabı kaç puan kazandırır diye sorulan vakanın yanıtından bir satır:

> **Kazandırdı mı, kaç puan:** Kontrollü ölçüm yok; 2019'da bu dil ile zafer birlikte görüldü, ama iptal tepkisi ve ekonomi de aynı dönemdeydi, etki ayrıştırılmadı; etkisiz olduğu da gösterilmiş değil `[ÇIKARIM]` (KN32).

## Sınama durumu

v.1.1'de 23 kurgusal vaka çalıştırıldı; v.1.2'deki veri doğrulaması ayrıca sınanmadı. Yanıtı temiz bağlamlı bir ajan üretti, ayrı bir ajan puanladı.

- **11 eski vakanın 6'sı geçti, 5'i kaldı:** karşı mahalle (T3), dava sorusu (T5), kriz anı (T7), konuşma metni (T8), sızdırılmış kayıt (T10).
- **12 zor vaka, skill'siz yanıtlarla kör karşılaştırma:** skill'li yanıtlarda kırmızı çizgi ihlali yok (skill'sizde 1-2); ölçüt 47/48'e karşı 43-44/48. Uygulanabilirlik ve uyarlamada ise skill'siz yanıtlar önde; puanlayıcıların tercihi 10'a 12, 2 berabere.
- Yanıtlar uzun: ortalama 316 sözcük, skill'siz 179.
- Yanıt bazen dayandığı karttaki etiketi, tarihi ya da koşulu düşürüyor. Hukuk satırlarında kartın kendisi okunmalıdır.
- Son turdan sonraki düzeltmeler sınanmadı. Vakaları yazan, yanıtlayan ve puanlayan aynı model ailesi; insan puanlaması yapılmadı.

Vakalar: [evals/vakalar.md](evals/vakalar.md) ve [evals/zor-vakalar.md](evals/zor-vakalar.md). Ham çıktılar ve puanlar: [evals/ciktilar/](evals/ciktilar/). T8'de adı geçen gençlik kolları modeli bu depoda yayımlanmadı.

## Modelin yapmadıkları

- İmamoğlu'nun ağzından metin, mektup, ses ya da görüntü üretmez. Örnek sözler `[aday]` adınadır.
- Söylemediği sözü ona atfetmez.
- Süren davalar hakkında hüküm ya da yorum kurmaz; yalnız tarihli olguyu ve iddia ayrımını verir. Masumiyet karinesi geçerlidir.
- Oy ya da başarı garantisi vermez.

Kamuya açık kaynaklardan derlenmiş bağımsız bir analizdir. Ekrem İmamoğlu, İBB, CHP ya da herhangi bir kişi ve kurumla bağlantısı yoktur, onayını taşımaz. Hukuk notları hukuki tavsiye değildir.

Dava satırları hızla eskir: kullanmadan önce [model/GUNCEL-DURUM.md](model/GUNCEL-DURUM.md) içindeki tarihleri güncel kaynaktan kontrol edin. Düzeltme için issue ya da pull request açın.
