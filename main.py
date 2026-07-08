import csv
import subprocess
import pandas as pd
import os

# File paths
USER_DATA_FILE = 'user_data.csv' # Mendefinisikan data csv 
ORDER_DATA_FILE = 'order_data.csv' # Mendefinisikan data csv
TOPUP_DATA_FILE = 'topup_data.csv' # Mendefinisikan data csv
STRUK_DATA_FILE = 'struk.csv' # Mendefinisikan data csv



#============================================================ Adrian ========================================================================
# Function untuk membersihkan Terminal
def clear():
    subprocess.run("cls", shell=True) 

feedback = ""

# Function Header
def header():
    global feedback
    clear()
    print ("=" * 67)
    print (" _   ___   _____  ___  _________ _____   _____  ___   _   _   ___   ")
    print ("| \ | \ \ / / _ \ |  \/  || ___ \  ___| /  ___|/ _ \ | \ | | / _ \  ")
    print ("|  \| |\ V / /_\ \| .  . || |_/ / |__   \ `--./ /_\ \|  \| |/ /_\ \ ")
    print ("| . ` | \ /|  _  || |\/| ||  __/|  __|   `--. \  _  || . ` ||  _  | ")
    print ("| |\  | | || | | || |  | || |   | |___  /\__/ / | | || |\  || | | | ")
    print ("\_| \_/ \_/\_| |_/\_|  |_/\_|   \____/  \____/\_| |_/\_| \_/\_| |_/ ")
    display_feedback(feedback)


# Fucntion Feedback
def display_feedback(feedback):
    print("=" * 67)
    if feedback:
        print(feedback)
    else: 
        print(" ")  # Jika feedback kosong, tampilkan spasi
    print("=" * 67)


# Fungsi untuk menginisialisasi file CSV yang dibutuhkan
def initialize_files():
    # Iterasi melalui daftar file yang akan dibuat
    for file in [USER_DATA_FILE, ORDER_DATA_FILE, TOPUP_DATA_FILE]:
        try:
            # Membuka file dalam mode 'x' untuk membuat file jika belum ada
            with open(file, 'x') as f:
                if file == USER_DATA_FILE:
                    # Jika file adalah USER_DATA_FILE, tambahkan header kolom
                    f.write("username,password,saldo\n")
                    # Menambahkan user admin default dengan saldo awal 0
                    f.write("admin,admin,0\n")
                elif file == ORDER_DATA_FILE:
                    # Jika file adalah ORDER_DATA_FILE, tambahkan header kolom
                    f.write("username,nama_pengirim,alamat_pengirim,nama_penerima,alamat_penerima,jenis_barang,biaya,status_bayar,status_pengiriman\n")
                elif file == TOPUP_DATA_FILE:
                    # Jika file adalah TOPUP_DATA_FILE, tambahkan header kolom
                    f.write("username,nominal,metode,status\n")
        except FileExistsError:
            # Jika file sudah ada, lanjutkan ke file berikutnya
            continue


