def is_palindrome(input_string):
    # Menghapus spasi, tanda baca, dan mengubah huruf menjadi kecil
    cleaned_string = ''.join(char.lower() for char in input_string if char.isalnum())
    
    # Membandingkan string dengan reverse-nya
    if cleaned_string == cleaned_string[::-1]:
        return True
    else:
        return False

# Input dari pengguna
user_input = input("Masukkan sebuah string: ")

# Mengecek apakah string tersebut palindrom
if is_palindrome(user_input):
    print(f"'{user_input}' adalah palindrom.")
else:
    print(f"'{user_input}' bukan palindrom.")