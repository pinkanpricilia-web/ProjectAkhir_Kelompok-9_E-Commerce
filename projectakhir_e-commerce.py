# ==========================================================
# PROGRAM SIANTAR
# Sistem Informasi Antar dan Belanja Masyarakat
# ==========================================================
# Fitur:
# 1. Login berdasarkan role dan username
# 2. Akun penjual dan driver sudah tersedia
# 3. Pembeli dapat membuat akun sendiri
# 4. Penjual dapat mengelola produk (CRUD)
# 5. Pembeli dapat mencari produk, belanja, dan checkout
# 6. Driver dapat melihat dan mengubah status pesanan
# 7. Pembeli dapat melihat riwayat pesanan
# ==========================================================



# ==========================================================
# FASE 1 - DATA AWAL PROGRAM
# ==========================================================

# Akun penjual yang sudah ditentukan oleh program
akun_penjual = {
    "admin_penjual": {
        "password": "admin123",
        "nama": "Penjual SiAntar"
    }
}

# Akun driver yang sudah ditentukan oleh program
akun_driver = {
    "driver01": {
        "password": "driver123",
        "nama": "Driver SiAntar"
    }
}

# Data akun pembeli yang dapat bertambah melalui pendaftaran
akun_pembeli = {}

# Data produk
produk = {
    "P001": {
        "nama": "Nasi Goreng",
        "harga": 15000,
        "stok": 10,
        "kategori": "Makanan"
    },
    "P002": {
        "nama": "Es Teh",
        "harga": 5000,
        "stok": 15,
        "kategori": "Minuman"
    },
    "P003": {
        "nama": "Mie Ayam",
        "harga": 12000,
        "stok": 8,
        "kategori": "Makanan"
    },
    "P004": {
        "nama": "Air Mineral",
        "harga": 4000,
        "stok": 20,
        "kategori": "Minuman"
    }
}

# Keranjang setiap pembeli
keranjang = {}

# Menyimpan seluruh pesanan
pesanan = {}

# Biaya pengiriman
ongkir = 5000

# Nomor urut pesanan
nomor_pesanan = 1



# ==========================================================
# FASE 2 - FUNGSI INPUT DAN VALIDASI
# ==========================================================

# Fungsi untuk memastikan nama tidak kosong dan hanya huruf
def input_nama(pesan):
    while True:
        nama = input(pesan).strip()

        if nama == "":
            print("Nama tidak boleh kosong!")
        elif not nama.replace(" ", "").isalpha():
            print("Nama hanya boleh berisi huruf dan spasi!")
        else:
            return nama.title()


# Fungsi untuk memastikan input angka sesuai batas minimum
def input_angka(pesan, minimum=0):
    while True:
        try:
            angka = int(input(pesan))

            if angka < minimum:
                print("Angka tidak boleh kurang dari", minimum)
            else:
                return angka

        except ValueError:
            print("Masukkan angka yang benar!")


# Fungsi untuk mengambil username
def input_username(pesan):
    while True:
        username = input(pesan).strip().lower()

        if username == "":
            print("Username tidak boleh kosong!")
        elif " " in username:
            print("Username tidak boleh menggunakan spasi!")
        elif not username.replace("_", "").isalnum():
            print("Username hanya boleh berisi huruf, angka, dan underscore!")
        else:
            return username


# Fungsi untuk mengambil ID dan mengubahnya menjadi huruf kapital
def input_id(pesan):
    return input(pesan).strip().upper()



# ==========================================================
# FASE 3 - PENDAFTARAN AKUN PEMBELI
# ==========================================================

def daftar_pembeli():
    print("\n========== DAFTAR AKUN PEMBELI ==========")

    # Meminta nama pembeli
    nama = input_nama("Masukkan nama: ")

    # Meminta username yang belum digunakan
    while True:
        username = input_username("Buat username: ")

        if username in akun_pembeli:
            print("Username sudah digunakan!")

        elif username in akun_penjual or username in akun_driver:
            print("Username sudah digunakan oleh role lain!")

        else:
            break

    # Meminta password
    while True:
        password = input("Buat password: ")

        if password == "":
            print("Password tidak boleh kosong!")
            continue

        konfirmasi = input("Ulangi password: ")

        if password == konfirmasi:
            break
        else:
            print("Password tidak cocok, coba lagi!")

    # Menyimpan data akun pembeli
    akun_pembeli[username] = {
        "nama": nama,
        "password": password
    }

    # Membuat keranjang khusus pembeli
    keranjang[username] = []

    print("\nPendaftaran berhasil!")
    print("Username:", username)
    print("Silakan login menggunakan username dan password.")



# ==========================================================
# FASE 4 - LOGIN BERDASARKAN ROLE, USERNAME, DAN PASSWORD
# ==========================================================

