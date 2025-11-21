import json
import os

DB_FILE = "database_umkm.json"

# ======================================================
# Fungsi untuk load & save database
# ======================================================

def load_db():
    if not os.path.exists(DB_FILE):
        return {"pemasukan": [], "pengeluaran": [], "stok": {}}

    try:
        with open(DB_FILE, "r") as f:
            return json.load(f)
    except:
        return {"pemasukan": [], "pengeluaran": [], "stok": {}}


def save_db(db):
    with open(DB_FILE, "w") as f:
        json.dump(db, f, indent=4)


# ======================================================
# Fitur Pencatatan
# ======================================================

def catat_pemasukan(db):
    print("\n=== Catat Pemasukan ===")
    tanggal = input("Tanggal (dd-mm-yyyy): ")
    ket = input("Keterangan: ")
    jumlah = int(input("Jumlah pemasukan: "))

    db["pemasukan"].append({
        "tanggal": tanggal,
        "ket": ket,
        "jumlah": jumlah
    })

    save_db(db)
    print("✔ Pemasukan berhasil dicatat!")


def catat_pengeluaran(db):
    print("\n=== Catat Pengeluaran ===")
    tanggal = input("Tanggal (dd-mm-yyyy): ")
    ket = input("Keterangan: ")
    jumlah = int(input("Jumlah pengeluaran: "))

    db["pengeluaran"].append({
        "tanggal": tanggal,
        "ket": ket,
        "jumlah": jumlah
    })

    save_db(db)
    print("✔ Pengeluaran berhasil dicatat!")


# ======================================================
# Fitur Hitungan Keuangan
# ======================================================

def hitung_modal(db):
    total = sum(item["jumlah"] for item in db["pengeluaran"])
    print(f"\nTotal Modal: Rp {total}")
    return total


def hitung_keuntungan(db):
    total_in = sum(item["jumlah"] for item in db["pemasukan"])
    total_out = sum(item["jumlah"] for item in db["pengeluaran"])
    profit = total_in - total_out

    print(f"\nTotal Keuntungan: Rp {profit}")
    return profit


def hitung_margin(db):
    modal = hitung_modal(db)
    if modal == 0:
        print("\nMargin tidak dapat dihitung (modal 0).")
        return

    profit = hitung_keuntungan(db)
    margin = (profit / modal) * 100

    print(f"Margin Keuntungan: {margin:.2f}%")
    return margin


# ======================================================
# Stok Barang
# ======================================================

def menu_stok(db):
    while True:
        print("\n=== Manajemen Stok Barang ===")
        print("1. Tambah Stok")
        print("2. Kurangi Stok")
        print("3. Lihat Stok")
        print("4. Kembali")
        pil = input("Pilih: ")

        if pil == "1":
            tambah_stok(db)
        elif pil == "2":
            kurangi_stok(db)
        elif pil == "3":
            lihat_stok(db)
        elif pil == "4":
            break
        else:
            print("Pilihan salah!")


def tambah_stok(db):
    nama = input("Nama Barang: ")
    jumlah = int(input("Jumlah ditambah: "))

    db["stok"][nama] = db["stok"].get(nama, 0) + jumlah
    save_db(db)

    print("✔ Stok berhasil ditambahkan!")


def kurangi_stok(db):
    nama = input("Nama Barang: ")

    if nama not in db["stok"]:
        print("Barang tidak ditemukan!")
        return

    jumlah = int(input("Jumlah dikurangi: "))
    if jumlah > db["stok"][nama]:
        print("Jumlah melebihi stok!")
        return

    db["stok"][nama] -= jumlah
    save_db(db)

    print("✔ Stok berhasil dikurangi!")


def lihat_stok(db):
    print("\n=== Daftar Stok Barang ===")
    if not db["stok"]:
        print("Belum ada data stok.")
        return

    for barang, qty in db["stok"].items():
        print(f"- {barang}: {qty}")


# ======================================================
# Ringkasan Keuangan
# ======================================================

def ringkasan(db):
    print("\n===== RINGKASAN KEUANGAN =====")
    total_in = sum(item["jumlah"] for item in db["pemasukan"])
    total_out = sum(item["jumlah"] for item in db["pengeluaran"])
    profit = total_in - total_out

    print(f"Pemasukan : Rp {total_in}")
    print(f"Pengeluaran: Rp {total_out}")
    print(f"Keuntungan: Rp {profit}")


# ======================================================
# MAIN PROGRAM
# ======================================================

def main():
    db = load_db()

    while True:
        print("\n===== APLIKASI UMKM =====")
        print("1. Catat Pemasukan")
        print("2. Catat Pengeluaran")
        print("3. Hitung Modal")
        print("4. Hitung Keuntungan")
        print("5. Hitung Margin")
        print("6. Manajemen Stok")
        print("7. Lihat Ringkasan Keuangan")
        print("8. Keluar")

        pil = input("Pilih menu: ")

        if pil == "1":
            catat_pemasukan(db)
        elif pil == "2":
            catat_pengeluaran(db)
        elif pil == "3":
            hitung_modal(db)
        elif pil == "4":
            hitung_keuntungan(db)
        elif pil == "5":
            hitung_margin(db)
        elif pil == "6":
            menu_stok(db)
        elif pil == "7":
            ringkasan(db)
        elif pil == "8":
            print("Terima kasih telah menggunakan aplikasi!")
            break
        else:
            print("Pilihan tidak valid!")


if __name__ == "__main__":
    main()