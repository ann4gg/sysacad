import hashids

class HashidService:
    def __init__(self, salt: str):
        self.hashids = hashids.Hashids(salt=salt, min_length=8)

    def encode(self, id: int) -> str:
        return self.hashids.encode(id)

    def decode(self, hashid: str) -> int:
        decoded = self.hashids.decode(hashid)
        return decoded[0] if decoded else None