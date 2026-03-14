import sys


def main():

    if len(sys.argv) < 2:
        sys.exit("short argument")
    text = input("plaintext: ")
    shift = int(input("shift: "))
    if sys.argv[1] == "encrypt":
        encrypt(text,  shift)
    elif sys.argv[1] == "decrypt":
        decrypt(text, shift)


def encrypt(text, shift):
    new_text = ""
    for char in text:
        if char.isalpha():
            if char.isupper():
                new_char = chr((ord(char)-65 + shift) % 26 + 65)
            elif char.islower():
                new_char = chr((ord(char)-97 + shift) % 26 + 97)
            new_text += new_char
        else:
            new_text += char
    print("Encrypted text:", new_text)


def decrypt(text, shift):
    new_text = ""
    for char in text:
        if char.isalpha():
            if char.isupper():
                new_char = chr((ord(char) - 65 - shift) % 26 + 65)
            elif char.islower():
                new_char = chr((ord(char) - 97 - shift) % 26 + 97)
            new_text += new_char
        else:
            new_text += char
    print("Decrypted text:", new_text)


if __name__ == "__main__":
    main()