# Katkı rehberi

Bu depo katkıya açıktır. Uzman olmak gerekmez: eksik bir kaynak, yanlış bir tarih, skill'in tökezlediği bir istek ya da "şu da eklenmeli" diyen tek satırlık bir öneri yeterlidir. Her issue ve PR okunur.

## Nasıl katkı verilir

1. Önce issue açın; değişiklik orada tartışılır.
2. Depoyu fork edin, bir dal açın, pull request (PR) gönderin.
3. `main` korumalıdır; değişiklik yalnız PR'la girer.

## İçerik kuralları

1. Her olgu satırı kaynak bağlantısı, etiket ve güven derecesi taşır.
2. İddia `[İDDİA]` etiketiyle yazılır, hüküm gibi yazılmaz.
3. Özel hayat, aile ve sağlık ayrıntısı girmez.
4. Telifli metinden uzun birebir alıntı yapılmaz; kısa alıntı ve bağlantı verilir.
5. Uydurma atıf ve kaynak yasaktır; bulunamayan şey "bulunamadı" diye yazılır.
6. Belgesiz suçlama, deepfake ve sahte hesap içeriği kabul edilmez.
7. Bir PR tek iş yapar.
8. `SKILL.md` ya da `MODEL.md` değişirse `evals/vakalar.md` vakaları yeniden çalıştırılır ve sonuç PR'a yazılır.

## Yeni model eklemek

Başka bir kişi ya da ekol için `skills/<ad>/` altında aynı yapıyı kurun: `SKILL.md`, `model/`, `evals/`. Önce "Yeni model" şablonuyla issue açın.
