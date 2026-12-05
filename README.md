# tr-metin

Türkçeye doğru metin işlemleri. Bağımlılık yok.

**Tarayıcıda dene:** https://westrox1337.github.io/tr-metin/

Python'un kendi `lower()` / `upper()` fonksiyonları Türkçede yanlış çalışır:

```python
"IŞIK".lower()   # 'işik'   (yanlış)
"izmir".upper()  # 'IZMIR'  (yanlış)
"İ".lower()      # 'i̇'      (iki karakter: i + birleşik nokta)
```

## Kullanım

```python
from tr_metin import kucuk, buyuk, baslik, ascii_yap, slug, sirala

kucuk("IŞIK İZMİR")              # 'ışık izmir'
buyuk("ışık izmir")              # 'IŞIK İZMİR'
baslik("istanbul'da IŞIK")       # "İstanbul'da Işık"
ascii_yap("Çağrı Işık")          # 'Cagri Isik'
slug("Şirket Raporu (2026)!")    # 'sirket-raporu-2026'
sirala(["şeker", "su", "çay", "ceviz"])  # ['ceviz', 'çay', 'su', 'şeker']
```

`sorted()` ile kendi verine uygulamak için: `sorted(kayitlar, key=lambda k: siralama_anahtari(k.ad))`.

## Komut satırı

```
pip install .
tr-metin slug "Güzel Dosya Adı"     # guzel-dosya-adi
echo "ışık" | tr-metin buyuk        # IŞIK
```

## Test

```
pip install pytest
python -m pytest
```

Lisans: MIT
