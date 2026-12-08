# 1. Basis Fakta Awal (Data yang diketahui)
#fakta = {"baterai_habis", "lampu_indikator_mati"}

fakta = {"perlu_dicas", "baterai_habis"}
# 2. Basis Pengetahuan (Knowledge Base: Aturan IF - THEN)
# Format: (set_kondisi_if, fakta_baru_then)
aturan = [
    ({"baterai_habis", "lampu_indikator_mati"}, "laptop_tidak_bisa_hidup"),
    ({"laptop_tidak_bisa_hidup"}, "perlu_dicas"),
    ({"perlu_dicas", "charger_rusak"}, "ganti_charger"),
]

print("Fakta Awal:", fakta)

# 3. Mesin Inferensi (Inference Engine) Forward Chaining
ada_fakta_baru = True
langkah = 1

while ada_fakta_baru:
    print("while")
    ada_fakta_baru = False
    loop = 1
    for kondisi, kesimpulan in aturan:
        print("loopong ke ",loop)
        loop = loop+1      
        print("looping fakta ",fakta)
        # Cek apakah seluruh syarat kondisi ada di dalam kumpulan fakta
        print("Kondisi ",kondisi)
        if kondisi.issubset(fakta) and kesimpulan not in fakta:
            print("data ",kesimpulan)
            fakta.add(kesimpulan)
            print(f"Langkah {langkah}: Aturan IF {kondisi} terpenuhi -> Menemukan fakta baru: '{kesimpulan}'")
            ada_fakta_baru = True
            langkah += 1

print("\nKumpulan Fakta & Kesimpulan Akhir:\n", fakta)