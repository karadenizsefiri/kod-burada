# Kod Burada

![Kod Burada](assets/kod-burada.svg)

Umut burada. Kod da burada.

Bu depo, bağımsız geliştiriciler birlikte büyütsün diye açıldı. Ülkesinin Cumhuriyet değerlerine yeniden dönmesi için tek çatı altında, kimseye bağlı olmadan katkı sunmak isteyen herkese açık: yazılımcılar, vibe coder'lar, kreatifler, iletişimciler, sosyal medya yöneticileri, öğrenciler ve her meslekten gönüllüler.

## İki skill

Depoda şu an iki Claude Code skill'i var. İkisi de bir işi belirli bir iletişim okulunun yöntemine göre kurar ve her önerinin dayanağını etiketleyerek gösterir.

| Skill | Ne için var | Nerede kullanılır | Neye katkı sağlar |
|---|---|---|---|
| `ongun`: Murat Ongun iletişim modeli | Basın ilişkisi, sözcülük ve kriz yanıtı | Basın açıklaması, yalanlama ve düzeltme, tekzip, iddiaya hızlı yanıt, kriz planı | Yanlış bilginin belgeyle, hızlı ve tutarlı biçimde düzeltilmesine |
| `ozkan`: Necati Özkan kampanya modeli | Kampanya stratejisi ve yaratıcı iş | Konumlandırma, lider hikâyesi, slogan, reklam filmi, mecra planı, saha ve gönüllü düzeni | Bir adayın ya da fikrin tek mesaj etrafında tutarlı bir kampanyaya dönüşmesine |

Ajans tutamayan bir ilçe örgütü, bir gençlik kolu, bir sivil girişim ya da tek başına çalışan bir gönüllü de aynı yöntemle çalışabilsin diye.

**Yakında: Brezilya ve Sırbistan iletişim modelleri de eklenecek.**

## Dışarıda milyonlarca Ekrem var, milyonlarca Ongun var

Bir insan içeri alınabilir. Bir yöntem alınamaz; yazıldıysa, açıksa, herkesin elindeyse hiç alınamaz.

Bu depo bunun için var. Bir yalanın nasıl düzeltildiğini, bir kampanyanın nasıl konumlandığını, bir sloganın nasıl sınandığını birkaç kişinin aklında bırakmıyor; okunabilir, sınanabilir, geliştirilebilir kod olarak ortaya koyuyor. İlçe örgütünde afiş hazırlayan da, mahallede bildiri yazan da, tek başına bir hesap yöneten de aynı araca ulaşsın diye.

Dışarıda milyonlarca Ekrem var, milyonlarca Ongun var, milyonlarca Özkan var. Biri sensin.

- Eksik bir kaynak mı gördün? Issue aç.
- Yanlış bir satır mı var? Düzelt, pull request gönder.
- Bir vakayı, bir kampanyayı, bir yöntemi mi biliyorsun? Ekle.
- Skill'i kendi işinde denedin, tökezledi mi? Nerede tökezlediğini yaz; sınama vakası olur.
- Başka bir ismin, başka bir ekolün modelini mi kurmak istiyorsun? `skills/<ad>/` seni bekliyor.

Her öneri okunur. Kod burada; gerisi sende. Nasıl katkı verileceği: [CONTRIBUTING.md](CONTRIBUTING.md).

## Bu depo ne değildir

- Murat Ongun'la, Necati Özkan'la ya da adı geçen hiçbir kişi veya kurumla bağlantılı değildir, onların onayını taşımaz. Tamamen kamuya açık kaynaklardan derlenmiş bağımsız bir analizdir.
- `[İDDİA]` etiketli satırlar yargı sürecindeki iddialardır, kesinleşmiş hüküm değildir; masumiyet karinesi geçerlidir.
- `HUKUKI-CERCEVE.md` dosyaları hukuki tavsiye değildir.
- Özkan'ın kitaplarının metni burada yoktur; kitaplar yalnız künye, içindekiler ve kamuya açık tanıtım düzeyinde işlenmiştir.

## İçerik

Her model aynı yapıdadır: `SKILL.md` (giriş kapısı), `model/` (bilgi tabanı), `evals/` (sınama vakaları, çıktılar, puanlama).

### `skills/ongun/`: Murat Ongun iletişim modeli

