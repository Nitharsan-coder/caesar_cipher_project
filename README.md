🔐 Caesar Cipher Using Python

📌 Project Overview

The Caesar Cipher is a classical encryption technique that shifts each letter in a message by a specified number of positions in the alphabet.

This project is a Python-based command-line application that allows users to encrypt and decrypt messages using a custom shift value. The project follows a modular programming approach by separating encryption, decryption and ASCII art into individual Python files.

🚀 Features

* Encrypt messages using a custom shift value.
* Decrypt encrypted messages using the corresponding shift value.
* Preserve numbers, spaces and special characters.
* Convert uppercase letters into lowercase.
* Handle invalid operation selections.
* Interactive command-line interface.
* ASCII art for the application logo.
* Modular and reusable Python functions.

🛠️ Technologies Used

* Python
* Visual Studio Code
* Git and GitHub

📂 Project Structure

Caesar-Cipher-Python/
│
├── Caesar_Cipher.py
├── Caesar_Art.py
├── Encryption.py
├── Decryption.py
└── README.md

File	Description
Caesar_Cipher.py	Main program that handles user interaction
Caesar_Art.py	Contains the ASCII art logo
Encryption.py	Contains the encryption function
Decryption.py	Contains the decryption function
README.md	Project documentation

⚙️ How It Works

1. The application displays the Caesar Cipher logo.
2. The user selects either encode or decode.
3. The user enters a shift value.
4. The user enters the message.
5. Each alphabetical character is shifted forward or backward depending on the selected operation.
6. The resulting message is displayed in the terminal.

💻 How to Run

1. Download or clone this repository.
2. Open the project folder in Visual Studio Code.
3. Make sure Python is installed.
4. Run the following command in the terminal:

python Caesar_Cipher.py

📋 Sample Output

Encryption

Type 'encode' to encrypt, type 'decode' to decrypt:
encode
Type the shift number:
4
Type your message:
fayad45!
Encrypted message is: jeceh45!

Decryption

Type 'encode' to encrypt, type 'decode' to decrypt:
decode
Type the shift number:
4
Type your encrypted message:
jeceh45!
Decrypted message is: fayad45!

📚 Concepts Practised

* Python functions
* Lists and indexing
* For loops
* Conditional statements
* String manipulation
* Modulo operator
* User input handling
* Modules and imports
* Modular programming

🔮 Future Improvements

* Support unlimited shift values in both operations.
* Preserve uppercase and lowercase letters.
* Implement exception handling for invalid numerical inputs.
* Allow multiple operations without restarting the application.
* Develop a graphical user interface.

⚠️ Disclaimer

This project is developed for educational purposes. The Caesar Cipher is a classical encryption technique and is not suitable for modern secure communication.
