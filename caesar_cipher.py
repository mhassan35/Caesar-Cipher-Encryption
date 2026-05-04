def encrypt(text, shift):
    result = []
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result.append(chr((ord(char) - base + shift) % 26 + base))
        else:
            result.append(char)
    return ''.join(result)


def decrypt(ciphertext, shift):
    return encrypt(ciphertext, -shift)


def get_shift():
    while True:
        try:
            shift = int(input("Enter shift key (1-25): "))
            if 1 <= shift <= 25:
                return shift
            print("Shift must be between 1 and 25.")
        except ValueError:
            print("Please enter a valid integer.")


def main():
    print("=" * 50)
    print("Caesar Cipher — Encryption & Decryption")
    print("=" * 50)

    while True:
        print("\nOptions:")
        print("1. Encrypt a message")
        print("2. Decrypt a message")
        print("3. Exit")

        choice = input("\nSelect option (1/2/3): ").strip()

        if choice == '1':
            text = input("Enter plaintext : ")
            shift = get_shift()
            ciphertext = encrypt(text, shift)
            print(f"\n  Plaintext  : {text}")
            print(f"Shift Key  : {shift}")
            print(f"Ciphertext : {ciphertext}")

        elif choice == '2':
            text = input("Enter ciphertext: ")
            shift = get_shift()
            plaintext = decrypt(text, shift)
            print(f"\n Ciphertext : {text}")
            print(f"Shift Key : {shift}")
            print(f"Plaintext : {plaintext}")

        elif choice == '3':
            print("\nExiting. Stay secure!")
            break

        else:
            print("Invalid option. Please choose 1, 2, or 3.")


if __name__ == "__main__":
    main()
