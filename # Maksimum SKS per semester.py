# ===============================
# PROGRAM REKOMENDASI MATA KULIAH TERMINAL
# ===============================

MAX_SKS = 24  # Maksimum SKS per semester

# -------- DATA MATA KULIAH WAJIB + PILIHAN SEMESTER 1–7 --------
mata_kuliah = [
    # SEMESTER 1 WAJIB
    [1,"Bahasa Inggris",2,"Wajib"],[1,"Pancasila",2,"Wajib"],[1,"Bahasa Indonesia",2,"Wajib"],
    [1,"Basic Science",3,"Wajib"],[1,"Pengenalan Teknologi Informasi",2,"Wajib"],
    [1,"Pengantar Matematika Modern",0,"Wajib"],[1,"Matematika Diskret 1",0,"Wajib"],[1,"Kalkulus",0,"Wajib"],

    # SEMESTER 2 WAJIB
    [2,"Agama",2,"Wajib"],[2,"Kewarganegaraan",2,"Wajib"],[2,"Literasi Digital",2,"Wajib"],
    [2,"Kalkulus Integral",4,"Wajib"],[2,"Aljabar Linear Elementer",3,"Wajib"],
    [2,"Matematika Diskret 2",2,"Wajib"],[2,"Metode Statistika",3,"Wajib"],

    # SEMESTER 3 WAJIB
    [3,"Geometri",3,"Wajib"],[3,"Kalkulus Multivariable",3,"Wajib"],[3,"Algoritma dan Pemrograman",3,"Wajib"],
    [3,"Pengantar Aljabar Abstrak 1",3,"Wajib"],[3,"Pemrograman Linear",3,"Wajib"],[3,"Teori Peluang",3,"Wajib"],
    # SEMESTER 3 PILIHAN
    [3,"Analisis Regresi",3,"Pilihan"],[3,"Statistik Non Parametrik",2,"Pilihan"],[3,"Teori Bilangan",2,"Pilihan"],
    [3,"Teori Graf Lanjut",2,"Pilihan"],[3,"Analisis Vektor",2,"Pilihan"],

    # SEMESTER 4 WAJIB
    [4,"Persamaan Diferensial Biasa",3,"Wajib"],[4,"Pengantar Aljabar Abstrak 2",3,"Wajib"],
    [4,"Aljabar Linear",3,"Wajib"],[4,"Pengantar Statistika Matematika",3,"Wajib"],[4,"Riset Operasi",2,"Wajib"],
    [4,"Pengantar Analisis Numerik",3,"Wajib"],
    # SEMESTER 4 PILIHAN
    [4,"Geometri Transformasi",2,"Pilihan"],[4,"Teori Grup Hingga",2,"Pilihan"],[4,"Analisis Multivariat",3,"Pilihan"],
    [4,"Metode Sampling",4,"Pilihan"],[4,"Logika Fuzzy",3,"Pilihan"],[4,"Teori Permainan",2,"Pilihan"],
    [4,"Piranti Lunak Matematika",2,"Pilihan"],[4,"Kreativitas Matematika",2,"Pilihan"],

    # SEMESTER 5 WAJIB
    [5,"Pengantar Analisis Real 1",3,"Wajib"],[5,"Persamaan Diferensial Parsial",3,"Wajib"],
    [5,"Fungsi Variabel Kompleks 1",3,"Wajib"],[5,"Pengantar Proses Stokastik",3,"Wajib"],[5,"Pemodelan Matematika",3,"Wajib"],
    # SEMESTER 5 PILIHAN
    [5,"Aplikasi Aljabar Linear",2,"Pilihan"],[5,"Aljabar Linear Numerik",3,"Pilihan"],[5,"Sistem Dinamik",3,"Pilihan"],
    [5,"Pengantar Teori Optimasi",3,"Pilihan"],[5,"Metode Numerik",2,"Pilihan"],[5,"Rancangan Percobaan",3,"Pilihan"],
    [5,"Analisis Data",3,"Pilihan"],[5,"Rivalitas Matematika",2,"Pilihan"],

    # SEMESTER 6 WAJIB
    [6,"Pengantar Analisis Real 2",3,"Wajib"],[6,"Fungsi Variabel Kompleks 2",3,"Wajib"],
    [6,"Teknik Penulisan Ilmiah",2,"Wajib"],[6,"Tugas Khusus",2,"Wajib"],[6,"Karir dalam Matematika",1,"Wajib"],
    [6,"Kalimantan Barat dalam Matematika",3,"Wajib"],
    # SEMESTER 6 PILIHAN
    [6,"Teori Koding",3,"Pilihan"],[6,"Pengantar Ruang Metrik",2,"Pilihan"],[6,"Pengantar Topologi",2,"Pilihan"],
    [6,"Masalah Syarat Batas",3,"Pilihan"],[6,"Riset Operasi Lanjut",2,"Pilihan"],[6,"Pengantar Mekanika Fluida",3,"Pilihan"],
    [6,"Metode Deret Waktu",3,"Pilihan"],[6,"Pengantar Matematika Keuangan",2,"Pilihan"],[6,"Persamaan Diferensial Numerik",3,"Pilihan"],

    # SEMESTER 7 WAJIB
    [7,"Seminar",2,"Wajib"],[7,"KKM/KP",2,"Wajib"],
    # SEMESTER 7 PILIHAN
    [7,"Pengantar Matematika Aktuaria",3,"Pilihan"],[7,"Kapita Selekta Statistika",2,"Pilihan"],
    [7,"Pengantar Analisis Fungsional",2,"Pilihan"],[7,"Kapita Selekta Matematika",2,"Pilihan"],[7,"Pengantar Metode Element Hingga",3,"Pilihan"]
]

