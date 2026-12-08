def decrypt(encrypt_text,shift_value):
  alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
  decrypted_text=""
  for i in encrypt_text.lower():
    if i in alphabet:
      index=alphabet.index(i)
      shift_index=index-shift_value
      if(shift_index<0):
        shift_index=26+shift_index
      decrypted_text+=alphabet[shift_index]
    else:
      decrypted_text+=i
  return decrypted_text
