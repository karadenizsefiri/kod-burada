# Dünya yöntemleri katmanı (Necati Özkan modeli)

## Nasıl kullanılır

1. Önce `MODEL.md` (ilke `İ`, araç `A`, kampanya `K` kodları), sonra bu dosya.
2. "Özkan olsa nasıl yapardı": yalnız `[BAĞ: BELGELİ]` ve `[BAĞ: BEYAN]` satırlarını Özkan'a ait say. `BENZERLİK` kendi ekin, `YOK` yeni ektir; öyle sun.
3. Kanıt: `E` kodları `KANIT-TABANI.md`'de. 2024-2026 ve emsal kanıtı kartın içinde. Hukuk ve seçmen verisi `TURKIYE-ZEMINI.md`'de.
4. Tarih: 25 Aralık 2026. Web'de yeniden doğrulanmadan "güncel" sayma.

**Etiket anahtarı**

| Etiket | Anlam |
|---|---|
| `[BAĞ: BELGELİ]` | Bağımsız kaynak Özkan'ın bunu kullandığını ya da ilişkisini gösteriyor |
| `[BAĞ: BEYAN]` | Yalnız Özkan'ın kendi anlatımı ya da yazısı |
| `[BAĞ: BENZERLİK]` | Benziyor; esinlendiğine dair belge yok |
| `[BAĞ: YOK]` | Bağ bulunamadı |
| `[KANIT: G]` | Meta-analiz ya da birden çok rastgele deney |
| `[KANIT: O]` | Tek iyi deney ya da güçlü gözlemsel çalışma |
| `[KANIT: Z]` | Vaka, uygulayıcı anlatısı, meslek bilgisi |
| `[TEYİTSİZ]` | Doğrulanamadı; hiçbir kurala tek dayanak yapma |
| `[İHTİYAT]` | Yalnız arama özeti ya da ön baskı |

## Hızlı bakış

| Kod | Yöntem | Köken | Özkan bağı | Kanıt | Yeni parti için |
|---|---|---|---|---|---|
| `M01` | Konumlandırma | Ries-Trout; Obama 2008 | BEYAN | E15, E18 | Yüksek |
| `M02` | Tek ana mesaj | Clinton 1992 | BEYAN | E03, E27 | Yüksek |
| `M03` | Messina dersi | Obama 2012 | BEYAN | E11, E26 | Yüksek |
| `M04` | Meslek ağı ve ödül ölçütü | IAPC, EAPC, AAPC, Reed | BELGELİ | E28 | Düşük |
| `M05` | Yurt dışı işleri | Özkan | BEYAN | iç kanıt zayıf | Düşük |
| `M06` | Olumlu, umut temelli kampanya | Şili 1988, Obama 2008 | BENZERLİK | E07, E16 | Yüksek |
| `M07` | Gönüllü ağı, dağıtık örgüt | Ganz, Obama 2008 | BENZERLİK | E26, E24 | Yüksek |
| `M08` | Aday hikâyesi, kamusal anlatı | Ganz | BENZERLİK | E13 | Orta |
| `M09` | Dinleme turu, derin görüşme | Deep canvass | BENZERLİK | E14, E17 | Yüksek |
| `M10` | Savaş odası, hızlı yanıt | Clinton 1992, New Labour 1997 | BENZERLİK | E09 | Orta |
| `M11` | Aşılama | McGuire | YOK | E08 | Yüksek |
| `M12` | Mesaj kutusu ve test | Tully; deney | BENZERLİK | E03, E15 | Yüksek |
| `M13` | GOTV ve ilişkisel seferberlik | Gerber-Green | BENZERLİK | E19-E24 | Yüksek |
| `M14` | Sandık güvenliği, paralel sayım | Şili, Gana, İstanbul | BENZERLİK | E25 | Yüksek |
| `M15` | Veri ve hedefleme | NGP VAN, Obama | BENZERLİK | E11 | Orta |
| `M16` | Marka bilimi | Ehrenberg-Bass, Binet-Field | YOK | E29, E27 | Orta |
| `M17` | Sohbet botuyla ikna | 2025 deneyleri | YOK | iç (O/G) | Orta |
| `M18` | Üretken içerik ve deepfake savunması | 2023-2026 | YOK | iç (O/Z) | Yüksek |
| `M19` | İçerik üreticileri, kısa video | 2024-2026 | YOK | iç (zayıf) | Orta |
| `M20` | Sentetik seçmen araştırması | 2025-2026 | YOK | iç (O) | Düşük |
| `M21` | Yedek kanal, erişim engeli | Türkiye 2025-2026 | YOK | iç (Z) | Yüksek |
| `M22` | Platform kuralları, düzenleme | AB, platformlar, TR | YOK | iç (mevzuat) | Yüksek |

## Bölüm A: Özkan'ın belgeli ya da beyan edilen yabancı kaynakları

### `M01` Konumlandırma

- **Köken:** Ries ve Trout'un konumlandırma kavramı (MediaCat Türkçe baskısı; Özkan'ın bu baskıda rolü yok). Özkan 14 Kasım 2013 Siyasi İletişim Zirvesi'nde "konumlandırma" anlattı; örnek: Obama'nın McCain karşısında "değişim" konumu.
- **Nasıl çalışır:**
  1. Seçmenin zihninde rakibin tuttuğu yeri yaz.
  2. Boş ya da zayıf yeri seç.
  3. Tek, anlaşılır kavrama indir.
  4. Rakibin kavramıyla yan yana sına.
  5. Boş yer yoksa rakibi yeniden konumlandır (Trout 2008; siyasete kanıtlı aktarım yok, `[KANIT: Z]`).
- **Özkan bağı:** `[BAĞ: BEYAN]` 2013'te konumlandırma ve tek anlaşılır mesaj anlattı; Ries-Trout'a atfı bulunamadı, o bağ yalnız benzerlik. https://mediacat.com/siyasi-iletisim-zirvesi-basladi/ | Karşılık: `İ2`, `A3`, `K01`.
- **Kanıt:** `E15`, `E18`. Kitap künyesi: https://www.kitapsec.com/Products/Konumlandirma-Positioning-MediaCat-Kitaplari-86929.html ; yeniden konumlandırma: https://brandingstrategyinsider.com/2008/05/competitor-repo/
- **Türkiye'ye aktarım ve sınır:** Kimlik kutuplaşmasında boş yer dar; hukuk sınırı: bkz. `TURKIYE-ZEMINI.md`. Karşılaştırma belgeli olsun.
- **Yeni kurulan parti için kullanım:**
  1. Rakiplerin (eski ana parti dahil) kavramlarını tek tabloda yaz.
  2. Partinin kavramını bir cümleye indir.
  3. Dinleme görüşmelerinde seçmene kendi sözleriyle tekrar ettir.
- **Risk ve geri tepme:** Yalnız rakibe göre tanımlanan konum, rakip değişince boşalır.

### `M02` Tek ana mesaj disiplini

- **Köken:** Clinton 1992 karargâh tabelası (Carville): "It's the economy, stupid". Özkan 17 Mayıs 2019 yazısında bunu kullandı.
- **Nasıl çalışır:**
  1. Seçmenin gerçek derdini araştırmayla bul.
  2. Ana cümleyi yaz; yanında en çok iki destek konusu.
  3. İçeride görünür tut.
  4. Her çıktı ve her sözcü oraya bağlasın.
  5. Sıkıntı döneminde ekonomiyi günlük geçime indir.
- **Özkan bağı:** `[BAĞ: BEYAN]` Kendi yazısında Carville sözüne atıf yaptı. https://www.sosyaldemokratdergi.org/necati-ozkan-yildirim-kaybetmedi-imamoglu-kazandi/ (aynı metin blogunda da var: http://necatiozkan.blogspot.com/ ; iki ayrı kaynak sayma) | Karşılık: `İ2`, `İ4`, `İ8`, `K02`, `K03`.
- **Kanıt:** `E03`, `E27`. Tabela: https://en.wikipedia.org/wiki/It%27s_the_economy,_stupid ; nedensel etki ölçülmedi.
- **Türkiye'ye aktarım ve sınır:** Kimlik kutuplaşması ekonomi mesajını keser. İktidar yanlısı medyada tekrar saha ve dijitalle kurulur `[ÇIKARIM]`.
- **Yeni kurulan parti için kullanım:**
  1. Geçim üzerinden tek cümle adayı 2-3 tane yaz.
  2. `M12` ile sına.
  3. Kazananı seçime kadar değiştirme; kanıt değişirse değiştir (`İ7`).
- **Risk ve geri tepme:** Ekonomi ana konu değilse (yolsuzluk, hukuk) yanlış cümle kilitlenir; bkz. `V01`.

### `M03` Messina dersi: erken başla, veriyle yönet, araç ekle

