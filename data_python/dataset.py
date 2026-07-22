from _csv import Writer
import csv 
import os

print("++++++++ PROGRAM INPUT DATA SEDA (CSV) ++++++++")

file_csv = "data_desa.csv"

if not os.path.exists(file_csv):
    with open(file_csv, mode='w', newline='\n') as file :
        writer = csv.writer(file)
        writer.writerow(["NOMOR KTP", "NAMA LENGKAP", "ALAMAT", "JENIS KELAMIN"])

def ktp_sudah_terdaftar(ktp_baru):
    with open(file_csv, mode='r') as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            if row[0] == ktp_baru:
                return True 
        return False

while True:
    print("======== INPUT DATA PENDUDUK ========")

    ktp = input("Masukan Nomor KTP: ")

    if ktp_sudah_terdaftar(ktp):
        print("Nomor KTP sudah terdaftar. Silahkan masukan nomor KTP yang lain !")
        continue
    nama = input("Masukan Nama Lengkap: ")
    alamat = input("Masukan Alamat: ")
    jenis_kelamin = input("Masukan Jenis Kelamin (L/P): ")

    with open(file_csv, mode='a', newline="") as file:
      writer: Writer = csv.writer(file)
      writer.writerow([ktp, nama, alamat, jenis_kelamin])

    print("\n======= Data Berhasil Disimpan =======")

    ulang = input("Apakah anda ingin menambahkan data lagi? (y/n): ")
    if ulang != "y":
     break
print("\n======= Data Berhasil Disimpan =======", file_csv)