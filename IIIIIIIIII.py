from INDEX import load_db


def BARSRT():
    while True:
        print("\n=== APA KAMU AKAN MEMINUMNYA? ===")
        print("1. MINUM")
        print("2. KEMBALIKAN KE BARTENDER")
        print("3. TINGGALKAN DAN KELUAR")
        pil = input("Pilih: ")
        
        if pil == "1":
            print("KAMU SEKARANG BERADA DI RUMAH SAKIT DALAM KEADAAN KOMA SELAMA 1 BULAN")
            break
        elif pil == "2":
            print("KAMU MENGEMBALIKANNYA KE BARTENDER")
            BARRA()
        elif pil == "3":
            print("KAMU MENINNGGALKAN MINUMANNYA DAN PERGI KALUAR")
            INNER()
            break
        else:
            print("NGUWAWOR CIKK")
            
def BARWINE():
    while True:
        print("\n=== APA KAMU AKAN MEMINUMNYA? ===")
        print("1. MINUM")
        print("2. KEMBALIKAN KE BARTENDER")
        print("3. TINGGALKAN DAN KELUAR")
        pil = input("Pilih: ")
        
        if pil == "1":
            print("KAMU TERBANGUN DI PAGI HARI DAN BERADA DI LUAR SALTY SPITOON KARENA DITENDANG KELUAR OLEH PENJAGA ")
            break
        elif pil == "2":
            print("KAMU MENGEMBALIKANNYA KE BARTENDER")
            BARRA()
        elif pil == "3":
            print("KAMU MENINNGGALKAN MINUMANNYA DAN PERGI KALUAR")
            INNER()
            break
        else:
            print("NGUWAWOR CIKK")

def BARSUSU():
    while True:
        print("\n=== APA KAMU AKAN MEMINUMNYA? ===")
        print("1. MINUM")
        print("2. KEMBALIKAN KE BARTENDER")
        print("3. TINGGALKAN DAN KELUAR")
        pil = input("Pilih: ")
        
        if pil == "1":
            print("KAMU MEMINUMNYA DAN KEMUDIAN MERASA MUAL")
            BARRA()
        elif pil == "2":
            print("KAMU MENGEMBALIKANNYA KE BARTENDER")
            BARRA()
        elif pil == "3":
            print("KAMU MENINNGGALKAN MINUMANNYA DAN PERGI KALUAR")
            INNER()
            break
        else:
            print("NGUWAWOR CIKK")
            
def BARSICTA():
    while True:
        print("\n=== APA KAMU AKAN MEMINUMNYA? ===")
        print("1. MINUM")
        print("2. KEMBALIKAN KE BARTENDER")
        print("3. TINGGALKAN DAN KELUAR")
        pil = input("Pilih: ")
        
        if pil == "1":
            print("KAMU MEMINUMNYA DAN LANGSUNG MENGHABISKANNYA KARENA RASANYA ENAKK")
            BARRA()
        elif pil == "2":
            print("KAMU MENGEMBALIKANNYA KE BARTENDER")
            BARRA()
        elif pil == "3":
            print("KAMU MENINNGGALKAN MINUMANNYA DAN PERGI KALUAR")
            INNER()
            break
        else:
            print("NGUWAWOR CIKK")
        
        
#===========================================================================================================================
def BARR():
    while True:
        print("\n=== SELAMAT DATANG DI BAR TUAN, ANDA INGIN MINUM APA? ===")
        print("1. SEBOTOL RACUN TIKUS")
        print("2. WINE 3 LITER")
        print("3. SUSU, 2 PERSEN")
        print("4. SPECIAL ICE CHOCOLATE TOK ABA")
        print("5. KELUAR")
        pil = input("Pilih: ")
        
        if pil == "1":
            print("SEBOTOL RACUN TIKUS SIAPP, SELAMAT MENIKMATI TUAN")
            BARSRT()
        elif pil == "2":
            print("SILAHKAN WINE NYA, SELAMAT MENIKAMTI")
            BARWINE()
        elif pil == "3":
            print("APA KAU YAKIN KAU BISA MENGATASINYA?")
            BARSUSU()
        elif pil == "4":
            print("SPECIAL ICE CHOCOLATE TOK ABA SIAPP!!")
            BARSICTA()
        elif pil == "5":
            print("KAMU PUN KELUAR DARI BAR")
            INNER()
            break
        else:
            print("NGUWAWOR CIKK")
            
            
def BARRA():
    while True:
        print("\n=== BAIKLAH TUAN, SEKARANG ANDA MAU MINUM APA? ===")
        print("1. SEBOTOL RACUN TIKUS")
        print("2. WINE 3 LITER")
        print("3. SUSU, 2 PERSEN")
        print("4. SPECIAL ICE CHOCOLATE TOK ABA")
        print("5. KELUAR")
        pil = input("Pilih: ")
        
        if pil == "1":
            print("SEBOTOL RACUN TIKUS SIAPP, SELAMAT MENIKMATI TUAN")
            BARSRT()
        elif pil == "2":
            print("SILAHKAN WINE NYA, SELAMAT MENIKAMTI")
            BARWINE()
        elif pil == "3":
            print("APA KAU YAKIN KAU BISA MENGATASINYA?")
            BARSUSU()
        elif pil == "4":
            print("SPECIAL ICE CHOCOLATE TOK ABA SIAPP!!")
            BARSICTA
        elif pil == "5":
            print("KAMU PUN KELUAR DARI BAR")
            INNER()
            break
        else:
            print("NGUWAWOR CIKK")
        

#============================================================================================================================
def INNER():
    while True:
        print("\n=== HALO TUAN, ANDA INGIN PERGI KEMANA? ===")
        print("1. BAR")
        print("2. CLUB")
        print("3. GYM")
        print("4. Kembali Pulang")
        pil = input("Pilih: ")
        
        
        if pil == "1":
            print("SILAHKAN LEWAT SINI TUAN")
            BARR()
        elif pil == "2":
            print("SELAMAT DATANG DI CLUB, SELAMAT MENIKMATI?")
        elif pil == "3":
            print("SELAMAT DATANG DI GYM, SELAMAT BEROLAHRAGA")
        elif pil == "4":
            print("TERIMA KASIH SUDAH BERKUNJUNG TUAN, HATI HATI DI JALAN")
            break
        else:
            print("NGUWAWOR CIKK")




#==============================================================================================================================
def main():
    db = load_db()

while True:
        print("\n== SELAMAT DATANG DI SALTY SPITOON, SEBERAPA TANGGUH DIRIMU? ==")
        print("1. SANGAT LEMAH")
        print("2. LEMAH")
        print("3. RATA RATA")
        print("4. KUAT")
        print("5. SANGAT KUAT")

        pil = input("Pilih menu: ")
        
        if pil == "1":
            print("PERGI DARI SINI BAYI!!")
            break
        elif pil == "2":
            print("KAU TIDAK CUKUP TANGGUH NAK, PERGI DARI SINI!!")
            break
        elif pil == "3":
            print("LUMAYAN, TAPI KAU TETAP TIDAK BOLEH MASUKK!!")
            break
        elif pil == "4":
            print("ANDA CUKUP TANGGUH, SILAHKAN MASUK")
            INNER()
        elif pil == "5":
            print("MAAF MENNGANGGU ANDA TUAN, SILAHKAN MASUK")
            INNER()
        else:
            print("ANOMALI NJIRR")
        break
            
if __name__ == "__main__":
    main()