# Fungsi untuk melakukan registrasi pengguna baru
def register():
    global feedback
    clear()
    header()
    print("[Registrasi Pengguna Baru]")

    # Meminta input username
    while True:
        username = input("Masukkan username: ").strip()  # Menghapus spasi di awal dan akhir
        if not username:  # Memeriksa jika username kosong
            feedback = "Masukkan username yang valid!"
            clear()
            header()
            print("[Registrasi Pengguna Baru]")
            continue
        if " " in username:  # Memeriksa apakah username mengandung spasi
            feedback = "Username tidak boleh mengandung spasi!"
            continue
        break  # Keluar dari loop jika username valid

    # Meminta input password
    password = input("Masukkan password: ")

    # Cek apakah username sudah terdaftar
    with open(USER_DATA_FILE, 'r') as f:
        reader = csv.DictReader(f)
        if any(row['username'] == username for row in reader):
            feedback = "Username sudah terdaftar!"
            return

    # Menyimpan data pengguna baru
    with open(USER_DATA_FILE, 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([username, password, 0])

    feedback = "Registrasi berhasil!"
    print(feedback)



# Fungsi untuk melakukan proses login
def login():
    global feedback
    clear()
    header()
    print("[Login]")
    username = input("Masukkan username: ")
    password = input("Masukkan password: ")

    with open(USER_DATA_FILE, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row['username'] == username and row['password'] == password:
                feedback = "Login Berhasil"
                if username == "admin":
                    admin_menu()
                else:
                    customer_menu(username)
                return
    feedback = "Username atau password salah!"
    print(feedback)
    # Menampilkan menu login lagi jika gagal login
    return login()


# Fungsi untuk menampilkan menu pelanggan
def customer_menu(username):
    clear()
    header()
    global feedback
    while True:
        if username is None:
            break  # Keluar dari menu jika username None (setelah hapus profil)
        print(f"[Customer Menu] \nLogged in as: {username}")
        with open(USER_DATA_FILE, 'r') as f:
            users = list(csv.DictReader(f))
        saldo = next((float(user['saldo']) for user in users if user['username'] == username), 0)
        print(f"Saldo Anda: Rp {saldo:.2f}")
        print("1. Edit Profile")
        print("2. Top Up")
        print("3. Order")
        print("4. Status Pembayaran")
        print("5. Status Pengiriman")
        print("6. Riwayat Struk")
        print("7. Logout")
        choice = input("Pilih menu: ")
        if choice == '1':
            username, feedback = edit_profile(username)
        elif choice == '2':
            top_up(username)
        elif choice == '3':
            order(username)
        elif choice == '4':
            check_payment_status(username)
        elif choice == '5':
            check_shipping_status(username)
        elif choice == '6':
            lihat_riwayat_struk(username)
        elif choice == '7':
            feedback = "Terima kasih sudah menggunakan Nyampe Sana."
            break
        else:
            feedback = "Pilihan tidak valid, Pilih nomor yang tersedia!"
            clear()
            header()


# Fungsi untuk mengedit profile
def edit_profile(username):
    global feedback
    while True:
        clear()
        header()
        print("=== EDIT PROFILE ===")
        print("1. Ubah username")
        print("2. Ubah password")
        print("3. Hapus profile")
        print("4. Keluar")
        choice = input("Pilih menu (1/2/3/4): ").strip()

        if choice == "1":
            # Ubah username
            old_username = input("Masukkan username lama: ").strip()
            if old_username != username:
                feedback = "Username salah!"
            else:
                new_username = input("Masukkan username baru: ").strip()
                # Update file CSV dengan username baru
                users = []
                with open(USER_DATA_FILE, mode='r') as file:
                    reader = csv.DictReader(file)
                    for row in reader:
                        if row["username"] == old_username:
                            row["username"] = new_username
                        users.append(row)
                # Menyimpan perubahan
                with open(USER_DATA_FILE, mode='w', newline='') as file:
                    writer = csv.DictWriter(file, fieldnames=["username", "password", "saldo"])
                    writer.writeheader()
                    writer.writerows(users)
                feedback = f"Username berhasil diubah menjadi {new_username}."
                clear()
                header()
                return new_username, "Username berhasil diubah."  # Kembali dengan username baru dan pesan

        elif choice == "2":
            # Ubah password
            old_password = input("Masukkan password lama: ").strip()
            users = []
            password_correct = False
            with open(USER_DATA_FILE, mode='r') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    if row["username"] == username and row["password"] == old_password:
                        password_correct = True
                        new_password = input("Masukkan password baru: ").strip()
                        row["password"] = new_password
                    users.append(row)
            if not password_correct:
                print("Password salah!")
            else:
                with open(USER_DATA_FILE, mode='w', newline='') as file:
                    writer = csv.DictWriter(file, fieldnames=["username", "password", "saldo"])
                    writer.writeheader()
                    writer.writerows(users)
                feedback = "Password berhasil diubah."
                clear()
                header()
                return username, "Password berhasil diubah."  # Kembali ke menu edit profile, bukan menu utama

        elif choice == "3":
            # Hapus profile
            clear()
            header()
            print("[Hapus Profile]")
            input_username = input("Masukkan username: ").strip()
            input_password = input("Masukkan password: ").strip()

            # Verifikasi username dan password
            users = []
            user_found = False
            password_correct = False
            with open(USER_DATA_FILE, mode='r') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    if row["username"] == input_username:
                        user_found = True
                        if row["password"] == input_password:
                            password_correct = True
                        else:
                            feedback = "Password salah!"
                    users.append(row)

            if not user_found:
                feedback = "Username tidak ditemukan!"
            elif not password_correct:
                feedback = "Password salah!"
            else:
                # Menghapus profile jika username dan password cocok
                users = [row for row in users if row["username"] != input_username]
                with open(USER_DATA_FILE, mode='w', newline='') as file:
                    writer = csv.DictWriter(file, fieldnames=["username", "password", "saldo"])
                    writer.writeheader()
                    writer.writerows(users)
                clear()
                header()
                feedback = "Profile berhasil dihapus."
                return None, print (feedback)  # Kembali ke menu utama atau log out setelah penghapusan profil

        elif choice == "4":
            # Keluar ke menu utama
            clear()
            header()
            feedback = " "
            return username, ""  # Kembali ke menu utama tanpa perubahan status message
        else:
            feedback = "Pilihan tidak valid, Masukkan angka yang tersedia!"


# Fungsi untuk top-up saldo pengguna
def top_up(username): 
    global feedback
    clear()
    header()
    print("[Top Up]")
    try:
        nominal = int(input("Masukkan nominal top up: ")) 
    except ValueError:
        feedback = "Nominal tidak boleh kosong atau berupa huruf!"
        clear()
        header()
        return 

    if nominal < 10000:
        feedback = "Nominal Top Up minimal Rp. 10000"
        clear()
        header()
        return

    while True:  # Loop untuk validasi input metode pembayaran
        clear()
        header()
        print("[Top Up]")
        print(f"Nominal: Rp. {nominal}")
        print("Pilih metode pembayaran:")
        print("1. BCA\n2. Mandiri\n3. BRI\n4. BSI\n5. Indomaret\n6. Alfamart")
        metode_dict = {1: "BCA", 2: "Mandiri", 3: "BRI", 4: "BSI", 5: "Indomaret", 6: "Alfamart"}
        
        try:
            metode_input = int(input("Pilih metode: "))
            metode = metode_dict.get(metode_input, None)
            if metode is None:
                raise ValueError
        except ValueError:
            feedback = "Masukkan angka yang tersedia untuk metode pembayaran!"
            continue  # Ulangi input metode pembayaran
        break  # Keluar dari loop jika input valid

    # Simpan data top up ke file
    with open(TOPUP_DATA_FILE, 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([username, nominal, metode, "Menunggu Konfirmasi"])
    
    feedback = "Top up berhasil diajukan, menunggu konfirmasi admin!"
    clear()
    header()
    return


# Fungsi untuk memproses order/pesanan pengguna
def order(username):
    global feedback
    clear()
    header()
    print("[Order]")
    nama_pengirim = input("Masukkan nama pengirim: ")
    alamat_pengirim = input("Masukkan alamat pengirim: ")
    nama_penerima = input("Masukkan nama penerima: ")
    alamat_penerima = input("Masukkan alamat penerima: ")

    while True:  # Loop untuk memilih jenis barang
        clear()
        header()
        print("[Order]")
        print("Jenis Barang:")
        print("1. Dokumen\n2. Barang")
        jenis = input("Pilih jenis barang: ")

        biaya = 0
        if jenis == "1":
            jenis_barang = "Dokumen"
            try:
                jumlah = int(input("Masukkan jumlah dokumen: "))
                biaya = 5000 + ((jumlah - 10) // 10) * 2000 if jumlah > 10 else 5000
            except ValueError:
                feedback = "Jumlah dokumen harus berupa angka!"
                continue  # Kembali ke input jenis barang
            break  # Keluar dari loop jika input valid

        elif jenis == "2":
            jenis_barang = "Barang"
            try:
                nama_barang = input("Masukkan nama barang: ")
                berat = int(input("Masukkan berat (kg): "))
                jumlah_paket = int(input("Masukkan jumlah paket: "))
                biaya = 8000 + ((berat - 2) // 2) * 2000 if berat > 2 else 8000
                biaya = biaya * jumlah_paket * (2 / 3)
            except ValueError:
                feedback = "Input berat dan jumlah paket harus berupa angka!"
                continue  # Kembali ke input jenis barang
            break  # Keluar dari loop jika input valid

        else:
            feedback = "Jenis barang tidak valid! Pilih antara 1 atau 2."
            continue  # Kembali ke input jenis barang


    clear()
    header()
    print("[Order]")
    print("Pilih layanan pengiriman:")
    print("1. Express (2-3 hari)")
    print("2. Reguler (4-7 hari)")
    layanan = input("Pilih layanan: ")
    if layanan == "1":
        biaya += 10000
        layanan_pengiriman = "Express (2-3 hari)"
    elif layanan == "2":
        biaya += 7000
        layanan_pengiriman = "Reguler (4-7 hari)"
    else:
        feedback = "Layanan tidak valid!"
        clear()
        header()
        return

    # Format biaya dengan dua angka di belakang koma
    biaya = round(biaya, 2)

    clear()
    header()
    print("[Order] - Struk")
    print("=" * 67)
    print("Nama Pengirim  :", nama_pengirim)
    print("Alamat Pengirim:", alamat_pengirim)
    print("Nama Penerima  :", nama_penerima)
    print("Alamat Penerima:", alamat_penerima)
    print("Jenis Barang   :", jenis_barang)
    if jenis_barang == "Dokumen":
        print("Jumlah Dokumen :", jumlah)
    else:
        print("Nama Barang    :", nama_barang)
        print("Berat Barang   :", berat, "kg")
        print("Jumlah Paket   :", jumlah_paket)
    print("Layanan        :", layanan_pengiriman)
    print(f"Biaya Total    : Rp {biaya:,.2f}")
    print("=" * 67)
    print("1. Bayar Sekarang")
    print("2. Bayar Nanti")
    bayar_sekarang = input("Pilih opsi: ")
    status_bayar = "Sudah Dibayar" if bayar_sekarang == "1" else "Belum Dibayar"

    if bayar_sekarang == "1":
        with open(USER_DATA_FILE, 'r') as f:
            users = list(csv.DictReader(f))
        for user in users:
            if user['username'] == username:
                if float(user['saldo']) < biaya:
                    feedback = "Saldo tidak cukup!"
                    clear()
                    header()
                    return
                user['saldo'] = float(user['saldo']) - biaya
        with open(USER_DATA_FILE, 'w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=['username', 'password', 'saldo'])
            writer.writeheader()
            writer.writerows(users)

    with open(ORDER_DATA_FILE, 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([username, nama_pengirim, alamat_pengirim, nama_penerima, alamat_penerima, jenis_barang, biaya, status_bayar, "Menunggu Kurir"])
    print("Pesanan berhasil dibuat!")
    
    data_struk = [username, nama_pengirim, alamat_pengirim, nama_penerima, alamat_penerima, jenis_barang, format(biaya, '.2f'), status_bayar, "Menunggu Kurir"]
    simpan_struk(username, data_struk)
    feedback = "Pesanan berhasil dibuat dan struk telah disimpan!"
    clear()
    header()
    return


# Function untuk menyimpan struk setelah berhasil melakukan order
def simpan_struk(username, data_struk):
    # Tentukan nama file CSV tempat data struk disimpan
    STRUK_DATA_FILE = 'struk.csv'
    
    # Header CSV yang ingin ditambahkan jika file kosong
    header = ['Username', 'Nama Pengirim', 'Alamat Pengirim', 'Nama Penerima', 'Alamat Penerima', 'Jenis Barang', 'Biaya', 'Status Bayar', 'Status Pengiriman']
    
    # Cek apakah file CSV sudah ada dan kosong
    file_exists = os.path.exists(STRUK_DATA_FILE) and os.stat(STRUK_DATA_FILE).st_size > 0

    # Menulis data struk ke file CSV
    with open(STRUK_DATA_FILE, mode='a', newline='') as file:
        writer = csv.writer(file)
        
        # Jika file kosong, tulis header terlebih dahulu
        if not file_exists:
            writer.writerow(header)
        
        # Tulis data struk setelah header
        writer.writerow(data_struk)
#============================================================ Adrian ========================================================================



#============================================================ Raditya =======================================================================
# Function melihat riwayat struk
def lihat_riwayat_struk(username):
    import os
    clear()
    header()
    print("[Riwayat Struk]")

    if not os.path.exists(STRUK_DATA_FILE):
        print("File riwayat struk tidak ditemukan.")
        input("Tekan Enter untuk kembali...")
        return

    try:
        struk_df = pd.read_csv(STRUK_DATA_FILE)
        if 'username' not in struk_df.columns:
            print("Kolom username tidak ditemukan dalam file struk.")
            input("Tekan Enter untuk kembali...")
            return
    except Exception as e:
        print(f"Error membaca file: {e}")
        input("Tekan Enter untuk kembali...")
        return

    # Filter data struk berdasarkan username
    user_struk = struk_df[struk_df['username'].str.strip().str.lower() == username.lower()]
    if user_struk.empty:
        print("Tidak ada riwayat struk.")
        input("Tekan Enter untuk kembali...")
        return

    # Menampilkan data struk
    print("=" * 100)
    print(f"{'No.':<5} {'Jenis Barang':<20} {'Biaya':<15} {'Tanggal':<15}")
    print("=" * 100)
    for i, row in enumerate(user_struk.itertuples(), start=1):
        print(f"{i:<5} {row.jenis_barang:<20} {row.biaya:<15} {row.tanggal:<15}")
    print("=" * 100)

    input("Tekan Enter untuk kembali...")
    return



# Function untuk mengecek Status pengiriman
def check_shipping_status(username):
    clear()
    header()
    print("[Status Pengiriman]")

    try:
        # Membaca data pesanan dari file CSV
        df = pd.read_csv(ORDER_DATA_FILE)
        if 'username' not in df.columns:
            raise ValueError("Kolom 'username' tidak ditemukan dalam file pesanan!")
    except FileNotFoundError:
        print("File data pesanan tidak ditemukan.")
        input("Tekan Enter untuk kembali...")
        return
    except pd.errors.EmptyDataError:
        print("Tidak ada data pesanan yang tersedia.")
        input("Tekan Enter untuk kembali...")
        return
    except ValueError as e:
        print(str(e))
        input("Tekan Enter untuk kembali...")
        return

    # Filter data pesanan berdasarkan username
    user_orders = df[df['username'] == username]
    if user_orders.empty:
        print("Lakukan order terlebih dahulu.")
        input("Tekan Enter untuk kembali...")
        clear()
        header()
        return

    # Menampilkan status pengiriman untuk setiap pesanan
    print("=" * 80)
    print(f"{'No.':<5} {'Jenis Barang':<20} {'Biaya':<10} {'Status Pengiriman':<20}")
    print("=" * 80)
    for i, row in enumerate(user_orders.itertuples(), start=1):
        print(f"{i:<5} {row.jenis_barang:<20} {row.biaya:<10} {row.status_pengiriman:<20}")
    print("=" * 80)

    input("Tekan Enter untuk kembali...")
    clear()
    header()



# Function mengecek status pembayaran
def check_payment_status(username):
    global feedback
    clear()
    header()
    print("[Status Pembayaran]")

    # Baca file CSV menggunakan pandas
    try:
        df = pd.read_csv(ORDER_DATA_FILE)
    except FileNotFoundError:
        feedback = "File data pesanan tidak ditemukan!"
        clear()
        header()
        return
    except pd.errors.EmptyDataError:
        feedback = "Tidak ada pesanan!"
        clear()
        header()
        return

    # Filter pesanan berdasarkan username
    user_orders = df[df['username'] == username]
    if user_orders.empty:
        feedback = "Tidak ada pesanan untuk akun Anda!"
        clear()
        header()
        return

    # Tampilkan daftar pesanan
    print("DAFTAR PESANAN:")
    print(user_orders[['jenis_barang', 'biaya', 'status_bayar']].to_string(index=True))

    # Cek apakah semua pesanan sudah dibayar
    if (user_orders['status_bayar'] == "Sudah Dibayar").all():
        print("\nSemua pesanan Anda sudah dibayar.")
        input("Tekan Enter untuk keluar...")
        clear()
        header()
        return

    # Pilih nomor pesanan
    while True:
        try:
            choice = int(input("Pilih nomor pesanan yang ingin diproses: "))
            if choice not in user_orders.index:
                feedback = "Nomor pesanan tidak valid! Silakan coba lagi."
                clear()
                header()
                print("[Status Pembayaran]")
                print("DAFTAR PESANAN:")
                print(user_orders[['jenis_barang', 'biaya', 'status_bayar']].to_string(index=True))
                continue
            if user_orders.loc[choice, 'status_bayar'] == "Sudah Dibayar":
                feedback = "Pesanan ini sudah dibayar! Tidak dapat diproses."
                continue
            break
        except ValueError:
            feedback = "Masukan harus berupa angka. Silakan coba lagi."
    clear()
    header()
    selected_order = user_orders.loc[choice]

    # Pilihan bayar sekarang atau batalkan
    print(f"Pesanan: {selected_order['jenis_barang']}")
    print(f"Biaya: Rp {selected_order['biaya']}")
    print(f"Status Pembayaran: {selected_order['status_bayar']}")
    print("=" * 67)
    print("1. Bayar Sekarang")
    print("2. Batalkan Pesanan")
    action = input("Pilih aksi: ")

    if action == "1":  # Bayar Sekarang
        with open(USER_DATA_FILE, 'r') as f:
            users = list(csv.DictReader(f))

        # Cek saldo pengguna
        for user in users:
            if user['username'] == username:
                saldo = float(user['saldo'])
                if saldo < float(selected_order['biaya']):
                    feedback = "Saldo tidak cukup untuk membayar pesanan ini!"
                    clear()
                    header()
                    return

                # Update saldo pengguna
                user['saldo'] = saldo - float(selected_order['biaya'])

        # Simpan perubahan saldo
        with open(USER_DATA_FILE, 'w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=['username', 'password', 'saldo'])
            writer.writeheader()
            writer.writerows(users)

        # Update status pembayaran
        df.at[choice, 'status_bayar'] = "Sudah Dibayar"
        df.to_csv(ORDER_DATA_FILE, index=False)

        # Menambahkan data ke dalam STRUK_DATA_FILE
        struk_data = {
            'username': username,
            'jenis_barang': selected_order['jenis_barang'],
            'biaya': selected_order['biaya'],
            'status_bayar': 'Sudah Dibayar',
            'tanggal': pd.to_datetime('today').strftime('%Y-%m-%d')  # Menambahkan tanggal
        }

        print(f"Data struk yang akan disimpan: {struk_data}")  # Debug print

        # Jika file STRUK_DATA_FILE ada, baca dan tambahkan data baru
        try:
            struk_df = pd.read_csv(STRUK_DATA_FILE)
            print("File struk ditemukan.")  # Debug print
        except FileNotFoundError:
            struk_df = pd.DataFrame(columns=['username', 'jenis_barang', 'biaya', 'status_bayar', 'tanggal'])
            print("File struk tidak ditemukan. Membuat file baru.")  # Debug print

        # Tambahkan struk baru ke dalam DataFrame
        struk_df = pd.concat([struk_df, pd.DataFrame([struk_data])], ignore_index=True)

        # Simpan perubahan ke STRUK_DATA_FILE
        struk_df.to_csv(STRUK_DATA_FILE, index=False)
        print(f"Data struk telah disimpan ke {STRUK_DATA_FILE}")  # Debug print

        feedback = "Pembayaran berhasil! Data struk sudah disimpan."
        clear()
        header()

    elif action == "2":  # Batalkan Pesanan
        df = df.drop(index=choice)
        df.to_csv(ORDER_DATA_FILE, index=False)
        feedback = "Pesanan berhasil dibatalkan!"
        clear()
        header()
    else:
        feedback = "Keluar dari menu pembayaran."

        


# Function Pembayaran pada menu status pembayaran
def pay_order(username):
    global feedback
    clear()
    header()
    with open(ORDER_DATA_FILE, 'r') as f:
        orders = list(csv.DictReader(f))
    user_orders = [order for order in orders if order['username'] == username]
    for order in user_orders:
        if order['status_bayar'] == "Belum Dibayar":
            order['status_bayar'] = "Sudah Dibayar"
    with open(ORDER_DATA_FILE, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=orders[0].keys())
        writer.writeheader()
        writer.writerows(orders)
    feedback = "Pembayaran berhasil!"


# Function membatalkan pesanan pada menu status pembayaran
def cancel_order(username):
    global feedback
    clear()
    header()
    print("[Batalkan Pesanan]")

    try:
        # Membaca data pesanan dari file CSV
        order_df = pd.read_csv(ORDER_DATA_FILE)
        if 'username' not in order_df.columns:
            raise ValueError("Kolom 'username' tidak ditemukan dalam file pesanan!")
    except FileNotFoundError:
        feedback = "File data pesanan tidak ditemukan!"
        return
    except pd.errors.EmptyDataError:
        feedback = "File data pesanan kosong!"
        return
    except ValueError as e:
        feedback = str(e)
        return

    # Filter data pesanan berdasarkan username
    user_orders = order_df[order_df['username'] == username]
    if user_orders.empty:
        feedback = "Anda tidak memiliki pesanan yang dapat dibatalkan."
        return

    # Menampilkan daftar pesanan
    print("=" * 100)
    print(f"{'No.':<5} {'Jenis Barang':<15} {'Biaya':<10} {'Status Bayar':<15} {'Layanan':<15}")
    print("=" * 100)
    for i, row in enumerate(user_orders.itertuples(), start=1):
        print(f"{i:<5} {row.jenis_barang:<15} {row.biaya:<10} {row.status_bayar:<15} {row.layanan:<15}")
    print("=" * 100)

    # Validasi pilihan pesanan untuk dibatalkan
    while True:
        try:
            choice = input("Pilih nomor pesanan yang ingin dibatalkan: ")
            if not choice.strip().isdigit():
                feedback = "Masukan harus berupa angka. Silakan coba lagi."
                print(feedback)
                continue
            choice = int(choice) - 1  # Pilihan dimulai dari 1, jadi dikurangi 1
            if choice < 0 or choice >= len(user_orders):
                feedback = "Pilihan tidak valid. Silakan coba lagi."
                print(feedback)
                continue
            break
        except ValueError:
            feedback = "Pilihan tidak valid. Silakan coba lagi."
            print(feedback)

    # Identifikasi pesanan yang dipilih
    selected_order = user_orders.iloc[choice]

    # Hapus pesanan dari ORDER_DATA_FILE
    order_df = order_df.drop(selected_order.name)  # Menghapus berdasarkan index
    try:
        order_df.to_csv(ORDER_DATA_FILE, index=False)
    except PermissionError:
        print("Gagal menyimpan perubahan ke file pesanan. Pastikan file tidak sedang dibuka.")
        return

    # Hapus data struk dari STRUK_DATA_FILE
    try:
        struk_df = pd.read_csv(STRUK_DATA_FILE)
        # Filter struk berdasarkan pesanan yang dipilih
        struk_df = struk_df[~(
            (struk_df['username'] == username) & 
            (struk_df['jenis_barang'] == selected_order['jenis_barang']) & 
            (struk_df['biaya'] == selected_order['biaya'])
        )]
        struk_df.to_csv(STRUK_DATA_FILE, index=False)
    except FileNotFoundError:
        print("File data struk tidak ditemukan. Tidak ada data yang dihapus.")
    except pd.errors.EmptyDataError:
        print("File data struk kosong. Tidak ada data yang dihapus.")
    except PermissionError:
        print("Gagal menyimpan perubahan ke file struk. Pastikan file tidak sedang dibuka.")
        return

    feedback = "Pesanan berhasil dibatalkan dan data terkait telah dihapus."
    print(feedback)
    input("Tekan Enter untuk kembali...")

#============================================================ Raditya =======================================================================


#============================================================ Safal =========================================================================
# Function menu utama Admin
def admin_menu():
    global feedback  # Mengakses variabel global feedback untuk memberikan umpan balik
    while True:  # Mulai loop untuk menampilkan menu admin
        clear()  # Menghapus tampilan layar
        header()  # Menampilkan header atau judul bagian "Admin Menu"
        print("[Admin Menu]")  # Menampilkan judul menu admin
        print("1. Konfirmasi Top Up")  # Opsi pertama untuk konfirmasi top-up
        print("2. Ubah Status Pengiriman")  # Opsi kedua untuk mengubah status pengiriman
        print("3. Log out")  # Opsi ketiga untuk keluar dari menu admin
        choice = input("Pilih menu: ")  # Meminta input dari admin untuk memilih menu

        if choice == '1':  # Jika pilihan adalah 1 (Konfirmasi Top Up)
            confirm_top_up()  # Memanggil fungsi konfirmasi top-up
        elif choice == '2':  # Jika pilihan adalah 2 (Ubah Status Pengiriman)
            update_shipping_status()  # Memanggil fungsi untuk mengubah status pengiriman
        elif choice == '3':  # Jika pilihan adalah 3 (Log out)
            print("Terima kasih!")  # Memberikan ucapan terima kasih
            break  # Keluar dari loop dan kembali ke menu utama atau keluar
        else:
            feedback = "Pilihan tidak valid!"  # Memberikan umpan balik jika pilihan tidak valid


# Function Admin mengkonfirmasi top up customer
def confirm_top_up():
    global feedback
    clear()
    header()
    print("[Konfirmasi Top Up]")

    # Periksa apakah file top-up ada
    if not os.path.exists(TOPUP_DATA_FILE):
        feedback = "Tidak ada daftar top-up yang tersedia."
        print(feedback)
        return

    # Membaca file top-up menggunakan pandas
    try:
        topups_df = pd.read_csv(TOPUP_DATA_FILE)
    except pd.errors.EmptyDataError:
        feedback = "Tidak ada daftar top-up yang tersedia."
        print(feedback)
        return

    # Periksa jika file tidak memiliki data
    if topups_df.empty:
        feedback = "Tidak ada daftar top-up yang tersedia."
        print(feedback)
        return

    # Cek jika semua top-up sudah dikonfirmasi
    if all(topups_df['status'] == 'Berhasil'):
        print("Semua top-up sudah dikonfirmasi.")
        input("Tekan Enter untuk keluar...")
        return

    # Menampilkan daftar top-up
    print(topups_df.to_string(index=True))

    while True:  # Loop untuk validasi input angka pilihan
        try:
            choice = input("Pilih top-up yang ingin dikonfirmasi (angka): ")
            if not choice.strip():  # Cek apakah input kosong
                raise ValueError("Masukkan angka yang tersedia.")
            choice = int(choice)  # Konversi input ke integer
            if choice < 0 or choice >= len(topups_df):
                raise ValueError("Masukkan angka yang tersedia.")

            # Cek jika top-up sudah terkonfirmasi
            if topups_df.at[choice, 'status'] == 'Berhasil':
                feedback = "Top-up tersebut sudah dikonfirmasi, pilih angka lain."
                print(feedback)
                continue  # Ulangi jika top-up sudah dikonfirmasi
        except ValueError as e:
            print(e)
            continue  # Kembali ke input jika tidak valid
        break  # Keluar dari loop jika input valid

    # Proses konfirmasi
    selected = topups_df.iloc[choice]
    topups_df.at[choice, 'status'] = "Berhasil"

    # Update saldo pengguna
    with open(USER_DATA_FILE, 'r') as f:
        users = list(csv.DictReader(f))
    for user in users:
        if user['username'] == selected['username']:
            user['saldo'] = int(user['saldo']) + int(selected['nominal'])

    # Simpan perubahan ke file user
    with open(USER_DATA_FILE, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['username', 'password', 'saldo'])
        writer.writeheader()
        writer.writerows(users)

    # Simpan perubahan ke file top-up
    topups_df.to_csv(TOPUP_DATA_FILE, index=False)

    feedback = "Top-up berhasil dikonfirmasi!"
    print(feedback)


# Function memperbarui status pengiriman customer
def update_shipping_status():
    global feedback
    clear()
    header()
    print("[Ubah Status Pengiriman]")

    # Baca file CSV menggunakan pandas
    try:
        df = pd.read_csv(ORDER_DATA_FILE)
    except FileNotFoundError:
        feedback = "File data pesanan tidak ditemukan!"
        clear()
        header()
        return
    except pd.errors.EmptyDataError:
        feedback = "File data pesanan kosong!"
        clear()
        header()
        return

    # Periksa apakah ada pesanan untuk diubah statusnya
    if df.empty:
        feedback = "Tidak ada daftar pesanan."
        print(feedback)
        return

    # Tampilkan daftar pesanan dalam format tabel
    print("DAFTAR PESANAN:")
    print("="*67)
    for idx, order in df.iterrows():
        print(f"Order #{idx+1}")
        print(f"{'='*67}")
        print(f"Username        : {order['username']}")
        print(f"Pengirim        : {order['nama_pengirim']}")
        print(f"Alamat Pengirim : {order['alamat_pengirim']}")
        print(f"Penerima        : {order['nama_penerima']}")
        print(f"Alamat Penerima : {order['alamat_penerima']}")
        print(f"Jenis Barang    : {order['jenis_barang']}")
        print(f"Biaya           : Rp {order['biaya']}")
        print(f"Status Pengiriman: {order['status_pengiriman']}")
        print(f"{'='*67}\n")

    # Validasi input pilihan pesanan
    while True:
        try:
            choice = input("Pilih pesanan yang ingin diubah statusnya: ")

            # Periksa apakah input kosong atau tidak berupa angka
            if not choice.strip().isdigit():
                feedback = "Masukan harus berupa angka. Silakan coba lagi."
                print(feedback)
                continue

            choice = int(choice) - 1  # Pilihan dimulai dari 1, jadi kita kurangi 1

            # Pastikan pilihan dalam rentang yang valid
            if choice < 0 or choice >= len(df):
                feedback = "Pilihan nomor tidak valid. Silakan coba lagi."
                print(feedback)
                continue

            break
        except ValueError:
            feedback = "Pilihan tidak valid. Silakan coba lagi."
            print(feedback)
            continue
    
    clear()
    header()
    print ("[Ubah Status Pengiriman]")
    # Pilihan status pengiriman
    status_dict = {
        "1": "Menunggu Kurir", 
        "2": "Sedang Dikirim", 
        "3": "Sudah Diterima",
        "4": "Keluar"
    }

    # Tampilkan pilihan status
    print("Pilih Status Pengiriman:")
    for key, value in status_dict.items():
        print(f"{key}. {value}")

    # Validasi input status
    while True:
        status = input("Pilih status pengiriman: ")
        
        # Periksa apakah status merupakan angka yang valid
        if status == "4":  # Jika pilih keluar
            print("Kembali ke menu utama...")
            return  # Kembali ke menu utama (keluar dari fungsi)
        
        if not status.isdigit() or status not in status_dict:
            feedback = "Masukkan angka yang tersedia."
            print(feedback)
            continue

        break

    # Update status di DataFrame
    df.at[choice, 'status_pengiriman'] = status_dict[status]

    # Simpan perubahan ke file CSV
    try:
        df.to_csv(ORDER_DATA_FILE, index=False)
        feedback = "Status pengiriman berhasil diubah!"
    except PermissionError:
        print("Gagal menyimpan. Pastikan file tidak sedang dibuka.")
    except Exception as e:
        print(f"Terjadi kesalahan: {e}")
#============================================================ Safal =========================================================================


# Main
def main():
    global feedback
    initialize_files()
    while True:
        clear()
        header()
        print("[Landing Page]")
        print("1. Register")
        print("2. Login")
        print("3. Exit")
        choice = input("Pilih menu: ")

        if choice == '1':
            register()
        elif choice == '2':
            login()
        elif choice == '3':
            print("Terima kasih telah menggunakan Nyampe Sana!")
            break
        else:
            feedback = "Pilihan tidak valid, Pilih nomor yang tersedia!"


main()