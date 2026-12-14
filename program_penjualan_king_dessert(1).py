import json
import os

NAMA_FILE = "data_dessert.json"

# Data awal berisi 20 contoh produk. Silakan sesuaikan dengan produk UMKM.
produk = [
    {"kode": "D001", "nama": "King Dessert Cokelat", "harga": 15000, "stok": 20},
    {"kode": "D002", "nama": "King Dessert Tiramisu", "harga": 18000, "stok": 15},
    {"kode": "D003", "nama": "King Dessert Oreo", "harga": 16000, "stok": 18},
    {"kode": "D004", "nama": "King Dessert Matcha", "harga": 18000, "stok": 12},
    {"kode": "D005", "nama": "King Dessert Red Velvet", "harga": 17000, "stok": 14},
    {"kode": "D006", "nama": "King Dessert Strawberry", "harga": 15000, "stok": 16},
    {"kode": "D007", "nama": "King Dessert Mangga", "harga": 15000, "stok": 13},
    {"kode": "D008", "nama": "King Dessert Keju", "harga": 16000, "stok": 17},
    {"kode": "D009", "nama": "King Dessert Milo", "harga": 15000, "stok": 20},
    {"kode": "D010", "nama": "King Dessert Vanilla", "harga": 14000, "stok": 10},
    {"kode": "D011", "nama": "Dessert Box Cokelat", "harga": 22000, "stok": 10},
    {"kode": "D012", "nama": "Dessert Box Tiramisu", "harga": 23000, "stok": 9},
    {"kode": "D013", "nama": "Dessert Box Oreo", "harga": 22000, "stok": 11},
    {"kode": "D014", "nama": "Dessert Box Matcha", "harga": 24000, "stok": 8},
    {"kode": "D015", "nama": "Puding Cokelat", "harga": 10000, "stok": 20},
    {"kode": "D016", "nama": "Puding Mangga", "harga": 10000, "stok": 18},
    {"kode": "D017", "nama": "Puding Strawberry", "harga": 10000, "stok": 16},
    {"kode": "D018", "nama": "Salad Buah Small", "harga": 12000, "stok": 15},
    {"kode": "D019", "nama": "Salad Buah Medium", "harga": 18000, "stok": 12},
    {"kode": "D020", "nama": "Salad Buah Large", "harga": 25000, "stok": 8}
]
transaksi = []


