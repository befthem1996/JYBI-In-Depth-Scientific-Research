# Yeniden üretim

## Yayımlanan sayısal kanıtı doğrulama

Çalışma dizininde standart Python kütüphanesiyle aşağıdaki komutları çalıştırın. Model yüklemeden ve ağa bağlanmadan temel sayıları, tekrar cezası aritmetiğini, çöküş adımlarını, müdahaleleri ve onarım paydalarını doğrular.

```sh
sha256sum -c SHA256SUMS
python3 -B reproduction/verify.py
```

## Yerel girdilerle bağımsız model denemesi

İsteğe bağlı model kodu sabitlenmiş resmî Qwen sürümünü destekler. Tarihsel ortam Python 3.12, PyTorch 2.15.0+cpu, Transformers 4.57.6, FP32 CPU, SDPA ve greedy üretim kullandı. Model dosyaları doğrudan resmî kaynaktan edinilir. Kesin tarihsel istemler, ham metin ve eğitim token dizileri paket dışında olduğu için model denemeleri ayrı hak denetiminden geçmiş yerel girdiler gerektirir. Yeni girdilerle yapılan çalışma kavramsal tekrar sayılır. [Kurulum komutları ve girdi şeması](REPRODUCE.en.md)

Tarihsel birebir eğitim tekrarı önceden dondurulmuş aktivasyonları ve özgün toplu hesaplamayı kullanıyordu. Bağımsız betik bunları yeniden hesaplar. Bit düzeyinde eşdeğerlik ve tam çöküş adımı iddia edilmez. F, diğer onarım kolları ve tam başlık/EOS deneylerinin kapsamı sayısal kanıt düzeyindedir. Hazırlıkta çevrimdışı doğrulayıcı çalıştırıldı. Model komutları ve eğitim çalıştırılmadı.
