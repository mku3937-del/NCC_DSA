
# XOR Decryption Program

# Step 1: Accept XOR key in hexadecimal
key = input("Enter XOR key (hex): ")

# Step 2: Accept encrypted ciphertext
ciphertext = input("Enter encrypted ciphertext (hex): ")

# Step 3: Convert key and ciphertext into bytes
key_bytes = bytes.fromhex(key)
encrypted_bytes = bytes.fromhex(ciphertext)

# Step 4: Perform XOR decryption
decrypted_bytes = bytes(
    b ^ key_bytes[i % len(key_bytes)]
    for i, b in enumerate(encrypted_bytes)
)

# Step 5: Display decrypted plaintext
plaintext = decrypted_bytes.decode("utf-8")

print("Decrypted plaintext:", plaintext)
