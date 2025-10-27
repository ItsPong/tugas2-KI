# des_chat.py
from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes

class DESChatDevice:
    def __init__(self, name: str, key: bytes, iv: bytes):
        self.name = name
        self.key = key
        self.iv = iv
        self.cipher = DES.new(key, DES.MODE_CBC, iv)

    def encrypt_message(self, plaintext: str) -> bytes:
        cipher = DES.new(self.key, DES.MODE_CBC, self.iv)
        padded = pad(plaintext.encode(), DES.block_size)
        encrypted = cipher.encrypt(padded)
        print(f"[{self.name}] 🔒 Encrypted: {encrypted.hex()}")
        return encrypted

    def decrypt_message(self, ciphertext: bytes) -> str:
        cipher = DES.new(self.key, DES.MODE_CBC, self.iv)
        decrypted = unpad(cipher.decrypt(ciphertext), DES.block_size)
        msg = decrypted.decode()
        print(f"[{self.name}] 🔓 Decrypted: {msg}")
        return msg


# -------------------------------
# Simulasi komunikasi dua arah
# -------------------------------
def main():
    key = b"12345678"  # 8-byte key
    iv = b"\x11\x22\x33\x44\x55\x66\x77\x88"

    device1 = DESChatDevice("🗿1", key, iv)
    device2 = DESChatDevice("🗿2", key, iv)

    print("\n=== 🗿1 kirim pesan ke 🗿2 ===")
    msg1 = "Halo dari device 1"
    encrypted1 = device1.encrypt_message(msg1)
    device2.decrypt_message(encrypted1)

    print("\n=== 🗿2 balas pesan ke 🗿1 ===")
    msg2 = "Halo kembali dari device 2"
    encrypted2 = device2.encrypt_message(msg2)
    device1.decrypt_message(encrypted2)

if __name__ == "__main__":
    main()