# ----------------------- PROGRAM -----------------------
semester_input = int(input("Masukkan semester yang ingin diinput nilai wajibnya (1-7): "))

# Ambil mata kuliah wajib semester input
wajib_input = [mk for mk in mata_kuliah if mk[0]==semester_input and mk[3]=="Wajib"]

print(f"\nMasukkan nilai mata kuliah wajib semester {semester_input} (0.0 - 4.0):")
nilai_input = []
for mk in wajib_input:
    while True:
        try:
            nilai = float(input(f"{mk[1]} ({mk[2]} SKS): "))
            if 0.0 <= nilai <= 4.0:
                nilai_input.append(nilai)
                break
            else:
                print("Nilai harus antara 0.0 dan 4.0")
        except:
            print("Input tidak valid. Masukkan angka 0.0 - 4.0")

# Hitung rata-rata nilai
avg_nilai = sum(nilai_input)/len(nilai_input)

# Tentukan kategori kemampuan
if avg_nilai >= 3.5:
    kategori = "Mudah"
elif avg_nilai >= 3.0:
    kategori = "Sedang"
else:
    kategori = "Sulit"

# Semester berikutnya
semester_next = semester_input + 1
wajib_next = [mk for mk in mata_kuliah if mk[0]==semester_next and mk[3]=="Wajib"]
pilihan_next = [mk for mk in mata_kuliah if mk[0]==semester_next and mk[3]=="Pilihan"]

total_wajib_sks = sum([mk[2] for mk in wajib_next])
sisa_sks = MAX_SKS - total_wajib_sks

# Urutkan pilihan berdasarkan kategori
if kategori=="Mudah":
    pilihan_next.sort(key=lambda x:x[2], reverse=True)
else:
    pilihan_next.sort(key=lambda x:x[2])

# Pilih mata kuliah pilihan sampai sisa SKS habis
rekom_pilihan = []
sks_terpakai = 0
for mk in pilihan_next:
    if sks_terpakai + mk[2] <= sisa_sks:
        rekom_pilihan.append(f"{mk[1]} ({mk[2]} SKS)")
        sks_terpakai += mk[2]

# Tampilkan hasil
print("\n=== Rekomendasi Mata Kuliah Semester Berikutnya ===")
print("Mata Kuliah Wajib:")
for mk in wajib_next:
    print(f"- {mk[1]} ({mk[2]} SKS)")

print(f"\nMata Kuliah Pilihan Rekomendasi ({sks_terpakai} SKS dari {sisa_sks} SKS tersedia):")
for mk in rekom_pilihan:
    print(f"- {mk}")

print(f"\nKategori kemampuan berdasarkan nilai wajib sebelumnya: {kategori}")
