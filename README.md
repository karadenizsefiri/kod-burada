# Kod Burada

![Kod Burada](assets/kod-burada.svg)

Umut burada. Kod da burada.

Siyasal iletişim modellerinin Claude Code skill'i olarak açık kaynak derlemi; ilk model Murat Ongun iletişim modeli, başka modeller eklenecek.

## Bu depo ne değildir

- Murat Ongun'la ya da adı geçen hiçbir kişi veya kurumla bağlantılı değildir, onların onayını taşımaz. Tamamen kamuya açık kaynaklardan derlenmiş bağımsız bir analizdir.
- `[İDDİA]` etiketli satırlar yargı sürecindeki iddialardır, kesinleşmiş hüküm değildir; masumiyet karinesi geçerlidir.
- `HUKUKI-CERCEVE.md` hukuki tavsiye değildir.

## İçerik

| Yol | Ne |
|---|---|
| `skills/ongun/SKILL.md` | Giriş kapısı: okuma sırası, çıktı kipleri, çıktı kuralları |
| `skills/ongun/model/MODEL.md` | Çekirdek model: ilkeler, uyarlama protokolü, sınırlar |
| `skills/ongun/model/DIL-DERLEMI.md` | Ölçülmüş X dili (uzunluk, biçim, şema sıklığı) |
| `skills/ongun/model/DIL-VE-ZAMANLAMA.md` | Dil şemaları, şablonlar ve zamanlama |
| `skills/ongun/model/VAKA-KUTUPHANESI.md` | Emsal vakalar ve kaynakları |
| `skills/ongun/model/KURESEL-EMSALLER.md` | Küresel emsaller ve kanıta dayalı geliştirmeler |
| `skills/ongun/model/HUKUKI-CERCEVE.md` | Dijital siyasi iletişimin hukuki ve düzenleyici çerçevesi |
| `skills/ongun/model/DIJITAL-OPERASYON.md` | Hesap düzeni, kanallar, roller, prodüksiyon |
| `skills/ongun/model/TURKIYE-KIYAS.md` | Türkiye'deki muadil yapılarla kıyas |
| `skills/ongun/model/GORUSME-SORULARI.md` | Boş alanları kapatacak görüşme soruları |
| `skills/ongun/model/akil-haritasi.mmd` | Modelin akıl haritası (Mermaid) |
| `skills/ongun/evals/` | Sınama vakaları, çıktılar ve puanlama |

## Kurulum

`skills/ongun` klasörünü `~/.claude/skills/ongun` altına kopyalayın (Windows: `%USERPROFILE%\.claude\skills\ongun`). Komutlar depo kökünde çalıştırılır.

Bash:

```bash
mkdir -p ~/.claude/skills && cp -r skills/ongun ~/.claude/skills/
```

PowerShell:

```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\.claude\skills" | Out-Null; Copy-Item -Recurse skills\ongun "$env:USERPROFILE\.claude\skills\"
```

Sonra Claude Code'da "Ongun'a göre uyarla: …" deyin.

## Etiket sistemi

| Etiket | Anlamı |
|---|---|
| `[ONGUN-DAVRANIŞ]` | Kamuya açık, belgelenmiş kendi davranışı (tweet, açıklama, yayın) |
| `[ONGUN-BEYAN]` | Kendi anlatımı (savunma, röportaj); tek taraflı |
| `[EKİP]` | İmamoğlu kampanya ekibi; Ongun'a mal edilmez |
| `[KURUM]` | İBB kurumsal kalıbı ya da kurum belgesi |
| `[DIŞ]` | Dış gözlem, üçüncü taraf anlatımı |
| `[İDDİA]` | Kanıtlanmamış suçlama ya da taraf iddiası |
| `[ÇIKARIM]` | Notlardan çıkarılan örüntü, modelin yorumu |

Güven: `Y` yüksek (çok kaynaklı/teyitli), `O` orta (tek kaynak ya da kısmen), `D` düşük (özet/teyitsiz).

## Sınama durumu

- 6 vaka, 5 tur.
- T1–T3 GEÇTİ (2.–3. tur); T4–T6 son turda BELİRSİZ; KALDI yok.
- Son turdan sonraki 7 düzeltme henüz sınanmadı.
- Ayrıntı: `skills/ongun/evals/ciktilar/PUANLAMA.md`.

## Bilinen sınırlar

- İç işleyiş (onay zinciri, içerik takvimi, ekip) boştur; yalnız görüşmeyle kapanır (`GORUSME-SORULARI.md`).
- 2020–2024 dil ölçümü arşiv örneklemidir (n=99; 2019 ve 2025 yok); 2026 doğrudan ölçüm n=157.
- Harcama rakamlarında ikinci bağımsız kaynak yoktur.
- Hukuki satırlar 4 Ocak 2027 duruşmasından sonra güncellenmelidir.
- Ham araştırma notları bu sürümde yoktur.

## Yapılmayacaklar

Skill'in kendi sınırı: belgesiz suçlama, ses veya görüntü taklidi (deepfake), sahte hesap, kişisel ya da sağlık imalı aşağılama içeriği üretilmez.

## Katkı ve lisans

Depoya doğrudan yazma yoktur; issue açın ya da fork + pull request gönderin ([CONTRIBUTING.md](CONTRIBUTING.md)). Lisans: [MIT](LICENSE).
