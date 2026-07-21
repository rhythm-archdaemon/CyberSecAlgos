# Ceaser Cipher

def encrypt(plaintext, shift):
    ciphertext = ""
    for char in plaintext:
        ciphertext += shift_letter(char, shift)
    return ciphertext

# shift_letter function: 

def shift_letter(letter, shift):
    # Skip non-letters (spaces, numbers, punctuation)
    if not letter.isalpha():
        return letter
    
    # Remember if it was uppercase or lowercase
    is_upper = letter.isupper()
    
    # Convert to number: A=0, B=1, ..., Z=25
    if is_upper:
        letter_num = ord(letter) - ord('A')
    else:
        letter_num = ord(letter) - ord('a')
    
    # Shift and wrap around using modulo 26
    shifted_num = (letter_num + shift) % 26
    
    # Convert back to letter
    if is_upper:
        return chr(shifted_num + ord('A'))
    else:
        return chr(shifted_num + ord('a'))