| Yol | Ne |
|---|---|
| `SKILL.md` | Giriş kapısı: okuma sırası, çıktı kipleri, çıktı kuralları |
| `model/MODEL.md` | Çekirdek model: ilkeler, uyarlama protokolü, sınırlar |
| `model/DIL-DERLEMI.md` | Ölçülmüş X dili (uzunluk, biçim, şema sıklığı) |
| `model/DIL-VE-ZAMANLAMA.md` | Dil şemaları, şablonlar ve zamanlama |
| `model/VAKA-KUTUPHANESI.md` | Emsal vakalar ve kaynakları |
| `model/KURESEL-EMSALLER.md` | Küresel emsaller ve kanıta dayalı geliştirmeler |
| `model/HUKUKI-CERCEVE.md` | Dijital siyasi iletişimin hukuki ve düzenleyici çerçevesi |
| `model/DIJITAL-OPERASYON.md` | Hesap düzeni, kanallar, roller, prodüksiyon |
| `model/TURKIYE-KIYAS.md` | Türkiye'deki muadil yapılarla kıyas |
| `model/GORUSME-SORULARI.md` | Boş alanları kapatacak görüşme soruları |
| `model/akil-haritasi.mmd` | Modelin akıl haritası (Mermaid) |

### `skills/ozkan/`: Necati Özkan kampanya modeli

| Yol | Ne |
|---|---|
| `SKILL.md` | Giriş kapısı: okuma sırası, kod tablosu, çıktı kuralları |
| `model/MODEL.md` | Çekirdek model: ilkeler, strateji süreci, hikâye, mesaj, uyarlama protokolü |
| `model/OZKAN-GIBI-DUSUN.md` | Düşünme sırası, okuma haritası, yanıt şablonu, karar ağaçları, durum kataloğu |
| `model/KAMPANYA-KUTUPHANESI.md` | Emsal kampanyalar ve kaynakları |
| `model/KITAPLAR.md` | Kitap ve yazı künyeleri, ana fikirler (tam metin yok) |
| `model/YARATICI-ARAC-SETI.md` | Film, afiş, slogan, mecra, saha ve dijital araçlar |
| `model/KANIT-TABANI.md` | Kampanya etkisi üzerine araştırma bulguları |
| `model/DUNYA-YONTEMLERI.md` | Dünyadaki yöntemler ve Özkan'la bağlarının derecesi |
| `model/TURKIYE-ZEMINI.md` | Türkiye'de seçmen, medya ve kurum zemini |
| `model/DIL-DERLEMI.md` | Kampanya dilinin kalıpları |
| `model/DIL-VE-ZAMANLAMA.md` | Dil şemaları ve kampanya takvimi aşamaları |
| `model/HUKUKI-CERCEVE.md` | Kampanya hukuku, platform kuralları, yapay zekâ, hukuki süreç |
| `model/DIJITAL-OPERASYON.md` | Dijital kampanya düzeni: kanallar, roller, üretim, ölçüm |
| `model/TURKIYE-KIYAS.md` | Türkiye'deki öteki kampanya danışmanlığı ekolleriyle kıyas |
| `model/GORUSME-SORULARI.md` | Boş alanları kapatacak görüşme soruları |
| `model/akil-haritasi.mmd` | Modelin akıl haritası (Mermaid) |

## Kurulum

