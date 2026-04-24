# Crypto Algorithms Suite

A collection of classical and modern cryptographic algorithms implemented in Python.

## Features

This project includes implementations of various encryption algorithms, categorized as follows:

### Classical Algorithms
- **Caesar Cipher** (`scripts_algo/classical/cesar.py`): Simple shift cipher.
- **Affine Cipher** (`scripts_algo/classical/affine.py`): Linear transformation cipher.
- **Hill Cipher** (`scripts_algo/classical/hill.py`): Polygraphic substitution using matrices.
- **Vigenère Cipher** (`scripts_algo/classical/vigenere.py`): Polyalphabetic substitution.
- **Substitution Cipher** (`scripts_algo/classical/substitution.py`): Monoalphabetic substitution.

### Symmetric Algorithms
- **AES** (`scripts_algo/symmetric/aes.py`): Advanced Encryption Standard (block cipher).
- **DES** (`scripts_algo/symmetric/des.py`): Data Encryption Standard.
- **3DES** (`scripts_algo/symmetric/tripledes.py`): Triple DES.
- **RC4** (`scripts_algo/symmetric/rc4.py`): Stream cipher.

### Asymmetric Algorithms
- **RSA** (`scripts_algo/asymmetric/rsa.py`): Rivest-Shamir-Adleman.
- **ElGamal** (`scripts_algo/asymmetric/elgamal.py`): Discrete logarithm-based encryption.

## Installation

1. Clone the repository:
   ```
   git clone https://github.com/your-username/crypto-algorithms-suite.git
   cd crypto-algorithms-suite
   ```

2. Set up a virtual environment:
   ```
   python -m venv .venv
   .venv\Scripts\activate  # On Windows
   ```

3. Install dependencies:
   ```
   pip install cryptography
   ```

## Usage

Run the main script to choose an algorithm interactively:

```
python main.py
```

Select an algorithm from the list, choose encryption ('e') or decryption ('d'), and enter the text. The script will prompt for necessary keys.

### Example

```
Choisissez un algorithme :
- cesar
- affine
- ...
Algorithme : cesar
Mode (e pour chiffrer, d pour déchiffrer) : e
Décalage (ex: 3) : 3
Texte : HELLO
Résultat : KHOOR
```

## Project Structure

```
crypto-algorithms-suite/
├── main.py                    # Main script for algorithm selection
├── scripts_algo/
│   ├── __init__.py
│   ├── classical/             # Classical ciphers
│   │   ├── __init__.py
│   │   ├── cesar.py
│   │   ├── affine.py
│   │   ├── hill.py
│   │   ├── vigenere.py
│   │   └── substitution.py
│   ├── symmetric/             # Symmetric algorithms
│   │   ├── __init__.py
│   │   ├── aes.py
│   │   ├── des.py
│   │   ├── tripledes.py
│   │   └── rc4.py
│   └── asymmetric/            # Asymmetric algorithms
│       ├── __init__.py
│       ├── rsa.py
│       └── elgamal.py
└── README.md                  # This file
```

## Notes

- Classical algorithms are implemented in pure Python for educational purposes.
- Modern symmetric and asymmetric algorithms use the `cryptography` library for security.
- Keys are prompted interactively; for production use, consider secure key management.
- This is not intended for real-world cryptographic applications; use established libraries like `cryptography` for security-critical code.

## Contributing

Feel free to contribute by adding more algorithms or improving implementations. Please ensure code quality and add tests.

## License

MIT License