def login():
    print("\n===================================")
    print("          LOGIN SIANTAR")
    print("===================================")
    print("1. Penjual")
    print("2. Pembeli")
    print("3. Driver")
    print("4. Keluar")

    pilihan = input("Pilih role: ").strip()

    # LOGIN PENJUAL
    if pilihan == "1":
        username = input_username("Masukkan username: ")
        password = input("Masukkan password: ")

        if username in akun_penjual:
            if akun_penjual[username]["password"] == password:
                print("Login penjual berhasil!")
                menu_penjual()
            else:
                print("Password penjual salah!")
        else:
            print("Username penjual tidak terdaftar!")

    # LOGIN PEMBELI
    elif pilihan == "2":
        print("\n1. Login")
        print("2. Daftar akun")

        pilihan_pembeli = input("Pilih menu: ").strip()

        if pilihan_pembeli == "1":
            username = input_username("Masukkan username: ")
            password = input("Masukkan password: ")

            if username in akun_pembeli:
                if akun_pembeli[username]["password"] == password:
                    print("Login pembeli berhasil!")
                    print("Selamat datang,", akun_pembeli[username]["nama"])
                    menu_pembeli(username)
                else:
                    print("Password pembeli salah!")
            else:
                print("Username belum terdaftar!")

        elif pilihan_pembeli == "2":
            daftar_pembeli()

        else:
            print("Pilihan tidak tersedia!")

    # LOGIN DRIVER
    elif pilihan == "3":
        username = input_username("Masukkan username: ")
        password = input("Masukkan password: ")

        if username in akun_driver:
            if akun_driver[username]["password"] == password:
                print("Login driver berhasil!")
                menu_driver()
            else:
                print("Password driver salah!")
        else:
            print("Username driver tidak terdaftar!")

    # KELUAR DARI PROGRAM
    elif pilihan == "4":
        print("Terima kasih telah menggunakan SiAntar!")
        return False

    else:
        print("Pilihan tidak tersedia!")

    return True


# ==========================================================
# FASE 5 - FITUR PENJUAL
# ==========================================================

# Menampilkan seluruh produk
def lihat_produk():
    print("\n========== DAFTAR PRODUK ==========")

    if len(produk) == 0:
        print("Belum ada produk.")
        return

    # Mengambil kategori unik menggunakan Set
    kategori_produk = set()

    for id_produk, data in produk.items():
        kategori_produk.add(data["kategori"])

        print("--------------------------------")
        print("ID       :", id_produk)
        print("Nama     :", data["nama"])
        print("Harga    : Rp", data["harga"])
        print("Stok     :", data["stok"])
        print("Kategori :", data["kategori"])

    print("--------------------------------")
    print("Kategori tersedia:", ", ".join(sorted(kategori_produk)))


# Menambahkan produk baru
def tambah_produk():
    print("\n========== TAMBAH PRODUK ==========")

    id_produk = input_id("Masukkan ID produk: ")

    if id_produk in produk:
        print("ID produk sudah digunakan!")
        return

    if not (id_produk.startswith("P") and id_produk[1:].isdigit()):
        print("Format ID harus berupa P diikuti angka, contoh P005!")
        return

    nama = input_nama("Masukkan nama produk: ")
    harga = input_angka("Masukkan harga produk: ", 1)
    stok = input_angka("Masukkan jumlah stok: ", 0)
    kategori = input_nama("Masukkan kategori produk: ")

    # Menyimpan produk baru ke Dictionary
    produk[id_produk] = {
        "nama": nama,
        "harga": harga,
        "stok": stok,
        "kategori": kategori
    }

    print("Produk berhasil ditambahkan!")


# Mencari produk berdasarkan kategori
def cari_kategori():
    print("\n========== CARI KATEGORI ==========")

    kategori = input("Masukkan kategori: ").strip().lower()
    ditemukan = False

    for id_produk, data in produk.items():
        if data["kategori"].lower() == kategori:
            print(id_produk, "-", data["nama"], "- Rp", data["harga"])
            ditemukan = True

    if not ditemukan:
        print("Produk dengan kategori tersebut tidak ditemukan.")


# Mengubah data produk
def ubah_produk():
    print("\n========== UBAH PRODUK ==========")

    lihat_produk()
    id_produk = input_id("Masukkan ID produk yang ingin diubah: ")

    if id_produk not in produk:
        print("Produk tidak ditemukan!")
        return

    print("\n1. Ubah nama")
    print("2. Ubah harga")
    print("3. Ubah stok")
    print("4. Ubah kategori")

    pilihan = input("Pilih data yang ingin diubah: ").strip()

    if pilihan == "1":
        produk[id_produk]["nama"] = input_nama("Masukkan nama baru: ")
        print("Nama produk berhasil diubah!")

    elif pilihan == "2":
        produk[id_produk]["harga"] = input_angka("Masukkan harga baru: ", 1)
        print("Harga produk berhasil diubah!")

    elif pilihan == "3":
        produk[id_produk]["stok"] = input_angka("Masukkan stok baru: ", 0)
        print("Stok produk berhasil diubah!")

    elif pilihan == "4":
        produk[id_produk]["kategori"] = input_nama("Masukkan kategori baru: ")
        print("Kategori produk berhasil diubah!")

    else:
        print("Pilihan tidak tersedia!")


