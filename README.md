# iPhone Shortcuts Catalog / iPhone Kestirmeler Kataloğu

A bilingual, searchable catalog of iPhone Shortcuts, with published installation links and step-by-step alternative recipes.

iPhone Kestirmeler uygulaması için kaynak bağlantılı, iki dilli, aranabilir bir katalog. Doğrudan iCloud paylaşım adresleri, yayıncıların .shortcut dosyaları ve adım adım alternatif yapım tarifleri içerir.

**Website / Web sitesi:** https://aaytun-cyber.github.io/iphone-shortcuts-catalog/ (after GitHub Pages is enabled / GitHub Pages etkinleştirildiğinde)

## Catalog / Katalog

- 1,038 source records / kaynak kaydı
- 866 iCloud-linked records / iCloud bağlantılı kayıt
- 70 direct .shortcut-file records / doğrudan dosya bağlantılı kayıt
- 60 alternative construction recipes / alternatif yapım tarifi
- 42 records awaiting installation research / araştırma bekleyen kayıt
- 32 additional automation examples, 31 with setup steps / 32 ek otomasyon örneği, 31 kurulum tarifi
- 30 categories / kategori

This is a research catalog, not a guarantee of compatibility or safety. Installation targets were found in published sources but have not all been imported and executed on a physical iPhone. Alternative recipes are not copies of the original workflows. Review permissions, third-party services, source links, and destructive actions before running any shortcut.

Bu bir araştırma kataloğudur; uyumluluk veya güvenlik garantisi değildir. Kurulum adresleri yayıncıların kaynaklarından bulundu, ancak tümü fiziksel iPhone üzerinde içe aktarılıp çalıştırılmadı. Alternatif tarifler özgün kestirmenin kopyası değildir. Çalıştırmadan önce izinleri, üçüncü taraf hizmetlerini, kaynakları ve silme eylemlerini kontrol edin.

Original shortcut files remain with their respective publishers. This project links to them rather than redistributing third-party files. / Özgün kestirme dosyaları ilgili yayıncıların hakları altında kalır; proje dosyaları yeniden barındırmak yerine bağlantı verir.

Research snapshot / Derleme tarihi: 2026-12-30.

## Contributing / Katkıda bulunma

Use the repository's Issues tab to report broken links or suggest a shortcut. Include the record ID or name, original source URL, installation URL (if available), iOS/app requirements, and a short description. Never submit private data or API keys.

Kırık bağlantıları ve yeni kestirme önerilerini Issues sekmesinden bildir. Kayıt numarası/adı, özgün kaynak adresi, varsa kurulum adresi, iOS/uygulama gereksinimleri ve kısa açıklama ekle. Özel verileri veya API anahtarlarını paylaşma.

## Files / Dosyalar

- `index.html`: self-contained bilingual catalog / iki dilli, tek dosyalık katalog
- `catalog.json`: catalog data with English and Turkish descriptions and recipes / Türkçe ve İngilizce açıklama ve tarifleri içeren veri dosyası
- `template.html`: interface and search/filter logic / arayüz ve arama/filtre mantığı
- `build.py`: regenerate the website after updating data / veriler güncellendikten sonra sayfayı yeniden üretir

To update the catalog, edit `catalog.json` (keep existing record IDs), run `python3 build.py`, and commit the changed data and generated `index.html`. / Kataloğu güncellemek için `catalog.json` dosyasını düzenle (mevcut kayıt numaralarını koru), `python3 build.py` komutunu çalıştır ve değişen veri dosyasıyla üretilen `index.html` dosyasını birlikte kaydet.

When GitHub Pages is enabled, the English view opens by default. The Turkish view can be linked with `?lang=tr`. / GitHub Pages etkinleştirildiğinde İngilizce görünüm varsayılan açılır. Türkçe görünüm için `?lang=tr` kullanılabilir.