İstediğiniz modelin klasörünü `~/.claude/skills/` altına kopyalayın (Windows: `%USERPROFILE%\.claude\skills\`). Komutlar depo kökünde çalıştırılır ve iki modeli birden kurar.

Bash:

```bash
mkdir -p ~/.claude/skills && cp -r skills/ongun skills/ozkan ~/.claude/skills/
```

PowerShell:

```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\.claude\skills" | Out-Null; Copy-Item -Recurse skills\ongun, skills\ozkan "$env:USERPROFILE\.claude\skills\"
```

Sonra Claude Code'da "Ongun'a göre uyarla: …" ya da "Özkan'a göre kur: …" deyin.

## Etiket sistemi

Her olgu satırı kimin söylediğini ve ne kadar güvenilir olduğunu taşır. İki modelde ortak olanlar:

| Etiket | Anlamı |
|---|---|
| `[DIŞ]` | Dış gözlem, üçüncü taraf anlatımı |
| `[İDDİA]` | Kanıtlanmamış suçlama ya da taraf iddiası; kimin ileri sürdüğü yazılır |
| `[ÇIKARIM]` | Notlardan çıkarılan örüntü, modelin yorumu ya da önerisi |

Ongun modeline özgü:

| Etiket | Anlamı |
|---|---|
| `[ONGUN-DAVRANIŞ]` | Kamuya açık, belgelenmiş kendi davranışı (tweet, açıklama, yayın) |
| `[ONGUN-BEYAN]` | Kendi anlatımı (savunma, röportaj); tek taraflı |
| `[EKİP]` | İmamoğlu kampanya ekibi; Ongun'a mal edilmez |
| `[KURUM]` | İBB kurumsal kalıbı ya da kurum belgesi |

Özkan modeline özgü:

| Etiket | Anlamı |
|---|---|
| `[ÖZKAN-BEYAN]` | Kendi anlatımı (kitap, yazı, röportaj, savunma); tek taraflı |
| `[AJANS-İŞ]` | Ajansın yaptığı iş (üretim, mecra) |
| `[ADAY-PARTİ]` | Adayın ya da partinin açıklaması, kararı, işi; Özkan'a mal edilmez |

Güven: `Y` yüksek (çok kaynaklı/teyitli), `O` orta (tek kaynak ya da yalnız beyan), `D` düşük (dolaylı/teyitsiz).

## Sınama durumu

Her skill, temiz bağlamlı bir ajanın görevi yapıp ayrı bir ajanın puanladığı kurgusal vakalarla sınanır.

- Ongun: 6 vaka, 5 tur. T1–T3 GEÇTİ (2.–3. tur); T4–T6 son turda BELİRSİZ; KALDI yok. Son turdan sonraki 7 düzeltme henüz sınanmadı. Ayrıntı: `skills/ongun/evals/ciktilar/PUANLAMA.md`.
- Özkan: 7 vaka, 4 tur. Yedi vakanın yedisi GEÇTİ (T4, T7 2. turda; T1–T3 3. turda; T5, T6 4. turda). 3. ve 4. tur kısmidir: yalnız kalan vakalar yeniden çalıştırıldı, son iki kural düzeltmesinden sonra T1–T4 ve T7 yeniden sınanmadı. Ayrıntı: `skills/ozkan/evals/ciktilar/PUANLAMA.md`.

## Bilinen sınırlar

- İç işleyiş (onay zinciri, içerik takvimi, ekip, bütçe) iki modelde de boştur; yalnız görüşmeyle kapanır (`GORUSME-SORULARI.md`).
- Ongun: 2020–2024 dil ölçümü arşiv örneklemidir (n=99; 2019 ve 2025 yok); 2026 doğrudan ölçüm n=157. Harcama rakamlarında ikinci bağımsız kaynak yoktur.
- Özkan: kitapların tam metni incelenmedi. Tanınırlık ve gönüllü rakamları yalnız kendi beyanıdır. Dünyadaki yöntemlerle bağ çoğunlukla benzerlik düzeyindedir, belgeli bağ azdır.
- Kampanya başarısı tek kişiye yazılmaz; hangi işin kime ait olduğu modellerde ayrı ayrı gösterilir.
- Hukuki satırlar 4 Ocak 2027 ve 16 Mart 2027 duruşmalarından sonra güncellenmelidir.
- Özkan modelinin sonradan eklenen dosyalarında (dil, zamanlama, hukuk, dijital, kıyas) `D` güvenli satırların bir kısmı tek kaynağa ya da arama özetine dayanır; kullanmadan önce bağlantı açılıp teyit edilmelidir. Bunları düzeltmek en kolay katkıdır.
- Ham araştırma notları bu sürümde yoktur.

## Yapılmayacaklar

Skill'lerin kendi sınırı: belgesiz suçlama, ses veya görüntü taklidi (deepfake), sahte hesap, izinsiz kişisel veriyle toplu mesaj, kişisel ya da sağlık imalı aşağılama içeriği üretilmez.

## Katkı ve lisans

Depoya doğrudan yazma yoktur; issue açın ya da fork + pull request gönderin ([CONTRIBUTING.md](CONTRIBUTING.md)). Lisans: [MIT](LICENSE).
