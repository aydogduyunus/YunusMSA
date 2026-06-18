from YunusMSA.aligner import DynamicProgrammingMSA

def test_et():
    msa = DynamicProgrammingMSA()

    diziler = ["ATGC", "ATCC", "ATG"]

    print("--- Orijinal Diziler ---")
    for dizi in diziler:
        print(dizi)

    sonuclar = msa.align(diziler)

    print("\n--- Hizalanmış (MSA) Sonuç ---")
    for sonuc in sonuclar:
        print(sonuc)

if __name__ == "__main__":
    test_et()