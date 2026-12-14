[English](../../README.md) | [Português (Brasil)](README.pt-BR.md) | [Español](README.es.md) | [Català](README.ca.md) | [Italiano](README.it.md) | [简体中文](README.zh-CN.md) | [Русский](README.ru.md) | [Bahasa Indonesia](README.id.md) | [Polski](README.pl.md) | [日本語](README.ja.md) | [العربية](README.ar.md) | [Ελληνικά](README.el.md) | **Türkçe** | [עברית](README.he.md)

# Hakkında

PlayStation 5 ve PlayStation 4 çalıştırılabilir dosyalarını yerel Linux, Windows ve macOS ikili dosyalarına otomatik taşıma (artı deneysel iOS hedefi).

Ryty, AnyPS5'in bir çatalıdır (fork) - ana README'deki teşekkürlere bakın.

Projede, çalıştırılabilir dosyayı hedef sistemin kendi formatına dönüştüren bir [relinker](../../core/relinker) ve [sistem prx kütüphanelerinin](../../core/libs/prx) dinamik bağlamaya uygun implementasyonları bulunur. Emülasyon ya da ayrı bir çalışma zamanı süreci kullanılmaz.

[Kullanım](USAGE.md), [Derleme talimatları](../dev/BUILD.md), [Mimari](../dev/ARCHITECTURE.md), [Projenin teknik borcu](../dev/TechnicalDebt.md), [kod stili kuralları](../dev/CONVENTIONS.md), [katkıda bulunma](../../CONTRIBUTING.md)

## Durum

[![libraries](https://aarvsn.github.io/Ryty/badge-libraries.svg)](https://aarvsn.github.io/Ryty/progress.html) [![RDNA2 reference shader forms decoded](https://aarvsn.github.io/Ryty/badge-shaders.svg)](https://aarvsn.github.io/Ryty/progress.html) [![gfx1013 reference shader forms decoded](https://aarvsn.github.io/Ryty/badge-shaders-gfx1013.svg)](https://aarvsn.github.io/Ryty/progress.html) [![implemented in 7 days](https://aarvsn.github.io/Ryty/badge-week.svg)](https://aarvsn.github.io/Ryty/history.html)

[![progress map](https://aarvsn.github.io/Ryty/progress.svg)](https://aarvsn.github.io/Ryty/progress.html)

[İlerleme geçmişi](https://aarvsn.github.io/Ryty/history.html)

<sub>* Sistem kütüphaneleri: Oran, PS5'teki tüm sistem fonksiyonlarına göre değil, projenin şu ana kadar bildiği fonksiyonlara ([core/libs/prx](../../core/libs/prx) içinde deklare edilenler) göre hesaplanır. Daha fazla fonksiyon deklare edildikçe toplam sayı artar.</sub>

Desteklenmeyen ya da beklenmeyen bir durumda C++ istisnası (genellikle `std::runtime_error`) fırlatılır. Hiçbir yerde yakalanmayan bir istisna `what()` mesajını stderr'e yazdırır ve programı sonlandırır.

[Shader recompiler](../../core/shader/recompiler/Recompiler.cpp) başarıyla SPIR-V üretir (`ANYPS5_ENABLE_SPIRV_TOOLS` ile derlendiğinde [Spirv-Tools](../../3rdparty/SPIRV-Tools) ile doğrulanır).

## Uyumluluk

Her oyunun durumu ve test raporları GitHub tartışmalarında, her başlık için bir konu bulunur. Test edilmiş oyunlar ve bilinen sorunlar için [oyun uyumluluk listesine](COMPATIBILITY.md) bakın.

## Kontrol eşleme

SDL eşlemesi bulunan oyun kontrolcüleri, analog çubuklar ve tetik tuşları dahil, desteklenir. Klavye ve fare kontrolleri `ryty-input.ini` dosyasıyla yapılandırılabilir. Desteklenen cihazlar ve yapılandırma formatı için [kontrol eşleme](INPUT_MAPPING.md) sayfasına bakın.

## Yasal Uyarı

Bu proje birlikte çalışabilirlik, araştırma, arşivleme ve uyumluluk amacıyla hazırlanmıştır. Telif hakkıyla korunan yazılım, bellenim (firmware), şifreleme anahtarı ya da kapalı kaynaklı kütüphane içermez, dağıtmaz ve gerektirmez. Bu projeyle kullanılan ikili dosyaların (binary) yürürlükteki yasalara ve ilgili lisans şartlarına uygun biçimde edinilmesi ve kullanılması kullanıcıların kendi sorumluluğundadır.

Ryty bağımsız bir projedir. Sony Interactive Entertainment ile bağlantılı değildir; Sony tarafından yetkilendirilmemiş veya onaylanmamıştır. "PlayStation" ve "PS5", Sony Interactive Entertainment Inc. şirketinin ticari markalarıdır.

## Lisans

Bu proje, GNU Genel Kamu Lisansı'nın yalnızca 2. sürümü kapsamında lisanslanmıştır.
