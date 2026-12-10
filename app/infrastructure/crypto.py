import base64
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


class FieldCipher:
    """Аутентифицированное шифрование AES-256-GCM со случайным nonce (152-ФЗ)."""

    def __init__(self, key: bytes) -> None:
        if len(key) != 32:
            raise ValueError("Ключ AES-256 должен быть длиной 32 байта")
        self._aead = AESGCM(key)

    @staticmethod
    def generate_key_b64() -> str:
        return base64.urlsafe_b64encode(os.urandom(32)).decode("ascii")

    @classmethod
    def from_b64(cls, key_b64: str) -> "FieldCipher":
        return cls(base64.urlsafe_b64decode(key_b64.encode("ascii")))

    def encrypt(self, plaintext: str) -> str:
        nonce = os.urandom(12)
        ct = self._aead.encrypt(nonce, plaintext.encode("utf-8"), None)
        return base64.urlsafe_b64encode(nonce + ct).decode("ascii")

    def decrypt(self, token: str) -> str:
        raw = base64.urlsafe_b64decode(token.encode("ascii"))
        nonce, ct = raw[:12], raw[12:]
        pt = self._aead.decrypt(nonce, ct, None)
        return pt.decode("utf-8")