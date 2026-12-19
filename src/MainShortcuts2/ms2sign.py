import base64
import struct
from cryptography.exceptions import InvalidKey
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey, Ed25519PublicKey
from functools import cached_property
from hashlib import file_digest, sha3_256
from MainShortcuts2 import ms
from typing import BinaryIO
from urllib.parse import quote_plus
from uuid import UUID


def _b64en(data: bytes):
  return base64.urlsafe_b64encode(data).rstrip(b"=").decode()


class PrivateKey:
  """Приватный ключ MS2Sign"""

  def __init__(self, uuid: bytes, seed: bytes):
    self.privseed = seed
    self.uuid = uuid

  @cached_property
  def signer(self):
    """Приватный ключ `ed25519`"""
    return Ed25519PrivateKey.from_private_bytes(self.privseed)

  @cached_property
  def pubkey(self):
    """Публичный ключ MS2Sign"""
    verifier = self.signer.public_key()
    pubkey = PublicKey(self.uuid, verifier.public_bytes_raw())
    pubkey.__dict__["verifier"] = verifier
    return pubkey


class PublicKey:
  """Публичный ключ MS2Sign"""

  def __init__(self, uuid: bytes, seed: bytes):
    self.pubseed = seed
    self.uuid = uuid

  @cached_property
  def verifier(self):
    """Публичный ключ `ed25519`"""
    return Ed25519PublicKey.from_public_bytes(self.pubseed)

  @cached_property
  def uri(self):
    """URI ключа без алиаса"""
    return f"ms2sign:/pubkey/{UUID(bytes=self.uuid)}/{_b64en(self.pubseed)}"

  def build_uri(self, alias: str):
    """Сделать URI ключа с алиасом"""
    return self.uri + "?alias=" + quote_plus(alias, safe="*-._")


class SignInfoV0:
  """Информация о подписи MS2Sign v0"""
  HEADER = b"MS2S\x00"

  def __init__(self, date: int, size: int, digest: bytes, key_uuid: bytes, sign: bytes):
    self.date = date
    self.size = size
    self.digest = digest
    self.key_uuid = key_uuid
    self.sign = sign

  @cached_property
  def payload(self):
    """Данные для подписи"""
    return struct.pack(">qq", self.date, self.size) + self.digest

  @cached_property
  def packed(self):
    """Готовые байты для записи в файл `.ms2sign`"""
    result = bytearray(self.HEADER)
    result.extend(self.payload)
    result.extend(self.key_uuid)
    result.extend(self.sign)
    return result

  @classmethod
  def generate(cls, key: PrivateKey, f: BinaryIO):
    """Сгенерировать подпись из файла и ключа"""
    pos = f.tell()
    digest = file_digest(f, sha3_256).digest()
    date = int(ms.now)
    size = f.tell() - pos
    payload = struct.pack(">qq", date, size) + digest
    return cls(date, size, digest, key.uuid, key.signer.sign(payload))

  @classmethod
  def loads(cls, data: bytes):
    """Загрузить подпись из байт **без проверки**"""
    if len(data) != 133:
      raise ValueError("Invalid MS2Sign size")
    if not data.startswith(cls.HEADER):
      raise ValueError("Invalid MS2Sign header")
    date, size = struct.unpack(">qq", data[5:21])
    return cls(date, size, data[21:53], data[53:69], data[69:])

  def verify(self, key: PublicKey):
    """Проверить подпись ключом"""
    if self.key_uuid != key.uuid:
      raise InvalidKey("Invalid key")
    key.verifier.verify(self.sign, self.payload)
