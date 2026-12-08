from Caesar_Art import logo
from Encryption import encrypt
from Decryption import decrypt

print(logo)
input_text=input("Type 'encode' to encrypt, type 'decode' to decrypt:\n")
shift_value=int(input("Type the shift number:\n"))
if input_text=="encode":
  original_text=input("Type your message:\n")
  print("Encrypted message is:", encrypt(original_text, shift_value))
elif input_text=="decode":
  encrypt_text=input("Type your encrypted message:\n")
  print("Decrypted message is:", decrypt(encrypt_text, shift_value))
else:
    print("Invalid input. Please type 'encode' or 'decode'.")