# Menghapus produk
def hapus_produk():
    print("\n========== HAPUS PRODUK ==========")

    lihat_produk()
    id_produk = input_id("Masukkan ID produk yang ingin dihapus: ")

    if id_produk not in produk:
        print("Produk tidak ditemukan!")
        return

    # Memastikan produk tidak sedang berada di keranjang pembeli
    for isi_keranjang in keranjang.values():
        for item in isi_keranjang:
            if item[0] == id_produk:
                print("Produk sedang berada di keranjang pembeli!")
                return

    konfirmasi = input("Yakin ingin menghapus produk? (ya/tidak): ").strip().lower()

    if konfirmasi == "ya":
        del produk[id_produk]
        print("Produk berhasil dihapus!")
    else:
        print("Penghapusan dibatalkan.")


# Menu utama penjual
def menu_penjual():
    while True:
        print("\n========== MENU PENJUAL ==========")
        print("1. Lihat produk")
        print("2. Tambah produk")
        print("3. Cari kategori")
        print("4. Ubah produk")
        print("5. Hapus produk")
        print("6. Logout")

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            lihat_produk()
        elif pilihan == "2":
            tambah_produk()
        elif pilihan == "3":
            cari_kategori()
        elif pilihan == "4":
            ubah_produk()
        elif pilihan == "5":
            hapus_produk()
        elif pilihan == "6":
            print("Logout penjual berhasil!")
            break
        else:
            print("Pilihan tidak tersedia!")


# ==========================================================
# FASE 6 - FITUR PEMBELI
# ==========================================================

# Menambahkan produk ke keranjang
def tambah_keranjang(username):
    print("\n========== TAMBAH KE KERANJANG ==========")

    lihat_produk()
    id_produk = input_id("Masukkan ID produk: ")

    if id_produk not in produk:
        print("Produk tidak ditemukan!")
        return

    jumlah = input_angka("Masukkan jumlah pembelian: ", 1)

    # Menghitung jumlah produk yang sudah ada di keranjang
    jumlah_sebelumnya = 0

    for item in keranjang[username]:
        if item[0] == id_produk:
            jumlah_sebelumnya += item[1]

    # Memeriksa ketersediaan stok
    if jumlah + jumlah_sebelumnya > produk[id_produk]["stok"]:
        print("Stok produk tidak mencukupi!")
        return

    # Menyimpan ID produk dan jumlah dalam Tuple
    item_baru = (id_produk, jumlah)
    keranjang[username].append(item_baru)

    print("Produk berhasil dimasukkan ke keranjang!")


# Menampilkan isi keranjang
def lihat_keranjang(username):
    print("\n========== KERANJANG BELANJA ==========")

    if len(keranjang[username]) == 0:
        print("Keranjang masih kosong.")
        return

    total = 0

    for item in keranjang[username]:
        id_produk = item[0]
        jumlah = item[1]

        if id_produk not in produk:
            continue

        nama = produk[id_produk]["nama"]
        harga = produk[id_produk]["harga"]
        subtotal = harga * jumlah

        print(nama, "|", jumlah, "x Rp", harga, "= Rp", subtotal)

        total += subtotal

    print("--------------------------------")
    print("Total belanja: Rp", total)


# Melakukan checkout
def checkout(username):
    global nomor_pesanan

    print("\n========== CHECKOUT ==========")

    if len(keranjang[username]) == 0:
        print("Keranjang masih kosong!")
        return

    total_belanja = 0
    daftar_item = []

    # Memeriksa ulang stok sebelum checkout
    for item in keranjang[username]:
        id_produk = item[0]
        jumlah = item[1]

        if id_produk not in produk:
            print("Ada produk yang sudah tidak tersedia!")
            return

        if jumlah > produk[id_produk]["stok"]:
            print("Stok", produk[id_produk]["nama"], "tidak mencukupi!")
            return

        harga = produk[id_produk]["harga"]
        subtotal = harga * jumlah

        total_belanja += subtotal

        # Menyimpan salinan data produk saat pesanan dibuat
        daftar_item.append({
            "id_produk": id_produk,
            "nama": produk[id_produk]["nama"],
            "harga": harga,
            "jumlah": jumlah,
            "subtotal": subtotal
        })

    total_pembayaran = total_belanja + ongkir

    print("Total belanja :", total_belanja)
    print("Ongkir        :", ongkir)
    print("Total bayar   :", total_pembayaran)

    konfirmasi = input("Lanjutkan checkout? (ya/tidak): ").strip().lower()

    if konfirmasi != "ya":
        print("Checkout dibatalkan.")
        return

    # Membuat ID pesanan
    id_pesanan = "P" + str(nomor_pesanan).zfill(4)

    # Menyimpan pesanan ke Dictionary
    pesanan[id_pesanan] = {
        "username": username,
        "nama_pembeli": akun_pembeli[username]["nama"],
        "items": daftar_item,
        "total_belanja": total_belanja,
        "ongkir": ongkir,
        "total_pembayaran": total_pembayaran,
        "status": "Menunggu Driver"
    }

    # Mengurangi stok setelah checkout berhasil
    for item in keranjang[username]:
        id_produk = item[0]
        jumlah = item[1]
        produk[id_produk]["stok"] -= jumlah

    nomor_pesanan += 1
    keranjang[username].clear()

    print("Checkout berhasil!")
    print("ID Pesanan:", id_pesanan)