def simpan_data():
    """Menyimpan daftar produk dan transaksi ke file JSON."""
    data = {"produk": produk, "transaksi": transaksi}
    with open(NAMA_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


def muat_data():
    """Memuat data yang pernah disimpan. Jika belum ada, gunakan data contoh."""
    global produk, transaksi
    if os.path.exists(NAMA_FILE):
        try:
            with open(NAMA_FILE, "r", encoding="utf-8") as file:
                data = json.load(file)
            produk = data.get("produk", produk)
            transaksi = data.get("transaksi", [])
        except (json.JSONDecodeError, OSError):
            print("File data tidak dapat dibaca. Program memakai data awal.")


def input_angka(pesan, minimum=0):
    """Meminta input angka bulat dan mengulang jika input tidak valid."""
    while True:
        try:
            nilai = int(input(pesan))
            if nilai < minimum:
                print("Input tidak boleh kurang dari", minimum)
            else:
                return nilai
        except ValueError:
            print("Input harus berupa angka bulat.")


def cari_produk(kata_kunci):
    """Mencari produk berdasarkan kode atau nama."""
    kata_kunci = kata_kunci.strip().lower()
    hasil = []
    for item in produk:
        if kata_kunci in item["kode"].lower() or kata_kunci in item["nama"].lower():
            hasil.append(item)
    return hasil


def tampilkan_produk():
    print("\n========== DAFTAR PRODUK DESSERT ==========")
    if not produk:
        print("Belum ada data produk.")
        return

    print("{:<8} {:<28} {:>12} {:>8}".format(
        "Kode", "Nama Produk", "Harga", "Stok"
    ))
    print("-" * 60)
    for item in produk:
        print("{:<8} {:<28} {:>12,} {:>8}".format(
            item["kode"], item["nama"][:28], item["harga"], item["stok"]
        ))


def tambah_produk():
    print("\n========== TAMBAH PRODUK ==========")
    kode = input("Masukkan kode produk: ").strip().upper()
    if not kode:
        print("Kode produk tidak boleh kosong.")
        return
    if any(item["kode"].upper() == kode for item in produk):
        print("Kode produk sudah digunakan.")
        return

    nama = input("Masukkan nama produk: ").strip()
    if not nama:
        print("Nama produk tidak boleh kosong.")
        return

    harga = input_angka("Masukkan harga produk (Rp): ", 1)
    stok = input_angka("Masukkan jumlah stok: ", 0)

    produk.append({
        "kode": kode,
        "nama": nama,
        "harga": harga,
        "stok": stok
    })
    simpan_data()
    print("Produk berhasil ditambahkan.")


def cari_dan_tampilkan():
    print("\n========== CARI PRODUK ==========")
    kata_kunci = input("Masukkan nama atau kode produk: ")
    hasil = cari_produk(kata_kunci)

    if not hasil:
        print("Produk tidak ditemukan.")
    else:
        print("{:<8} {:<28} {:>12} {:>8}".format(
            "Kode", "Nama Produk", "Harga", "Stok"
        ))
        for item in hasil:
            print("{:<8} {:<28} {:>12,} {:>8}".format(
                item["kode"], item["nama"][:28], item["harga"], item["stok"]
            ))


def ubah_produk():
    print("\n========== UBAH DATA PRODUK ==========")
    kode = input("Masukkan kode produk yang akan diubah: ").strip().upper()
    hasil = cari_produk(kode)

    if not hasil or hasil[0]["kode"].upper() != kode:
        print("Produk dengan kode tersebut tidak ditemukan.")
        return

    item = hasil[0]
    print("Produk:", item["nama"])
    print("1. Ubah nama")
    print("2. Ubah harga")
    print("3. Ubah stok")
    pilihan = input("Pilih data yang ingin diubah: ").strip()

    if pilihan == "1":
        nama_baru = input("Nama baru: ").strip()
        if nama_baru:
            item["nama"] = nama_baru
        else:
            print("Nama tidak boleh kosong.")
            return
    elif pilihan == "2":
        item["harga"] = input_angka("Harga baru (Rp): ", 1)
    elif pilihan == "3":
        item["stok"] = input_angka("Stok baru: ", 0)
    else:
        print("Pilihan tidak tersedia.")
        return

    simpan_data()
    print("Data produk berhasil diubah.")


def hapus_produk():
    print("\n========== HAPUS PRODUK ==========")
    kode = input("Masukkan kode produk yang akan dihapus: ").strip().upper()
    item = next((p for p in produk if p["kode"].upper() == kode), None)

    if item is None:
        print("Produk tidak ditemukan.")
        return

    konfirmasi = input("Hapus " + item["nama"] + "? (y/n): ").strip().lower()
    if konfirmasi == "y":
        produk.remove(item)
        simpan_data()
        print("Produk berhasil dihapus.")
    else:
        print("Penghapusan dibatalkan.")


def transaksi_penjualan():
    print("\n========== TRANSAKSI PENJUALAN ==========")
    if not produk:
        print("Belum ada produk yang dapat dijual.")
        return

    keranjang = []
    while True:
        tampilkan_produk()
        kode = input("\nMasukkan kode produk (atau ketik SELESAI): ").strip().upper()

        if kode == "SELESAI":
            break

        item = next((p for p in produk if p["kode"].upper() == kode), None)
        if item is None:
            print("Kode produk tidak ditemukan.")
            continue

        jumlah = input_angka("Jumlah yang dibeli: ", 1)
        jumlah_di_keranjang = sum(
            baris["jumlah"] for baris in keranjang
            if baris["kode"] == kode
        )
        sisa_stok = item["stok"] - jumlah_di_keranjang

        if jumlah > sisa_stok:
            print("Stok tidak mencukupi. Stok yang tersedia:", sisa_stok)
            continue

        baris_ada = next(
            (baris for baris in keranjang if baris["kode"] == kode), None
        )
        if baris_ada:
            baris_ada["jumlah"] += jumlah
            baris_ada["subtotal"] = baris_ada["jumlah"] * item["harga"]
        else:
            keranjang.append({
                "kode": item["kode"],
                "nama": item["nama"],
                "harga": item["harga"],
                "jumlah": jumlah,
                "subtotal": item["harga"] * jumlah
            })

        print("Produk masuk ke keranjang.")

        lagi = input("Tambah produk lain? (y/n): ").strip().lower()
        if lagi != "y":
            break

    if not keranjang:
        print("Transaksi dibatalkan karena keranjang kosong.")
        return

    total = sum(baris["subtotal"] for baris in keranjang)
    print("\n========== RINCIAN BELANJA ==========")
    for baris in keranjang:
        print("{} x {} = Rp{:,.0f}".format(
            baris["jumlah"], baris["nama"], baris["subtotal"]
        ))
    print("Total pembayaran: Rp{:,.0f}".format(total))

    pembayaran = input_angka("Uang pembayaran (Rp): ", 0)
    if pembayaran < total:
        print("Pembayaran kurang. Transaksi dibatalkan; stok tidak berubah.")
        return

    kembalian = pembayaran - total

    # Stok dikurangi hanya setelah pembayaran mencukupi.
    for baris in keranjang:
        item = next(p for p in produk if p["kode"] == baris["kode"])
        item["stok"] -= baris["jumlah"]

    nomor = len(transaksi) + 1
    transaksi.append({
        "nomor": nomor,
        "rincian": keranjang,
        "total": total,
        "pembayaran": pembayaran,
        "kembalian": kembalian
    })
    simpan_data()

    print("\nTransaksi berhasil!")
    print("Total      : Rp{:,.0f}".format(total))
    print("Pembayaran : Rp{:,.0f}".format(pembayaran))
    print("Kembalian  : Rp{:,.0f}".format(kembalian))
    print("Stok produk telah diperbarui.")


def rekap_penjualan():
    print("\n========== REKAP PENJUALAN ==========")
    if not transaksi:
        print("Belum ada transaksi penjualan.")
        return

    total_pendapatan = sum(t["total"] for t in transaksi)
    jumlah_transaksi = len(transaksi)
    jumlah_produk_terjual = {}

    for t in transaksi:
        for baris in t["rincian"]:
            nama = baris["nama"]
            jumlah_produk_terjual[nama] = (
                jumlah_produk_terjual.get(nama, 0) + baris["jumlah"]
            )

    print("Jumlah transaksi :", jumlah_transaksi)
    print("Total pendapatan : Rp{:,.0f}".format(total_pendapatan))
    print("\nJumlah produk terjual:")
    for nama, jumlah in jumlah_produk_terjual.items():
        print("- {}: {} buah".format(nama, jumlah))


def menu_utama():
    muat_data()

    while True:
        print("\n==============================================")
        print(" SISTEM INFORMASI PENJUALAN KING DESSERT")
        print("==============================================")
        print("1. Tambah produk")
        print("2. Tampilkan daftar produk dan stok")
        print("3. Cari produk")
        print("4. Ubah data produk")
        print("5. Hapus produk")
        print("6. Transaksi penjualan")
        print("7. Rekap penjualan dan pendapatan")
        print("0. Keluar")
        print("----------------------------------------------")

        pilihan = input("Masukkan pilihan menu: ").strip()

        if pilihan == "1":
            tambah_produk()
        elif pilihan == "2":
            tampilkan_produk()
        elif pilihan == "3":
            cari_dan_tampilkan()
        elif pilihan == "4":
            ubah_produk()
        elif pilihan == "5":
            hapus_produk()
        elif pilihan == "6":
            transaksi_penjualan()
        elif pilihan == "7":
            rekap_penjualan()
        elif pilihan == "0":
            simpan_data()
            print("Terima kasih. Program selesai.")
            break
        else:
            print("Pilihan tidak valid. Silakan pilih menu 0 sampai 7.")


if __name__ == "__main__":
    menu_utama()