- **Köken:** Obama 2012 kampanya müdürü Jim Messina. Özkan 4 Temmuz 2011'de stratejiyi yazdı. EAPC 2015 İstanbul konferansında Messina video açılış konuşması yaptı (Özkan'ın bu etkinlikteki rolü doğrulanmadı).
- **Nasıl çalışır:**
  1. Erken başla.
  2. Önceki kampanyanın araç setini koru, yenisini ekle.
  3. Rakibe değil seçmene bak.
  4. Taban örgütü kur.
  5. Veriyle yönet (ABD ölçeği Türkiye'de yok).
- **Özkan bağı:** `[BAĞ: BEYAN]` Kendi blogunda bu dersleri aktardı. https://necatiozkan.com.tr/obamanin-2012-kampanya-stratejisi/ | Karşılık: `İ9`, `İ11`, `A10`, `A11`, `A14`.
- **Kanıt:** `E11`, `E26`. Konferans: https://en.wikipedia.org/wiki/European_Association_of_Political_Consultants . Aynı bloğun bütçe rakamları doğrulanmadı `[TEYİTSİZ]`, kullanma: https://necatiozkan.com.tr/3-2-milyar-dolarlik-kampanya/
- **Türkiye'ye aktarım ve sınır:** Küçük bağış yasayla sınırlı; siyasi görüş KVKK özel nitelikli veri; hukuk sınırı: bkz. `TURKIYE-ZEMINI.md`.
- **Yeni kurulan parti için kullanım:**
  1. Seçim tarihinden geriye takvim yap.
  2. Gönüllü kayıt ve görev sistemini erken kur.
  3. Her dönemde bir yeni araç dene, eskisini bırakma.
- **Risk ve geri tepme:** Veri altyapısına yatırım mesajdan önce gelirse boşa gider.

### `M04` Uluslararası meslek ağı ve ödül ölçütü

- **Köken:** IAPC (üye; 2020-2024 başkan yardımcısı, yıllar kaynaklarda tutarsız), EAPC (başkan 2014-2016), Dialogue International (dünya başkanı 2012-2015), Reed ve AAPC Pollie ödülleri.
- **Nasıl çalışır (ne kanıtlar, ne kanıtlamaz):**
  1. Üyelik ve başkanlık: meslek çevresine erişimi gösterir.
  2. Ödül: yaratıcı işin jüri beğenisini gösterir.
  3. Seçmen etkisini göstermez.
  4. Belirli bir yöntemin ithal edildiğini göstermez.
- **Özkan bağı:** `[BAĞ: BELGELİ]` IAPC profili üyeliği ve eski EAPC başkanlığını kaydediyor. https://www.iapc.org/necati ; https://www.eapc.eu/become-a-member/current-members/turkey/necati-ozkan/ | Karşılık: `K09`, `İ13`.
- **Kanıt:** `E28`. IAPC 2025 ve 2026'da tutukluluğu kınadı: https://www.iapc.org/news ; https://campaignsandelections.com/industry-news/one-year-after-arrest-turkish-political-consultant-remains-jaile/ . Ödül sayıları (Reed 2016: 3, 2020: 5, 2025: 4; Pollie 2025: 12) kısmen beyan.
- **Türkiye'ye aktarım ve sınır:** Ödül, seçmen hedefinin yerine geçmez. Süren yargı süreci iddia diliyle anılır; kesinleşmiş hüküm yok.
- **Yeni kurulan parti için kullanım:**
  1. Ajans seçerken ödülü değil seçim sonucuna bağlanabilen işi ve test alışkanlığını sor.
  2. Meslek kuralı olarak AAPC etik kurallarını iç ölçüt yap: https://theaapc.org/code-of-ethics
- **Risk ve geri tepme:** "Ödüllü" söylemi parti iletişiminde kibir okunabilir `[ÇIKARIM]`.

### `M05` Özkan'ın yurt dışı işleri

- **Köken:** Özkan savunma metninde 7 ülke beyan ediyor, adlar listelenmiyor. Vikipedi: KKTC, Kırgızistan, Gürcistan, Macaristan'da danışmanlık; Kazakistan, Gürcistan, Kırgızistan'da parti eğitimi (yıl ve aday yok; liste doğrulanmadı).
- **Nasıl çalışır:** Notlarda yöntem ayrıntısı yok. Aday, parti, yıl, sonuç bulunamadı.
- **Özkan bağı:** `[BAĞ: BEYAN]` Ülke sayısı kendi beyanı. https://necatiozkan.com.tr/necati-ozkan-savunma-metni/ ; https://en.wikipedia.org/wiki/Necati_%C3%96zkan | Karşılık: `K08`, `K09`.
- **Kanıt:** İç kanıt zayıf `[TEYİTSİZ]`. Reed 2017'de "The Importance of Democracy" iki kategoride ödül listesinde: https://www.campaignsandelections.com/campaign-insider/2017-reed-award-winners . Biyografide 2010 "World Dream Team" ve Aristotle büyük ödülü beyanı: https://brandweekistanbul.com/en/kisi/necati-ozkan?speakers_id=2827&archive=2020
- **Türkiye'ye aktarım ve sınır:** Aktarılacak belgeli ders yok.
- **Yeni kurulan parti için kullanım:** Kullanma. "Yurt dışında şöyle yapmıştı" deme.
- **Risk ve geri tepme:** Ülke listesini olgu gibi sunmak uydurma olur. Notlarda kanıt zayıf.

## Bölüm B: Dünyada yerleşik yöntemler

Bu bölümde Özkan'la bağ çoğunlukla benzerliktir.

### `M06` Olumlu, umut temelli kampanya

- **Köken:** Şili 1988 "Hayır" kampanyası ("Sevinç geliyor"), Obama 2008; İstanbul 2019 "radikal sevgi" (bu adı Özkan'a atfeden kaynak yok).
- **Nasıl çalışır:**
  1. Geleceğe dönük tek vaat yaz.
  2. Rakibin gündemine girme, adını az an.
  3. Rakibin seçmenini küçümseme.
  4. Umudu somut adıma bağla.
  5. Rakibin sicil eleştirisini belgeyle sürdür.
- **Özkan bağı:** `[BAĞ: BENZERLİK]` "Gerçek kişi, doğru bilgi, umut" dedi; yabancı kaynak göstermedi. https://sozcu.com.tr/2019/gundem/biz-stratejimizi-sadece-gercekler-uzerine-kurduk-5196198 | Karşılık: `İ2`, `İ5`, `A5`, `K03`.
- **Kanıt:** `E07`, `E16`. Şili: https://www.cambridge.org/core/journals/latin-american-politics-and-society/article/voting-for-democracy-campaign-effects-in-chiles-democratic-transition/D47159F43AC5971394FEFA1A0DB50B22 . Umut tek başına kanıtlı değil; 2023'te umut yükselişi zafer getirmedi (Twitter analizi, temsili değil).
- **Türkiye'ye aktarım ve sınır:** Baskın duygu öfke olabilir; umut derdi inkâr ederse boş kalır. Hukuk sınırı: bkz. `TURKIYE-ZEMINI.md`.
- **Yeni kurulan parti için kullanım:**
  1. Dil kuralı yaz: seçmen aşağılanmaz.
  2. Her eleştiriye bir öneri bağla.
  3. Tonu `M12` ile sına.
- **Risk ve geri tepme:** Yanıtsız bırakılan saldırı yerleşir; `M10` eşiği koy.

### `M07` Gönüllü ağı ve dağıtık örgütlenme

- **Köken:** Ganz'ın "kar tanesi" modeli; Obama 2008 (McKenna ve Han, "Groundbreakers").
- **Nasıl çalışır:**
  1. Çekirdek ekip kur, her üyeye ayrı sorumluluk ver.
  2. Her halka yeni lider yetiştirsin.
  3. Yeni geleni 48 saatte karşıla.
  4. Küçük görevden büyüğe taşı.
  5. Yetki sınırını yazılı ver.
  6. Kayıtlı, eğitilmiş, sahaya çıkmış sayılarını ayrı raporla.
- **Özkan bağı:** `[BAĞ: BENZERLİK]` İstanbul 2019'da 27.500 gönüllü belgeli, ama yabancı model adlandırılmadı. https://unbiasthenews.org/democracy-playbook-p/building-from-the-base-how-turkeys-opposition-chp-imamoglu-won-local-elections/ | Karşılık: `İ11`, `A10`, `K03`.
- **Kanıt:** `E26`, `E24`. https://portside.org/node/8377 ; https://macleans.ca/politics/election-2015-the-snowflake-and-how-democracy-works/ ; https://www.cambridge.org/core/journals/american-political-science-review/article/organizational-roots-of-political-activism-field-experiments-on-creating-a-relational-context/46EDE94DFF1B659CA1DB2D29C078B8C3
- **Türkiye'ye aktarım ve sınır:** 2019'da gönüllülerin yalnız %13'ü CHP üyesi ya da destekçisi: ağ partiden geniş kurulmalı. Üye verisi ve rehber yükleme KVKK riski.
- **Yeni kurulan parti için kullanım:**
  1. İlçe başına çekirdek ekip.
  2. Parti üyesi olmayana da görev.
  3. Yayımlanacak sayı yalnız denetlenebilir olan.
- **Risk ve geri tepme:** Görevsiz gönüllü kaybolur; yetkisiz konuşan gönüllü kriz üretir.

### `M08` Aday hikâyesi ve kamusal anlatı

- **Köken:** Marshall Ganz: Ben, Biz, Şimdi. Obama 2008 "Camp Obama".
- **Nasıl çalışır:**
  1. Ben: neden bu işe giriştim (zorluk, tercih, sonuç).
  2. Biz: ortak değer ve deneyim.
  3. Şimdi: acil sorun, başarı görüntüsü, hemen atılacak adım.
  4. 2-3 cümlelik kısa sürüm yaz.
  5. Ezber değil, tekrar ve geri bildirimle öğret.
- **Özkan bağı:** `[BAĞ: BENZERLİK]` "Kahramanın Yolculuğu" kitabı anlatı kullanır; Ganz'a atıf bulunamadı. https://necatiozkan.com.tr/kahramanin-yolculugu-icindekiler/ | Karşılık: `İ3`, `A4`, `A13`, `B1`.
- **Kanıt:** `E13`. Öz bildirim dışında sınama yok: https://ash.harvard.edu/resources/2020-public-narrative-impact-survey-overview-report . Çalışma kâğıdı: https://www.sierraclub.org/field-organizing/worksheet-developing-your-public-narrative ; https://en.wikipedia.org/wiki/Marshall_Ganz
- **Türkiye'ye aktarım ve sınır:** Seçmen kahraman, aday rehber sınaması (StoryBrand) kullanılabilir. Adı geçen gerçek kişi rızalı; teknik iddia rakamlı. Özel hayat zorlanmaz.
- **Yeni kurulan parti için kullanım:**
  1. Kurucu ve adaylar için Ben-Biz-Şimdi taslağı.
  2. Partinin Biz'i: kuruluş nedeni, tek cümle.
  3. Gönüllü eğitiminde kendi gerekçesini anlatma provası.
- **Risk ve geri tepme:** Uydurma ya da abartılı anı doğrulanınca güven çöker.

### `M09` Dinleme turu ve derin görüşme

- **Köken:** ABD "deep canvass" uygulaması; Kalla ve Broockman deneyleri. Yeni partide En Marche'ın 25 bin uzun görüşmesi (`V15`).
- **Nasıl çalışır:**
  1. Önce dinle, yargılama.
  2. Seçmenin kendi değerinden konuş.
  3. Kişisel deneyim paylaş ve iste.
  4. Kaygıyı not et (kişiye bağlamadan).
  5. Bulguyu mesaja ve programa döndür.
- **Özkan bağı:** `[BAĞ: BENZERLİK]` Araştırmanın karar değiştirmesi ilkesiyle örtüşür; derin görüşme kullandığına belge yok. https://en.wikipedia.org/wiki/Deep_canvassing | Karşılık: `İ6`, `İ7`, `İ14`, `A2`.
- **Kanıt:** `E14`, `E17`. https://isps.yale.edu/research/publications/isps20-01 (dışlayıcı tutum en az 4 ay azaldı; oy tercihi ölçümü değil); https://isps.yale.edu/research/publications/isps21-27 . People's Action sonuçları `[TEYİTSİZ]`.
- **Türkiye'ye aktarım ve sınır:** Kapıda siyasi konuşma gerilim üretebilir (bkz. `M13`, İzmir bulgusu). İnanılmayan değeri taklit etme.
- **Yeni kurulan parti için kullanım:**
  1. Programdan önce dinleme kampanyası.
  2. Küçük ölçekte 10-15 görüşme (`MODEL.md` §13), sonra büyüt.
  3. Temsil edilmediğini söyleyen seçmenle başla `[ÇIKARIM]`.
- **Risk ve geri tepme:** Sonuca yansımayan dinleme turu gösteri algılanır.

### `M10` Savaş odası ve hızlı yanıt

- **Köken:** Clinton 1992 (Carville, Stephanopoulos, Begala, Greenberg, Grunwald); New Labour 1997 Millbank ve Excalibur.
- **Nasıl çalışır:**
  1. Tek karar hattı.
  2. Saldırı senaryoları ve belge dosyası önceden (kendi adayın dahil).
  3. İzleme: basın, sosyal medya, rakip.
  4. Karar: yanıtla, geç ya da gündeme çevir.
  5. Çekirdek mesaja köprü kur.
  6. İç yanıt süresi hedefi koy (kanıtlanmış standart yok).
- **Özkan bağı:** `[BAĞ: BENZERLİK]` Rakip SWOT'u sonrası rota koruma beyanı var; savaş odası modeline atıf yok. https://foreignpolicy.com/2024/08/26/bill-clinton-war-room-kamala-harris-democrats-news-media-strategy/ | Karşılık: `İ5`, `İ8`, `A12`, `A14`.
- **Kanıt:** `E09`. New Labour `[İHTİYAT]`: https://qmul.ac.uk/mei/news-and-opinion/archive-2020-2022/items/the-road-to-1997.html . Rakip araştırması ölçütü (doğru, adil, ilgili): http://www.scu.edu/ethics/all-about-ethics/the-ethics-of-opposition-research/
- **Türkiye'ye aktarım ve sınır:** Kendi kanalları ve gönüllü ağı üzerinden yanıt; her iddia belgeli, hukuk süzgecinden. Hukuk sınırı: bkz. `TURKIYE-ZEMINI.md` (TCK 217/A: 1-3 yıl).
- **Yeni kurulan parti için kullanım:**
  1. 2-3 kişilik olay masası.
  2. Yayılım eşiği altındakine yanıt verme.
  3. Bir kez kısa ve belgeli yanıtla, kendi temana dön.
- **Risk ve geri tepme:** Her saldırıya yanıt rakibin gündemini büyütür.

### `M11` Aşılama (önceden uyarma)

- **Köken:** McGuire aşılama kuramı; son dönemde YouTube "prebunking" deneyleri.
- **Nasıl çalışır:**
  1. Beklenen saldırı ya da manipülasyonu yaz.
  2. Seçmeni uyar.
  3. Zayıflatılmış örneği ve karşı kanıtı ver.
  4. Beklenen saldırıdan 1-2 hafta önce yayımla.
  5. Tekrarla, gönüllüyle yay.
- **Özkan bağı:** `[BAĞ: YOK]` Özkan'ın bu yöntemi adlandırdığı ya da uyguladığına dair belge bulunamadı. https://www.frontiersin.org/articles/10.3389/fpsyg.2016.00122/full | Karşılık: `A12`, `A15` (ek).
- **Kanıt:** `E08`. https://doi.org/10.1080/03637751003758193 (etki yaklaşık 2 haftada zayıflıyor); https://scilit.com/publications/9ea05f33b34236d97e81c41e672bb04f ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11897321/ ; https://www.cam.ac.uk/stories/inoculateexperiment
- **Türkiye'ye aktarım ve sınır:** Montajlı video ve sahte hesap beklenir (bkz. `M18`). Uyarı yeni bir iddia üretmemeli.
- **Yeni kurulan parti için kullanım:**
  1. En olası 3 saldırıyı araştırmayla listele.
  2. Her biri için kısa ön uyarı ve belge.
  3. Resmî kanal listesini erken yayımla.
- **Risk ve geri tepme:** Gelmeyecek saldırıyı duyurmak onu tanıtır.

### `M12` Mesaj kutusu ve mesaj testi

- **Köken:** Tully mesaj kutusu (Paul Tully'ye atfedilir); çevrimiçi rastgele deney pratiği.
- **Nasıl çalışır:**
  1. Kutu 1: biz kendimiz için ne diyoruz.
  2. Kutu 2: rakip için ne diyoruz.
  3. Kutu 3 ve 4: rakip bizim ve kendisi için ne diyecek.
  4. En çok 10 sözcüklük karşıtlık teması (yaklaşık 90 dakikalık oturum).
  5. Kontrol grubuyla rastgele anket deneyi: iki küçük dilimde sına, kazananı kalana yay.
- **Özkan bağı:** `[BAĞ: BENZERLİK]` Strateji-araştırma sırası benzer; kutuyu kullandığına belge yok. https://www.thecampaignworkshop.com/using-tully-message-box-your-political-campaign | Karşılık: `İ1`, `İ7`, `A2`, `A3`.
- **Kanıt:** `E03`, `E15`. Kutunun kendisinde etkililik kanıtı yok `[KANIT: Z]`. İyi mesaj ölçütü: https://politic-partner.github.io/election-campaign/reference/political-campaign-planning-manual-en/step-4-developing-the-campaign-message.html . Leesburg 2x2 eleştirisi (köken teyitsiz): https://calebpaxton.substack.com/p/the-leesburg-grid-is-making-you-and
- **Türkiye'ye aktarım ve sınır:** Anket yayım yasağı son 10 gün; iç test ayrı tutulur. Hukuk sınırı: bkz. `TURKIYE-ZEMINI.md`.
- **Yeni kurulan parti için kullanım:**
  1. Bir oturumda kutu.
  2. 3 tema adayı.
  3. Küçük deney ya da odak grup, sonra karar.
- **Risk ve geri tepme:** Kutu doğru olmayan saldırı üretmeye itebilir; belge süzgeci koy.

### `M13` GOTV ve ilişkisel seferberlik

- **Köken:** Gerber ve Green 2000 saha deneyleri; ilişkisel örgütlenme (tanıdığa görev).
- **Nasıl çalışır:**
  1. Destekçi ama sandığa gitmesi belirsiz kitleyi bölge düzeyinde bul.
  2. Sıra: tanıdık, gönüllü kapısı, gönüllü telefonu, toplu SMS desteği.
  3. Oy planı sor: saat, yol, kiminle.
  4. Son iki hafta ikna değil seferberlik.
  5. Kişisel oy geçmişini ifşa etme.
- **Özkan bağı:** `[BAĞ: BENZERLİK]` Seçim günü ayrı plan ve gönüllü ağı var; bu protokole atıf yok. https://isps.yale.edu/research/publications/isps00-001 | Karşılık: `İ6`, `İ10`, `A10`, `K03`.
- **Kanıt:** `E19`, `E20`, `E21`, `E22`, `E23`, `E24`. Schein (ilişkisel, ≈8 puan, `[İHTİYAT]`): https://www.impactive.io/blog/largest-ever-study-on-relational-organizing-shows-8-3-percent-increase-in-turnout . İzmir kapı çalışması (Baysan 2022, AER 112(11)): kutuplaşma arttı, ortalama katılım ve oy etkisi sıfır.
- **Türkiye'ye aktarım ve sınır:** Katılım yüksek; kazanç sınırlı olabilir. Üye olmayana toplu mesaj seçim döneminde yasak (298 md.55/B). Hukuk sınırı: bkz. `TURKIYE-ZEMINI.md`.
- **Yeni kurulan parti için kullanım:**
  1. Her gönüllüye adı kendinde kalan kısa tanıdık listesi.
  2. Kapı çalışmasını kararsız hedefte pilotla.
  3. Rehber yükletme yok.
- **Risk ve geri tepme:** Sosyal baskı dili tepki doğurur.

### `M14` Sandık güvenliği ve paralel sayım

- **Köken:** Şili 1988 paralel sayım; Gana gözlemci deneyi; İstanbul 2019; Oy ve Ötesi.
- **Nasıl çalışır:**
  1. Her sandığa görevli (önce tek partinin baskın ve uzak sandıklar).
  2. Eğitim ve yedek liste.
  3. Tutanak fotoğrafı alınacağını önceden duyur.
  4. Çok girişli doğrulama (T3 "Tutanak Gönder": 3 eşleşen giriş).
  5. İkinci sayım ve itiraz hattı.
- **Özkan bağı:** `[BAĞ: BENZERLİK]` 2019'da seçim günü makinesi belgeli; yabancı modele atıf yok. https://artigercek.com/politika/imamoglu-kampanyasini-yuruten-necati-ozkan-anlati-istanbulu-kazandiran-249681h | Karşılık: `İ10`, `A14`, `K03`.
- **Kanıt:** `E25`. https://egap.org/resource/brief-16-spillover-effects-of-observers-in-ghana ; https://bianet.org/haber/voluntary-organization-offers-live-coverage-of-istanbul-election-results-209437 ; 2019'da 31.342 sandık için yaklaşık 200 bin kişi (parti iddiası): https://www.cumhuriyet.com.tr/haber/200-bin-kisiyle-sandik-guvenligi-1447894 ; 2023 Oy ve Ötesi ≈72 bin gönüllü (200 bin başvuru sayısı): https://www.cumhuriyet.com.tr/turkiye/oy-ve-otesi-gonullu-sayisini-acikladi-200-bini-asti-3e-katlandi-2083553
- **Türkiye'ye aktarım ve sınır:** Müşahit hakkı ve görevli kuralı için `TURKIYE-ZEMINI.md`. Gözlemci kaydırma etkisi yaratabilir: kapsama boşluksuz olsun.
- **Yeni kurulan parti için kullanım:**
  1. Kapsanan sandık oranını haftalık ölç.
  2. Örgüt yetmiyorsa bağımsız izleme kuruluşuyla çalış.
  3. Protokol akışını seçimden önce prova et.
- **Risk ve geri tepme:** Doğrulanmamış "hile" ilanı kendi seçmenini sandıktan soğutur `[ÇIKARIM]`.

### `M15` Veri, segmentasyon ve hedefleme

- **Köken:** ABD seçmen dosyası pratiği (NGP VAN, Obama); Hersh 2015; Tappin ve ark. 2023.
- **Nasıl çalışır:**
  1. Kazanma sayısı: beklenen katılım × gereken pay.
  2. Mahalle ve sandık düzeyinde dağıt.
  3. Öncelik: kararsız, düşük katılımlı, ilk kez oy veren.
  4. En çok tek özellikle ayrıştır.
  5. Hedeflemenin ek değerini kontrol grubuyla sına.
- **Özkan bağı:** `[BAĞ: BENZERLİK]` Bir etkinlikte ABD örneğinde büyük veri altyapısını andı; kendi hedefleme sistemine belge yok. https://mediacat.com/secim-kazandiran-stratejiler/ | Karşılık: `İ6`, `İ7`, `A2`, `A11`.
- **Kanıt:** `E11`. https://news.mit.edu/2023/study-microtargeting-politics-tailored-ads-0621 ; https://news.yale.edu/2015/08/13/qa-eitan-hersh-how-campaigns-use-data-target-voters ; https://www.itpro.com/policy-legislation/data-protection/357367/cambridge-analytica-project-was-ineffective-ico-claims ; https://www.ngpvan.com/blog/how-to-determine-vote-goal/ ; anket künyesi: https://aapor.org/standards-and-ethics/disclosure-standards/
- **Türkiye'ye aktarım ve sınır:** Bireysel siyasi profil tutulmaz (KVKK md.6); açık sandık sonucu düzeyi kullanılır. İttifaklı sistemde sayı formülü değişir.
- **Yeni kurulan parti için kullanım:**
  1. İlçe bazında geçmiş sonuç tablosu.
  2. Parti geçmişi olmadığından ilk veri ara seçim ya da dinleme turu.
  3. Liste satın alma yok.
- **Risk ve geri tepme:** Veri sızıntısı ve hukuka aykırı profil partiyi bitirebilir.

### `M16` Marka bilimi: ayırt edici varlıklar, uzun ve kısa vade

- **Köken:** Ehrenberg-Bass (Sharp, Romaniuk; ticari çıkar var), Binet ve Field (IPA).
- **Nasıl çalışır:**
  1. Ayırt edici varlık seç: renk, biçim, ses, söz.
  2. Tutarlı kullan.
  3. Yardımsız tanınırlığı ölç.
  4. Uzun vadeli marka ile kısa vadeli çağrıyı ayır.
  5. Farklılaşma iddiasını tek dayanak yapma.
- **Özkan bağı:** `[BAĞ: YOK]` Özkan marka kökenlidir ama bu okula atıf bulunamadı. https://marketingscience.info/brands-of-distinction | Karşılık: `A8`, `A7`, `K11` (yakınlık).
- **Kanıt:** `E29`, `E27`; siyasette sınanmadı `[KANIT: Z]`. https://econbiz.de/Record/evidence-concerning-the-importance-of-perceived-brand-differentiation-romaniuk-jenni/10003924370 ; https://www.marketingweek.com/jenni-romaniuk-meaning-distinctive-assets/ ; https://ipa.co.uk/media/14463/long_and_short_of_it_presentation_final_030424.pdf ; eleştiriler: https://marketingscience.info/prof-byron-sharp-skewers-binet-tells-marketers-to-sack-agencies-preaching-share-of-voice/ ; https://riespositioning.substack.com/p/positioning-vs-penetration-why-byron
- **Türkiye'ye aktarım ve sınır:** Seçim tarihi sabit, "uzun vade" kısa. Basılı işte bayrak ve dinî sembol yasağı (298 md.58).
- **Yeni kurulan parti için kullanım:**
  1. 2-3 varlık, erken ve değişmeden.
  2. Ayda bir yardımsız tanıma sınaması.
  3. Aday adı ve partiyi birlikte göster.
- **Risk ve geri tepme:** Eski partinin varlıklarına benzerlik karışıklık yaratır `[ÇIKARIM]`.

## Bölüm C: 2024-2026 yenilikleri

Özkan'ın bu yenilikleri kullandığına dair belge bulunamadı. Bu bölümün tamamı yeni ektir.

### `M17` Yapay zekâ sohbet botuyla ikna ve seçmen iletişimi

- **Köken:** 2024-2026 deneyleri (Costello, Salvi, Argyle, Hackenburg, Lin).
- **Nasıl çalışır:**
  1. Yalnız doğrulanmış parti metni üzerinde çalışır.
  2. Makine olduğunu baştan söyler.
  3. Kaynak gösterir.
  4. Bilmediğinde "bilmiyorum" der.
  5. Yanıtlar insan tarafından örneklemle denetlenir.
- **Özkan bağı:** `[BAĞ: YOK]` Belge yok. https://arxiv.org/html/2507.13919v1 | Karşılık: `İ3`, `İ8`, `İ14`, `A11`, `A16`.
- **Kanıt:**
  - Hackenburg, Science, Aralık 2025: 9,4 puan (N=76.977, 19 model, 707 konu); karşı görüştekilerde 15,2; etkinin %36-42'si 1 ay sürdü; kişiselleştirme +0,43 (GA 0,22-0,64) `[KANIT: G]` doğrulandı. https://www.oii.ox.ac.uk/oxford-researchers-reveal-how-conversational-ai-can-change-political-opinions/
  - Bilgi yoğun yönlendirmede doğruluk %78'den %62'ye indi (yalnız o yönlendirmede; düzeltildi).
  - Lin, Nature: ABD'de 100 üzerinden 3,9 (ters yönde 1,51), Kanada ve Polonya'da yaklaşık 10 `[KANIT: O]` doğrulandı. https://news.cornell.edu/stories/2025/12/ai-chatbots-can-effectively-sway-voters-either-direction
  - Chmel: 0,1-0,2 SS, n=4.716, katılıma etki yok `[İHTİYAT]` ön baskı. https://arxiv.org/html/2512.15401v1
  - Salvi (N=900, ikna olasılığı +%81,2) `[KANIT: O]`: https://ideas.repec.org/a/nat/nathum/v9y2025i8d10.1038_s41562-025-02194-6.html ; Argyle (≈2,5-4 puan, kişiselleştirme katkısız): https://www.psypost.org/artificial-intelligence-reveals-flaws-in-major-theories-of-political-persuasion-2026-03-19/ ; Costello (komplo inancında ~%20 düşüş): https://news.cornell.edu/node/329310
- **Türkiye'ye aktarım ve sınır:** Deneyler ABD, Kanada, Polonya; Türkiye testi yok. Gönüllü kullanım koşullarında ikna laboratuvardan düşük olabilir `[ÇIKARIM]`. KVKK md.6: sohbet siyasi görüş verisidir. Hukuk sınırı: bkz. `TURKIYE-ZEMINI.md`.
- **Yeni kurulan parti için kullanım:**
  1. Önce "programa soru sor" botu.
  2. Sohbet kaydını kişiye bağlamadan sakla.
  3. İkna botunu ancak doğruluk denetimiyle dene.
- **Risk ve geri tepme:** Uydurma yanıt partiye mal edilir. İkna gücü artışı doğruluk kaybıyla birlikte gelebilir.

### `M18` Üretken yapay zekâyla içerik ve deepfake savunması

- **Köken:** 2023 Türkiye ve Arjantin; 2024 Hindistan, Endonezya, Güney Kore, Romanya.
- **Nasıl çalışır:**
  1. Yapay zekâ içeriğini etiketle; gerçek kişinin ağzına söz koyma.
  2. Resmî kanal listesini erken yayımla.
  3. Olay masası: kaynak, ilk görülme, Teyit ya da Doğruluk Payı, platform, hukuk.
  4. Aynı kanalda ve gönüllüyle düzelt.
  5. Sahteye sahteyle yanıt verme; gerçek kayda "deepfake" deme.
  6. Sızıntıyı iki kaynaktan doğrula.
- **Özkan bağı:** `[BAĞ: YOK]` Belge yok. https://www.euronews.com/2023/05/12/ai-content-deepfakes-meddling-in-turkey-elections-experts-warn-its-just-the-beginning | Karşılık: `İ3`, `İ5`, `İ10`, `A13`, `A15`.
- **Kanıt:**
  - Türkiye 2023: Teyit 150'den fazla iddia; yayılım asimetrisi tek örnekte 128 bine karşı 9,5 milyon `[KANIT: Z]`. https://yetkinreport.com/2023/05/28/secim-ve-dezenformasyon-montajli-videolar-secmenlerin-fikrini-degistirdi-mi/
  - Yapay zekâ etiketi doğru ya da yanlış fark etmeden algılanan doğruluğu düşürüyor; "yanlış" etiketi yaklaşık 3 kat güçlü `[KANIT: O]`. https://academic.oup.com/pnasnexus/article/3/10/pgae403/7795946
  - "Yalancının payı" (Schiff) `[TEYİTSİZ]`: https://www.cambridge.org/core/journals/american-political-science-review/article/liars-dividend-can-politicians-claim-misinformation-to-evade-accountability/687FEE54DBD7ED0C96D72B26606AA073
  - ABD 2026 yapay zekâ reklam harcaması: kümülatif 80, 137, son 187 milyon dolar (289 reklam, Wesleyan). https://www.poynter.org/fact-checking/2026/ai-generated-political-ads-2026-midterm-elections/
  - Diğer ülke vakaları: https://www.deeplearning.ai/the-batch/ai-generated-imagery-flooded-argentinas-presidential-race ; https://www.schneier.com/essays/archives/2024/06/indian-election-was-awash-in-deepfakes-but-ai-was-a-net-positive-for-democracy.html ; https://www.nbcnews.com/tech/tech-news/generative-ai-may-change-elections-year-indonesia-shows-rcna137867 ; https://www.thestar.com.my/tech/tech-news/2026/05/08/ai-disinfo-tests-south-korean-laws-ahead-of-local-elections ; https://edri.org/our-work/exploring-the-aftermath-of-the-annulment-of-romanian-election-results-social-media-platforms-the-democratic-process-and-the-role-of-the-dsa/
- **Türkiye'ye aktarım ve sınır:** 2024 yerelde de kaygı sürdü: https://www.aljazeera.com/news/2024/3/28/fears-ai-disinformation-cast-shadow-over-turkish-local-elections . Yanlış bilgi yayma suçu iki yönlü risktir. Hukuk sınırı: bkz. `TURKIYE-ZEMINI.md`.
- **Yeni kurulan parti için kullanım:**
  1. Yapay zekâ kullanım kuralı: etiket, rıza, insan onayı.
  2. Seçim öncesi sahte video senaryosu provası.
  3. Kurucuların doğrulanmış ses ve görüntü arşivi.
- **Risk ve geri tepme:** Kendi yapay içeriğin güven kaybettirir; gereksiz yalanlama sahteyi büyütür.

### `M19` İçerik üreticileri ve kısa video ekosistemi

- **Köken:** 2024-2026 kampanyaları; New York 2025 gönüllü anlatısı; Türkiye'de 2025 sokak ve genç içerikleri.
- **Nasıl çalışır:**
  1. Üreticiye metin değil erişim ve bilgi ver.
  2. Kendi sesiyle anlatsın.
  3. İşbirliği ve ödemeyi açıkla.
  4. İzlenmeyi değil tutum değişimini ölç.
  5. Şablon ver, gönüllü yerelleştirsin.
- **Özkan bağı:** `[BAĞ: YOK]` Belge yok. https://www.sozcu.com.tr/imamoglu-yasagina-karsi-chp-li-genclerden-yeni-kampanya-p176938 | Karşılık: `A9`, `A11`, `A10`.
- **Kanıt:** Zayıf. Pew üretici yüzdeleri ve TikTok deneyi `[TEYİTSİZ]`, rakam kullanma. Türkiye 2026: habere güven %28, haberden kaçınma %60 `[KANIT: O]`. https://reutersinstitute.politics.ox.ac.uk/digital-news-report/2026/turkey . Notlarda kanıt zayıf.
- **Türkiye'ye aktarım ve sınır:** Seçim döneminde ücretli siyasi içerik ve platform yasakları (`M22`). Üretici için hukuki risk gerçek. Hukuk sınırı: bkz. `TURKIYE-ZEMINI.md`.
- **Yeni kurulan parti için kullanım:**
  1. Gönüllü üretici havuzu.
  2. Haftalık bilgi paketi.
  3. Haberden kaçınan kitleye geçim odaklı kısa format sına.
- **Risk ve geri tepme:** Üreticinin eski paylaşımı partiye yapışır.

### `M20` Sentetik seçmen araştırması ve sınırları

- **Köken:** 2025-2026 büyük dil modeli örneklemleri (Hewitt; Pew).
- **Nasıl çalışır:**
  1. Modeli yalnız taslak eleme ve soru metni provasında kullan.
  2. Gerçek örneklemle karşılaştır.
  3. Karar için gerçek anket ya da deney.
- **Özkan bağı:** `[BAĞ: YOK]` Belge yok; İ7 "gerçek araştırma" ile gerilimli. https://www.pewresearch.org/data-labs/2026/09/30/how-well-synthetic-samples-replicate-public-opinion.md | Karşılık: `İ7`, `A2`.
- **Kanıt:** Pew: ortalama sapma 12,4 puan (11,2-14,7) `[KANIT: O]` doğrulandı. Hewitt: model sonucu tahmin eder ama etki büyüklüğünü abartır `[KANIT: O]`: https://www.gsb.stanford.edu/faculty-research/publications/large-language-models-can-predict-results-social-science-experiments
- **Türkiye'ye aktarım ve sınır:** Türkçe ve yeni parti için eğitim verisi yok denecek kadar az `[ÇIKARIM]`.
- **Yeni kurulan parti için kullanım:**
  1. Karar aracı değil.
  2. Ucuz ön eleme, sonra `M12`.
- **Risk ve geri tepme:** Sahte kesinlik; yayımlanırsa güven krizi.

### `M21` Yedek kanal ve erişim engeline dayanıklılık

- **Köken:** Türkiye 2025-2026 hesap engelleri ve yasaklar.
- **Nasıl çalışır:**
  1. Yedek hesapları önceden aç ve duyur.
  2. Kendi web sitesi ve üye listesi.
  3. Yüz yüze ağ.
  4. İçeriği platform dışında arşivle.
  5. Mahkeme kararını dolanma.
- **Özkan bağı:** `[BAĞ: YOK]` Bu yönteme atıf yok. https://thenextweb.com/news/x-turkey-court-block-imamoglu-campaign-account | Karşılık: `İ8`, `İ10`, `A9`.
- **Kanıt:** İmamoğlu X hesabı 8 Mayıs 2025'te, YouTube ve Aday Ofisi X 16 Temmuz 2026'da engellendi `[KANIT: Z]`. Kaldırma talebine uyum: TikTok %91,8, X %85,7, Instagram %79,2 (DNR 2026). 2025 afiş yasağına karşı "İmamoğlu Her Yerde" (bkz. `M19` adresi). Brezilya'da WhatsApp kapatma deneyi: https://csmapnyu.org/research/academic-research/misinformation-beyond-traditional-feeds-evidence-from-a-whatsapp-deactivation-experiment-in-brazil (dayanıklılık kanıtı değil).
- **Türkiye'ye aktarım ve sınır:** Seçim döneminde üye olmayana toplu mesaj yasak. Hukuk sınırı: bkz. `TURKIYE-ZEMINI.md`.
- **Yeni kurulan parti için kullanım:**
  1. Kanal yedek planı yazılı.
  2. Üyelerden ayrı açık rızalı iletişim listesi.
  3. İlçe düzeyinde çevrimdışı dağıtım zinciri.
- **Risk ve geri tepme:** Dağınık yedek hesaplar sahte hesap açığı yaratır.

### `M22` Platform kuralları ve düzenleme haritası

- **Köken:** AB TTPA ve AI Act; Google, Meta, TikTok politikaları; Türkiye mevzuatı.
- **Nasıl çalışır:**
  1. Her seçim öncesi kuralları yeniden oku.
  2. Meta yetkilendirmesi ve "ödemeyi yapan" bilgisi.
  3. Sentetik içerik beyanı.
  4. Harcamayı arşivle.
  5. Hukuk onayı olmadan yayın yok.
- **Özkan bağı:** `[BAĞ: YOK]` Belge yok. https://transparency.meta.com/tr-tr/policies/ad-standards/SIEP-advertising/SIEP/ | Karşılık: `A9`, `A15`.
- **Kanıt (mevzuat ve politika):**

| Alan | Kural | Adres |
|---|---|---|
| Google, AB | Siyasi reklam durduruldu (duyuru 14 Kas 2024) | https://blog.google/company-news/inside-google/around-the-globe/google-europe/political-advertising-in-eu/ |
| Meta, AB | Ekim 2025'ten itibaren durdurdu | https://about.fb.com/news/2025/07/ending-political-electoral-and-social-issue-advertising-in-the-eu/ |
| Meta, TR | Yetki, ödeyen bilgisi, yapay zekâ beyanı | (yukarıdaki) |
| Google | Sentetik içerik beyanı | https://support.google.com/adspolicy/answer/6014595?hl=tr |
| TikTok | Ücretli siyasi reklam yasak (başlangıç tarihi teyitsiz) | https://ads.tiktok.com/resources/help/article/tiktok-ads-policy-politics-government-and-elections?lang=en |
| X | Politika sayfası açılamadı `[TEYİTSİZ]` | notlarda adres yok |
| AB AI Act md.50 | 2 Ağu 2026 (işaretleme için başka kaynak 2 Şub 2027 diyor) | https://www.goodwinlaw.com/en/insights/publications/2026/08/alerts-technology-dpc-eu-ai-act-transparency-obligations-now-in-force |
| TR 298 md.55/B | Seçim döneminde üye olmayana SMS, e-posta, ses, video propagandası yasak | https://bianet.org/haber/secim-yasaklari-basladi-168550 |
| TR 6112 md.31 | Parti ve adayın ücretli radyo-TV reklamı yayın yasağı saatine kadar serbest | `TURKIYE-ZEMINI.md` |
| TR KVKK md.6 | Siyasi görüş özel nitelikli veri | https://www.kvkk.gov.tr/Icerik/8862/2024-275 ; https://www.alomaliye.com/2024/01/24/secim-faaliyetlerinde-kisisel-verilerin-korunmasi-rehberi/ |
| TR yapay zekâ | Teklifler var, yasalaşmadı | https://cms.law/en/tur/legal-updates/tuerkiye-proposes-amendment-to-data-protection-law-introducing-platform-liability-for-ai-generated-content |

- **Türkiye'ye aktarım ve sınır:** AB yasakları Türkiye'de geçerli değil. 2024 Meta harcaması: https://daktilo1984.com/yazilar/2024-yerel-secimleri-dijital-reklamlarda-yaris-kizisti (CHP tutarı kaynaklar arasında tutarsız: https://bianet.org/haber/secim-reklamlari-facebook-ve-instagram-da-simdiye-kadar-chp-14-akp-8-milyon-tl-harcadi-293027 ). Hukuk sınırı: bkz. `TURKIYE-ZEMINI.md`.
- **Yeni kurulan parti için kullanım:**
  1. Reklam hesabı yetkilendirmesini aylar önce başlat.
  2. Bağışta yasal üst sınır ve ayrı açık rıza (2026: 634.210,94 TL).
  3. Tek sayfalık "yapılmaz" listesi.
- **Risk ve geri tepme:** Kural ihlali reklam hesabını seçim haftasında kapatır.

## Bölüm D: Emsal kampanyalar

Vaka kanıtı `[KANIT: Z]` sayılır (aksi yazılmadıkça). Sonuç, kampanyanın nedensel etkisi demek değildir.

### `V01` Macaristan 2024-2026: Tisza, Péter Magyar

- **Bağlam:** Patronaj rejimi; rakip Orbán ve Fidesz; muhalefet 2022'de yenik.
- **Hamleler:** uyuyan etiket partisine giriş (Nisan 2024); Haziran 2024 AP sınaması; "adalar" ağı (Ocak 2025: 208 ada, 20 binden fazla üye); "Ulusun Sesi" 13 soru, 1.137.266 yanıt; iki turlu ön seçim (103/106); ittifaksız; göç, cinsiyet, Ukrayna tuzağından kaçınıp yolsuzluk, hizmet, yurtseverlik; "Korkma".
- **Sonuç:** 12 Nisan 2026: %53,18, 141/199, 3.385.890 oy, katılım %78,99. AP 2024: %29,60, 7/21. Devlet fonu yoktu.
- **Ders:** Ara seçimde kanıt, sonra ülke ölçeği; dinleme kampanyası programdan önce.
- **Aktarım:** Etiket parti yolu TR'de 2820 md.36 şartlarına bağlı (illerin yarısında örgüt, seçimden 6 ay önce büyük kongre).
- **Karşı örnek:** `V07`; TR'de seçim sistemi farklı (baraj %7).
- **Kaynak:** https://en.wikipedia.org/wiki/2026_Hungarian_parliamentary_election ; https://dailynewshungary.com/hungary-election-2026-all-votes-counted-tisza/ ; https://en.wikipedia.org/wiki/Tisza_Party ; https://theloop.ecpr.eu/explaining-tiszas-hungarian-breakthrough/ ; https://theloop.ecpr.eu/the-collapse-of-a-patronal-system-hungarys-2026-electoral-breakthrough/ ; https://agerpres.ro/politic-extern/2025/07/14/ungaria-formatiunea-tisza-va-candida-in-mod-independent-la-alegerile-legislative-din-2026--1468219 ; https://results.elections.europa.eu/en/national-results/hungary/2024-2029/

### `V02` Polonya 2023: üç listeli muhalefet

- **Bağlam:** Hükümet PiS.
- **Hamleler:** tek liste yerine üç liste (KO, Üçüncü Yol, Sol); son haftalarda kutuplaşmayı azaltma, tüm muhalefete destek çağrısı; genç katılımı seferberliği.
- **Sonuç:** Muhalefet 248 sandalye; KO %30,7, Üçüncü Yol %14,4, Sol %8,6; katılım %74,4; genç katılımı %46,4'ten %69,9'a.
- **Ders:** Sistem uygunsa uyumlu birkaç liste, yarım ittifaktan iyi olabilir.
- **Aktarım:** %7 barajda ayrı listenin riski yüksek.
- **Karşı örnek:** `V03`.
- **Kaynak:** https://blogs.lse.ac.uk/europpblog/2023/11/02/why-did-the-opposition-win-the-polish-election

### `V03` Polonya 2025 CB seçimi: Trzaskowski kaybı

- **Bağlam:** Hükümet artık 2023'ün muhalefeti; rakip PiS destekli Nawrocki.
- **Hamleler (kaybeden):** sağa kayma; tutulmamış vaatlerin yükü; zayıf sosyal medya; anket rehaveti.
- **Sonuç:** Nawrocki %50,89, Trzaskowski %49,11 (10.606.877 oy Nawrocki); katılım %71,63.
- **Ders:** Seçim hükümet referandumuna döner; rakibi kopyalarsan seçmen aslını seçer.
- **Aktarım:** Yerel yönetim yükü taşıyan muhalefet için uyarı.
- **Karşı örnek:** `V02`.
- **Kaynak:** https://notesfrompoland.com/2025/06/02/right-wing-opposition-candidate-nawrocki-wins-polish-presidential-election/ ; https://theloop.ecpr.eu/presidential-elections-in-poland-has-the-populism-vaccine-failed/ ; https://verfassungsblog.de/poland-presidential-election-2025/ ; https://www.polskieradio.pl/395/7784/Artykul/3532199,poland-sees-record-turnout-in-presidential-runoff-as-nation-splits-east-and-west

### `V04` Zambiya 2021: Hichilema

- **Bağlam:** Baskıcılaşan iktidar; rakip Lungu; aday 5. denemesinde.
- **Hamleler:** tabanı genişletme; ekonomik kötü yönetim vurgusu; sandıkta parti müşahidi; sivil paralel sayım.
- **Sonuç:** İlk turda yaklaşık %59-61; 12.152 sandık merkezi. Her sandıkta parti görevlisi ve 1.600 gözlemci `[TEYİTSİZ]` (AB heyeti: CCMG 330 uzun, 1.500 kısa dönem).
- **Ders:** Uzun süreli örgüt ve sandık kapsaması.
- **Aktarım:** `M14` ile birleşir.
- **Karşı örnek:** Tekrar denemesi tek başına yetmez (`V06`).
- **Kaynak:** https://journalofdemocracy.org/articles/how-zambias-opposition-won ; https://africanarguments.org/?p=37019

### `V05` Senegal 2024: Faye (yasaklı Sonko yerine)

- **Bağlam:** Asıl lider yarış dışı bırakılmış.
- **Hamleler:** o sırada tutuklu olan Faye yedek aday olarak desteklendi; "Diomaye mooy Sonko" (Diomaye Sonko'dur) sloganı.
- **Sonuç:** İlk turda %54,28 `[İHTİYAT]`.
- **Ders:** Yedek aday planı önceden; bağlılık sloganla aktarılabilir.
- **Aktarım:** TR'de aday engeli gündemdeyken yedek plan.
- **Karşı örnek:** Notlarda yok.
- **Kaynak:** https://africacenter.org/spotlight/key-takeaways-from-senegals-presidential-election/ ; https://au-senegal.com/presidentielle-2024-slogans-de-campagne,3354.html

### `V06` Birleşip kaybeden: Türkiye 2023

- **Bağlam:** Rekabetçi otoriter; rakip Erdoğan.
- **Hamleler:** geniş ittifak; 244 sayfalık mutabakat; kutuplaşmayı azaltan dil; mutfak videoları; kolektif liderlik; ortak vekil listesi yok, sol ittifakla koordinasyon yok.
- **Sonuç:** İlk tur %49,5 / %44,9 / %5,2; katılım %88,9. DEVA 14 sandalye (CHP listesinden).
- **Ders:** Birlik gerekli ama yeterli değil; anlaşmazlık yönetimi ve aday seçimi belirleyici.
- **Aktarım:** Yarım ittifaktan kaçın; ya tam ittifak ya net tek alternatif.
- **Karşı örnek:** `V04`, `V02`.
- **Kaynak:** https://journalofdemocracy.org/seven-lessons-from-turkeys-effort-to-beat-a-dictator ; https://journalofdemocracy.org/articles/how-erdogans-populism-won-again ; https://www.ntv.com.tr/2023-secim/millet-ittifaki-secim-analizi-chp-listesinde-6-partiden-39-vekil,vNagwXkvoEW9-wedkTxr4Q

### `V07` Birleşip kaybeden: Macaristan 2022

- **Bağlam:** Aynı rejim; muhalefet tek aday.
- **Hamleler:** 600 binden fazla katılımlı ön seçim; Márki-Zay 57-43; sonra ivme kaybı, iki ayrı ekip, partilerin yavaşlaması, DK ve Jobbik'in eleman göndermemesi.
- **Sonuç:** Ağır yenilgi.
- **Ders:** Ön seçimden sonra tek karar hattı (`İ8`).
- **Aktarım:** İttifakta saha görevlisi yükümlülüğünü yazılı bağla.
- **Karşı örnek:** `V01`.
- **Kaynak:** https://telex.hu/english/2022/05/20/inside-the-oppositions-crushing-defeat-against-viktor-orban

### `V08` Rakibi kopyalayıp kaybeden: İspanya Ciudadanos

- **Bağlam:** Demokrasi; merkez partinin sağa kayışı.
- **Hamleler:** merkezden sağa; sağ rakiplerle aynı söylem.
- **Sonuç:** Sandalye 40 (2015), 57 (Nisan 2019), 10 (Kasım 2019); yaklaşık 2,5 milyon oy kaybı.
- **Ders:** Yeni parti kendi boşluğunu terk ederse erir.
- **Aktarım:** `M01` boş yer disiplini.
- **Karşı örnek:** `V03` aynı desen; `V14` geniş cephe farklı bir yol.
- **Kaynak:** https://www.realinstitutoelcano.org/en/commentaries/the-trials-and-tribulations-of-ciudadanos/

### `V09` Karşılaştırmalı: Carnegie 2024 ve akademik bulgular

- **Bağlam:** 448 seçim, 80 demokratik gerileme vakası.
- **Bulgu:** Ön seçim ittifakı bulguları %50 / %13 / %23 (kategori ayrıntısı kaynakta); ağır gerilemede hiçbir strateji güvenilir değil. `[KANIT: O]` doğrulandı.
- **Ek:** Somer, McCoy, Luke 2021 (muhalefet stratejileri kutuplaşmayı besleyebilir); Svolik 2023 (seçmen parti çıkarını demokrasiye tercih edebilir).
- **Ders:** İttifak araçtır, garanti değil.
- **Aktarım:** Rejim tipini önce teşhis et.
- **Kaynak:** https://carnegieendowment.org/research/2024/03/bet-on-big-tent-opposition-electoral-coalitions-to-defeat-democratic-backsliding ; https://research.hub.ku.edu.tr/entities/publication/48d81402-d470-4a4f-8c33-ada857b2d46b ; https://par.nsf.gov/biblio/10484160

### `V10` İstanbul 2019: akademik açıklama (Özkan'ın kendi vakası)

- **Bağlam:** Belediye seçimi iptal edildi; tekrar 23 Haziran.
- **Hamleler:** "radikal sevgi" dili; Erdoğan'ı konuşmalarda iki kez, Twitter'da hiç anmama; geçim gündemi; rakip seçmene temas; sandık güvenliği.
- **Sonuç:** Mart farkı %0,5'in altında; Haziran'da İmamoğlu %54'ün üstünde, fark ≈800 bin; katılım %83,8'den %84,4'e. AKP'den geçiş 31 Mart'ta %6,25.
- **Akademik açıklamalar:** dil ve kapsayıcılık (Wuthrich-Ingleby); Demiralp-Balta; Esen-Gümüşçü; Svolik (oy kayması ve tepki en büyük etken). Kampanyanın payını ayıran çalışma yok.
- **Ders:** "Özkan yöntemi kazandırdı" deme; iptale tepki güçlü bir etken.
- **Aktarım:** `İ4`, `İ5`, `İ6` için vaka desteği, nedensel kanıt değil.
- **Kaynak:** https://www.journalofdemocracy.org/articles/the-pushback-against-populism-running-on-radical-love-in-turkey/ ; https://eresearch.ozyegin.edu.tr/handle/10679/8090?show=full ; https://econpapers.repec.org/RePEc:taf:fsesxx:v:24:y:2019:i:3:p:317-342 ; https://bianet.org/haber/kuskun-secmen-23-haziran-da-umutla-sandiga-gitti-215417 ; https://vlex.co.uk/vid/partisanship-versus-democracy-voting-931446733 `[İHTİYAT]`

### `V11` Şili 1988: "Hayır"

- **Bağlam:** Askerî rejim plebisiti.
- **Hamleler:** gökkuşağı ve "Sevinç geliyor"; umut ve tanıklık; sosyalizme değil demokrasiye dönüş güvencesi; 15'er dakikalık TV kuşağı; paralel sayım.
- **Sonuç:** Hayır %55,99.
- **Ders:** Korkuyu umut ve güvenlik hissiyle dengele; sayımı kendin de yap.
- **Aktarım:** Ücretsiz TV kuşağı koşulu TR'de aynı değil `[ÇIKARIM]`.
- **Kaynak:** https://en.wikipedia.org/wiki/1988_Chilean_presidential_referendum ; Boas 2015 (`M06` adresi)

### `V12` Sırbistan 2000: DOS ve Otpor

- **Bağlam:** Milošević; otoriter.
- **Hamleler:** muhalefet cephesi (DOS) adayı Koštunica; Otpor; sivil paralel sayım; kitlesel gösteri.
- **Sonuç:** Koštunica %51,71, Milošević %38,24. CeSID izleme ayrıntısı `[TEYİTSİZ]`.
- **Ders:** Gençlik ağı ve sayım koruması.
- **Aktarım:** Dış destek boyutu TR'de hukuki ve siyasi risk `[ÇIKARIM]`.
- **Kaynak:** https://en.wikipedia.org/wiki/2000_Yugoslavian_general_election ; https://www.idea.int/multimedia-report/media?id=10281

### `V13` Orta Avrupa 2019-2023: Čaputová, Karácsony, Pavel

- **Bağlam:** Slovakya CB 2019, Budapeşte 2019, Çekya CB 2023.
- **Hamleler:** Čaputová: çatışmasız, açık "adil Slovakya" mesajı; Karácsony: tek ortak aday, konut, sağlık, ekoloji; Pavel: korku kampanyasına karşı güvence ve sakinlik.
- **Sonuç:** Čaputová %58'den fazla (katılım %42'nin altında); Karácsony %51-44; Pavel %58,33.
- **Ders:** Yerel ve CB seçimi yeni yüz için giriş kapısı.
- **Aktarım:** Ara ve yerel seçimi sınama alanı yap.
- **Kaynak:** https://osw.waw.pl/en/publikacje/analyses/2019-04-03/slovakia-president-caputova ; https://www.osw.waw.pl/en/publikacje/analyses/2019-10-15/local-elections-hungary-opposition-wins-big-cities ; https://en.wikipedia.org/wiki/2023_Czech_presidential_election

### `V14` Brezilya 2022: Lula ve Alckmin

- **Bağlam:** Görevdeki rakip Bolsonaro.
- **Hamleler:** eski rakip Alckmin yardımcı aday; geniş cephe.
- **Sonuç:** Lula %50,90, Bolsonaro %49,10.
- **Ders:** Eski rakiple bilet, CB seçimine uyan model.
- **Aktarım:** İttifak adayı güvence sinyali verir.
- **Kaynak:** https://en.wikipedia.org/wiki/2022_Brazilian_general_election

### `V15` Yurt dışında yeni parti girişleri

| Parti | Hamle | Sonuç ve ders | Kaynak |
|---|---|---|---|
| En Marche (Fransa) | 25 bin uzun görüşme, 176 sayfalık teşhis, küçük bağış (kapı sayısı kaynaklarda çelişkili) | Dinleme programdan önce | https://carnegieendowment.org/research/2018/04/en-marche-from-a-movement-to-a-government |
| Podemos (İspanya) | halk meclisi ve "çemberler", kitlesel bağış, lider TV yorumcusu | ≈4 ayda 5 AP sandalyesi; tanınır lider koşulu | https://www.opendemocracy.net/en/rise-of-podemos-and-its-peoples-assembly/ |
| M5S (İtalya) | blog ve yerel buluşmalar, 2005'ten 2013'e | 2013 %25,6; uzun ön hazırlık | https://en.wikipedia.org/wiki/Five_Star_Movement |
| Halkın Hizmetkârı (Ukrayna) | ünlü ve dizi markası | %43,16, 254/450; 2020 yerelde zayıf | https://en.wikipedia.org/wiki/Servant_of_the_People_(political_party) ; https://carnegieendowment.org/posts/2019/07/landslide-victory-for-zelenskys-party-in-ukraine-what-next |

### `V16` Türkiye'de yeni parti girişleri

| Parti | Ne oldu | Ders | Kaynak |
|---|---|---|---|
| ANAP 1983 | %45,14 (7.833.148); sandalye kaynakta 211 ya da 212 | Olağanüstü bağlam, tekrarlanmaz | https://www5.tbmm.gov.tr/develop/owa/secim_sorgu.secimdeki_partiler?p_secim_yili=1983 ; https://bianet.org/yazi/1983-1987-alti-yil-sonra-sandik-basi-164709 |
| AKP 2002 | %34,28 (363 ya da 365 sandalye); Erol Olçok; 40 günde 68 miting | Hazır kadro ve örgüt | https://en.wikipedia.org/wiki/2002_Turkish_general_election ; https://bianet.org/yazi/2002-ezber-bozan-secim-164720 ; https://en.wikipedia.org/wiki/Justice_and_Development_Party_(Turkey) |
| Genç Parti 2002 | %7,25 (2.285.598), ≈90 gün, Ali Taran, 0 sandalye | Para ve medya örgütsüz yetmez | https://bianet.org/yazi/uce-karsi-iki-hilal-genc-parti-surprizi-14919 ; https://en.wikipedia.org/wiki/Young_Party |
| İYİ 2018 | %9,96, 43 sandalye | İttifakla giriş | https://medyascope.tv/2018/07/04/ysk-kesin-secim-sonuclarini-acikladi/ ; https://en.wikipedia.org/wiki/Good_Party |
| DEVA, Gelecek | DEVA 9 Mar 2020, Gelecek 12 Ara 2019; 2024: %0,33 ve %0,07 | Sınanmamış lider partisi riskli | https://en.wikipedia.org/wiki/Democracy_and_Progress_Party |
| Zafer, Memleket | Zafer 2023 %2,23, 2024 %2,59 | Tek konulu partinin tavanı `[ÇIKARIM]` | https://en.wikipedia.org/wiki/Victory_Party_(Turkey) ; https://en.wikipedia.org/wiki/Homeland_Party_(Turkey,_2021) |
| YRP, Anahtar | YRP 2023 %2,80 (5 sandalye), 2024 ≈%6,2; Anahtar 30 Eki 2024 | Mevcut tabana dayanan büyüme | https://en.wikipedia.org/wiki/New_Welfare_Party ; https://en.wikipedia.org/wiki/Key_Party_(Turkey) ; https://www.ntv.com.tr/turkiye/milletvekili-secimi-kesin-sonuclari-aciklandi-hangi-partide-kac-milletvekili-yer-alacak,FSbRAZhOLEO9-AqLPatS_A |

Bağlam (güncel): 21 Mayıs 2026 mutlak butlan kararı; 24 Temmuz 2026 Özel Yeni Parti'yi 91 vekille kurdu; İmamoğlu yaklaşık 12 Ağustos 2026'da CHP'den ayrıldı. https://en.wikipedia.org/wiki/Republican_People%27s_Party_absolute_nullity_crisis ; https://en.wikipedia.org/wiki/Ekrem_%C4%B0mamo%C4%9Flu . Beş günde 113.678 bağışçı, 240.305.252 TL: https://bianet.org/haber/yeni-parti-bes-gunde-240-3-milyon-tl-bagis-topladi-322188 . İmza sayısı tartışmalı (25,1 milyon'a karşı ≈2,5 milyon) `[İDDİA]`: https://www.cumhuriyet.com.tr/turkiye/yeni-parti-ile-butlan-chp-si-arasinda-imza-tartismasi-kotu-niyetli-bir-yaklasim-2567383 . Mevzuat: https://www.lexpera.com.tr/mevzuat/kanunlar/siyasi-partiler-kanunu-2820 ; https://www.alomaliye.com/2022/04/06/7393-sayili-milletvekili-secimi-kanunu/

### `V17` Türkiye 2024 yerel: CHP

- **Bağlam:** 2023 yenilgisinden sonra yenilenme.
- **Hamleler:** genç ve yerelde köklü adaylar; genel başkan değişimi; ittifak dağıldı, seçmen stratejik davrandı; enflasyon gündemi; YRP iktidar seçmeni çekti.
- **Sonuç:** CHP %37,8, AKP %35,5, 35 il; katılım ≈%90'dan (2023) ≈%76'ya.
- **Ders:** Yenilgiden sonra yenilen, örgütü tut; iktidar seçmeninin sandığa gitmemesi de belirleyici.
- **Aktarım:** Bu sonuç kısmen katılım düşüşüdür, ikna diye okuma.
- **Kaynak:** https://journalofdemocracy.org/online-exclusive/how-turkeys-opposition-won-big

### Emsallerden çıkan 8 kural

1. Güçlü lideri hedef alma, geçimi ve yereli konuş; ana mesele yolsuzluksa onu konuş (`V01`, `V04`, `V10`).
2. Rakibi taklit etme; kendi boşluğunda kal (`V03`, `V08`).
3. Ya tam ittifak ya net tek alternatif; yarım ittifaktan kaçın, ağır gerilemede hiçbiri garanti değil (`V06`, `V09`).
4. Ön seçimden sonra tek karar hattı ve saha yükümlülüğü (`V07`).
5. Yeni parti: önce dinle, sonra program; ara seçimde kendini kanıtla (`V01`, `V15`, `V16`).
6. Parayı ve medyayı örgütle birlikte kur (`V16` Genç Parti).
7. Her sandıkta görevli, tutanak akışı, ikinci sayım; yedek aday planı (`V04`, `V05`, `V11`, `M14`).
8. Önde görünen ankette gevşeme; yenilgiden sonra yenilen ve örgütü koru (`V03`, `V17`).

## Bölüm E: Özkan modeline eklenecek yenilikler

Öncelik sırasıyla. Hepsi yeni ektir ya da güncellemedir; Özkan'a ait diye sunma.

| Ek | Neden | Hangi `M`/`V` | Hangi `İ`/`A` | İlk adım | Risk |
|---|---|---|---|---|---|
| 1. Dinleme kampanyası programdan önce | Yeni parti verisizdir | `M09`, `V01`, `V15` | `İ7`, `A2` | 10-15 görüşme | Sonuç yansımazsa güven kaybı |
| 2. Temsilsiz seçmenle başlayan hedef sırası | İ6 sırası yerleşik parti için kurulu `[ÇIKARIM]` | `V01`, `M13` | `İ6`, `A3` | Seçmen gruplarını yaz | Tabanı ihmal |
| 3. Sandık kapsama planı ve ölçüsü | En somut kayıp kapatma | `M14`, `V04` | `İ10`, `A14` | İlçe kapsama tablosu | Örgüt yetmez |
| 4. Deepfake olay masası ve etiket kuralı | 2023 sonrası zorunlu | `M18`, `M11` | `İ8`, `A15` | Resmî kanal listesi | Gereksiz yalanlama |
| 5. Aşılama takvimi | Saldırı öngörülebilir | `M11` | `A12` | 3 saldırı senaryosu | Saldırıyı tanıtma |
| 6. Mesaj testi (deney) | Tahmin yerine sınama | `M12`, `M02` | `İ2`, `İ7`, `A3` | 3 tema, küçük deney | Küçük örneklem yanıltır |
| 7. Yedek kanal planı | Erişim engeli gerçek | `M21` | `İ8`, `A9` | Yedek hesap ve site | Sahte hesap açığı |
| 8. İlişkisel görev sistemi | Tanıdık teması ucuz | `M13`, `M07` | `İ11`, `A10` | Görev listesi | Veri ihlali |
| 9. Seçimden geriye yasal takvim | 2820 md.36, baraj | `M22`, `V01` | `İ9`, `A14` | Tarih tablosu | Geç kalma |
| 10. Ara ve yerel seçimle kanıt | Güvenilirlik üretir | `V01`, `V13` | `İ9` | Sınanacak il seç | Kötü sonuç damgası |
| 11. Onaylı sohbet botu (bilgi amaçlı) | 2025 deneyleri güçlü | `M17` | `İ3`, `A11` | Metin tabanı | Uydurma yanıt |
| 12. Yerel kadro hızlı kurma | Ünlü lider yetmez | `V15`, `V16` | `İ11`, `A14` | İlçe sorumlusu | Kalitesiz büyüme |

## Bilinmeyenler ve bulunamayanlar

- Lakoff, Westen, Séguéla (Özkan açısından), Morris, Axelrod, Blair 1997 atfı: bulunamadı. Séguéla'nın 1991 ANAP kampanyasında danışmanlık yaptığı basında aktarılır `[DIŞ]` `O`: https://www.sozcu.com.tr/reklamlari-izlediniz-wp7821968 ; Özkan'la bağı kurulmadı.
- CHP Parti Okulu dersi: belgelenemedi.
- Yurt dışı işlerinde aday, parti, yıl, sonuç yok. Arnavutluk, Azerbaycan, Ukrayna, Kosova, Makedonya için iz yok.
- Dialogue International ölçek iddiası ("25 ülke, 27 ofis"): doğrulanamadı, kullanma.
- IAPC başkan yardımcılığı yılları kaynaklarda tutarsız; 7 ülke beyanı ile adı geçen 4-5 ülke örtüşmüyor.
- EAPC 2015 İstanbul konferansında Özkan'ın rolü doğrulanmadı.
- İstanbul 2019'da kampanyanın payını ayıran nedensel çalışma yok.
- Yabancı yöntemlerin Türkiye'de sınanmış sürümü: kapı kapı dışında notlarda zayıf.
- Kullanılmayanlar (doğrulanamadı): GOTV tablo rakamları; CETaS, NYU CTP, Jigsaw sayıları; yapay zekâ reklamı yüzdeleri; Sırbistan, Brezilya dezenformasyon ve FSI ayrıntıları; Levitt, Tavits, Lucardie yorumları.