# Menampilkan riwayat pesanan milik pembeli
def riwayat_pembeli(username):
    print("\n========== RIWAYAT PESANAN ==========")

    ditemukan = False

    for id_pesanan, data in pesanan.items():
        if data["username"].lower() == username.lower():
            ditemukan = True

            print("--------------------------------")
            print("ID Pesanan :", id_pesanan)
            print("Total      : Rp", data["total_pembayaran"])
            print("Status     :", data["status"])

            print("Daftar barang:")

            for item in data["items"]:
                print("-", item["nama"], "x", item["jumlah"])

    if not ditemukan:
        print("Kamu belum memiliki riwayat pesanan.")


# Menu utama pembeli
def menu_pembeli(username):
    while True:
        print("\n========== MENU PEMBELI ==========")
        print("1. Lihat produk")
        print("2. Cari kategori")
        print("3. Tambah ke keranjang")
        print("4. Lihat keranjang")
        print("5. Checkout")
        print("6. Riwayat pesanan")
        print("7. Logout")

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            lihat_produk()
        elif pilihan == "2":
            cari_kategori()
        elif pilihan == "3":
            tambah_keranjang(username)
        elif pilihan == "4":
            lihat_keranjang(username)
        elif pilihan == "5":
            checkout(username)
        elif pilihan == "6":
            riwayat_pembeli(username)
        elif pilihan == "7":
            print("Logout pembeli berhasil!")
            break
        else:
            print("Pilihan tidak tersedia!")


# ==========================================================
# FASE 7 - FITUR DRIVER
# ==========================================================

# Menampilkan seluruh pesanan
def riwayat_driver():
    print("\n========== DAFTAR PESANAN ==========")

    if len(pesanan) == 0:
        print("Belum ada pesanan.")
        return

    for id_pesanan, data in pesanan.items():
        print("--------------------------------")
        print("ID Pesanan :", id_pesanan)
        print("Pembeli    :", data["nama_pembeli"])
        print("Total      : Rp", data["total_pembayaran"])
        print("Status     :", data["status"])


# Mengubah status pesanan
def update_status():
    print("\n========== UPDATE STATUS PESANAN ==========")

    riwayat_driver()

    id_pesanan = input_id("Masukkan ID pesanan: ")

    if id_pesanan not in pesanan:
        print("Pesanan tidak ditemukan!")
        return

    status_sekarang = pesanan[id_pesanan]["status"]

    # Menentukan status berikutnya berdasarkan status saat ini
    if status_sekarang == "Menunggu Driver":
        status_baru = "Diproses"

    elif status_sekarang == "Diproses":
        status_baru = "Sedang Diantar"

    elif status_sekarang == "Sedang Diantar":
        status_baru = "Selesai"

    else:
        print("Pesanan sudah selesai!")
        return

    pesanan[id_pesanan]["status"] = status_baru

    print("Status pesanan berhasil diperbarui!")
    print("Status terbaru:", status_baru)


# Menu utama driver
def menu_driver():
    while True:
        print("\n========== MENU DRIVER ==========")
        print("1. Lihat daftar pesanan")
        print("2. Update status pesanan")
        print("3. Logout")

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            riwayat_driver()
        elif pilihan == "2":
            update_status()
        elif pilihan == "3":
            print("Logout driver berhasil!")
            break
        else:
            print("Pilihan tidak tersedia!")


# ==========================================================
# FASE 8 - PROGRAM UTAMA
# ==========================================================

def main():
    while True:
        # Memanggil fungsi login
        lanjut = login()

        # Menghentikan program jika pengguna memilih keluar
        if lanjut == False:
            break


# ==========================================================
# FASE 9 - MENJALANKAN PROGRAM
# ==========================================================

main()