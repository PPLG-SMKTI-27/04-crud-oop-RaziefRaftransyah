class Buku:
    def __init__(self, isbn, judul, pengarang, jumlah, terpinjam=0):
        self.isbn = isbn
        self.judul = judul
        self.pengarang = pengarang
        self.jumlah = jumlah
        self.terpinjam = terpinjam
    
    def __str__(self):
        return f"ISBN: {self.isbn}, Judul: {self.judul}, Pengarang: {self.pengarang}, Jumlah: {self.jumlah}, Terpinjam: {self.terpinjam}"

class Records:
    def __init__(self, isbn, status, tanggal_pinjam, tanggal_kembali="", nama_peminjam=""):
        self.isbn = isbn
        self.status = status
        self.tanggal_pinjam = tanggal_pinjam
        self.tanggal_kembali = tanggal_kembali
        self.nama_peminjam = nama_peminjam
    
    def __str__(self):
        return f"ISBN: {self.isbn}, Status: {self.status}, Tanggal Pinjam: {self.tanggal_pinjam}, Tanggal Kembali: {self.tanggal_kembali}"


books = [
    Buku("9786237121144", "Kumpulan Solusi Pemrograman Python", "Budi Raharjo", 6, 0),
    Buku("9786231800718", "Dasar-Dasar Pengembangan Perangkat Lunak dan Gim Vol. 2", "Okta Purnawirawan", 15, 0),
    Buku("9786026163905", "Analisis dan Perancangan Sistem Informasi", "Adi Sulistyo Nugroho", 2, 1),
    Buku("9786022912828", "Animal Farm", "George Orwell", 4, 0)
]


records = [
    Records("9786022912828", "Selesai", "2025-03-21", "2025-03-28"),
    Records("9786026163905", "Belum", "2025-07-22", "", "")
]

def tampilkan_data():
    for i, book in enumerate(books):
        print(f"{i + 1}. \tISBN\t: {book.isbn}\n"
              f"\tJudul\t: {book.judul}\n"
              f"\tPengarang\t: {book.pengarang}\n"
              f"\tJumlah Buku\t: {book.jumlah}\n"
              f"\tTerpinjam\t: {book.terpinjam}\n")

def tambah_data():
    isbn_baru = input("ISBN : ")
    judul_baru = input("Judul : ")
    pengarang_baru = input("Pengarang : ")
    jumlah_baru = int(input("Jumlah: "))
    
    buku_baru = Buku(isbn_baru, judul_baru, pengarang_baru, jumlah_baru)
    books.append(buku_baru)

def edit_data():
    tampilkan_data()
    index = int(input("Masukkan Nomor Buku Yang Ingin DiGanti : ")) - 1
    
    if 0 <= index < len(books):
        books[index].isbn = input("ISBN : ")
        books[index].judul = input("Judul : ")
        books[index].pengarang = input("Pengarang : ")
        books[index].jumlah = int(input("Jumlah : "))
        books[index].terpinjam = int(input("Terpinjam : "))
    else:
        print("Nomor buku tidak valid!")

def hapus_data():
    tampilkan_data()
    index = int(input("Masukkan Nomor Buku Yang Ingin DIHAPUS : ")) - 1
    
    if 0 <= index < len(books):
        books.pop(index)
        print("Buku berhasil dihapus!")
    else:
        print("Nomor buku tidak valid!")

def tampilkan_peminjaman():
    for i, record in enumerate(records):
        print(f"{i + 1}. \tISBN\t: {record.isbn}\n"
              f"\tStatus\t: {record.status}\n"
              f"\tTanggal Pinjam\t: {record.tanggal_pinjam}\n"
              f"\tTanggal Kembali\t: {record.tanggal_kembali}\n")

def tampilkan_belum():
    nomor = 1
    for record in records:
        if record.status == "Belum":
            print(f"{nomor}. \tISBN\t: {record.isbn}\n"
                  f"\tStatus\t: {record.status}\n"
                  f"\tTanggal Pinjam\t: {record.tanggal_pinjam}\n")
            nomor += 1

def peminjaman():
    tampilkan_data()
    index = int(input("Masukan no buku yang ingin dipinjam: ")) - 1
    
    if 0 <= index < len(books):
        book = books[index]
        if book.jumlah > book.terpinjam:
            nama = input("Masukan nama peminjam: ")
            tanggal_pinjam = input("Masukan tanggal pinjam (YYYY-MM-DD): ")
            
            book.terpinjam += 1
            new_record = Records(book.isbn, "Belum", tanggal_pinjam, "", nama)
            records.append(new_record)
            print("Peminjaman berhasil!")
        else:
            print("Buku tidak tersedia!")
    else:
        print("Nomor buku tidak valid!")

def pengembalian():
    isbn_kembali = input("Masukan ISBN buku yang ingin dikembalikan: ")
    tanggal_kembali = input("Masukan tanggal kembali (YYYY-MM-DD): ")
    

    for record in records:
        if record.isbn == isbn_kembali and record.status == "Belum":

            for book in books:
                if book.isbn == isbn_kembali:
                    book.terpinjam -= 1
                    break
            
          
            record.status = "Selesai"
            record.tanggal_kembali = tanggal_kembali
            print("Pengembalian berhasil!")
            return
    
    print("Record peminjaman tidak ditemukan!")


status = True
while status:
    print("---=== MENU ===---")
    print("[1] Tampilkan Data")
    print("[2] Tambah Data")
    print("[3] Edit Data")
    print("[4] Hapus Data")
    print("------------------")
    print("[5] Tampilkan Semua Peminjaman")
    print("[6] Tampilkan Peminjaman Belum Kembali")
    print("[7] Peminjaman")
    print("[8] Pengembalian")
    print("[X] Keluar")

    menu = input("Masukkan pilihan menu (1-8 atau x): ")
    match menu:
        case "1":
            tampilkan_data()
        case "2":
            tambah_data()
        case "3":
            edit_data()
        case "4":
            hapus_data()
        case "5":
            tampilkan_peminjaman()
        case "6":
            tampilkan_belum()
        case "7":
            peminjaman()
        case "8":
            pengembalian()
        case "x"|"X":
            status = False
