def encrypt(original_text, shift_value):
  alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
  encrypted_text=""
  for i in original_text.lower():
    if i in alphabet:
      original_index=alphabet.index(i)
      shift_index=original_index+shift_value
      if(shift_index>25):
        shift_index=(shift_index%26)
      encrypted_text+=alphabet[shift_index]
    else:
      encrypted_text+=i
  return encrypted_text
