# YunusMSA - Çoklu Dizi Hizalaması (Multiple Sequence Alignment) Aracı

Bu proje, Biyoinformatik dersi final projesi kapsamında geliştirilmiş açık kaynaklı bir Çoklu Dizi Hizalaması (MSA) aracıdır. Genetik veya protein dizilimlerinin hizalanması işlemlerinde **Dinamik Programlama (Needleman-Wunsch)** algoritmasını kullanır.

## Özellikler

- İki veya daha fazla DNA/RNA/Protein dizisini hizalama yeteneği.
- Eşleşme (match), eşleşmeme (mismatch) ve boşluk (gap) cezası mantığına dayalı matematiksel skorlama.
- Kullanımı kolay, modüler Python yapısı.

## Kurulum

Bu kütüphane doğrudan GitHub üzerinden yerel sistemlere kurulabilir. Kurulum için terminalinizde aşağıdaki komutu çalıştırmanız yeterlidir:

```bash
pip install git+https://github.com/aydogduyunus/YunusMSA.git
```

## Örnek Kullanım

Kurulum tamamlandıktan sonra Python ortamınızda aracı şu şekilde çağırıp kullanabilirsiniz:

```python
from YunusMSA.aligner import DynamicProgrammingMSA

# Algoritmayı başlatın (Varsayılan: match=1, mismatch=-1, gap=-2)
msa = DynamicProgrammingMSA()

# Hizalanacak dizileri liste olarak verin
diziler = ["ATGC", "ATCC", "ATG"]

# Hizalama işlemini çalıştırın
hizalanmis_sonuclar = msa.align(diziler)

# Sonuçları görüntüleyin
print("--- Hizalanmış Sonuçlar ---")
for sonuc in hizalanmis_sonuclar:
    print(sonuc)
```

## Algoritma Hakkında

Projenin merkezinde yer alan motor, Needleman-Wunsch dinamik programlama yaklaşımını kullanmaktadır. Sistem, önce diziler arası matrisleri (N+1 x M+1) ilklendirir, ardından belirlenen skorlama sistemine göre hücreleri doldurur ve sağ alt köşeden geriye doğru iz sürerek (traceback) optimal hizalamayı ortaya çıkarır.
