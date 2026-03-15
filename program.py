import random
import datetime

data_aktivitas = {
    "senang": ["jalan-jalan", "menonton film", "olahraga", "bermain game"],
    "sedih": ["mendengarkan musik", "menulis jurnal", "tidur", "mengobrol dengan teman"],
    "bosan": ["membaca buku", "belajar hal baru", "memasak", "membersihkan kamar"]
}

print("=== PROGRAM REKOMENDASI AKTIVITAS ===")

nama = input("masukkan nama Anda: ")
mood = input("bagaimana suasana hati Anda hari ini? (senang/sedih/bosan): ").lower()

if mood in data_aktivitas:

    aktivitas = random.choice(data_aktivitas[mood])

    waktu = datetime.datetime.now()

    print("\nHalo,", nama)
    print("waktu saat ini:", waktu.strftime("%d-%m-%Y %H:%M:%S"))
    print("rekomendasi aktivitas untuk anda:", aktivitas)

else:
    print("Maaf, mood tidak dikenali.")