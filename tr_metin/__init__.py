"""Türkçeye doğru metin işlemleri: büyük/küçük harf, başlık, slug, ASCII, sıralama.

Python'un str.lower()/upper() fonksiyonları Türkçede yanlış sonuç verir:
"I".lower() -> "i" (doğrusu "ı"), "i".upper() -> "I" (doğrusu "İ"), "İ".lower() -> "i̇" (noktalı).
"""
from __future__ import annotations

import re
import unicodedata
from typing import Iterable

__all__ = ["kucuk", "buyuk", "baslik", "ascii_yap", "slug", "sirala", "siralama_anahtari"]
__version__ = "0.1.0"

_ALFABE = "abcçdefgğhıijklmnoöprsştuüvyz"
_SIRA = {h: i for i, h in enumerate(_ALFABE)}
_ASCII = str.maketrans("çğıöşüÇĞİÖŞÜâîûÂÎÛ", "cgiosuCGIOSUaiuAIU")


def kucuk(metin: str) -> str:
    """Türkçe küçük harf: "IŞIK İZMİR" -> "ışık izmir"."""
    return metin.replace("I", "ı").replace("İ", "i").lower()


def buyuk(metin: str) -> str:
    """Türkçe büyük harf: "ışık izmir" -> "IŞIK İZMİR"."""
    return metin.replace("i", "İ").replace("ı", "I").upper()


def baslik(metin: str) -> str:
    """Her kelimenin ilk harfi büyük: "istanbul'da IŞIK" -> "İstanbul'da Işık"."""
    def kelime(m: re.Match) -> str:
        k = m.group(0)
        i = next((j for j, h in enumerate(k) if h.isalpha()), None)
        if i is None:
            return k
        return k[:i] + buyuk(k[i]) + kucuk(k[i + 1:])
    return re.sub(r"\S+", kelime, metin)


def ascii_yap(metin: str) -> str:
    """Türkçe harfleri ASCII karşılığına çevirir, büyük/küçük korunur: "Çağrı" -> "Cagri"."""
    return metin.translate(_ASCII)


def slug(metin: str, ayrac: str = "-") -> str:
    """URL/dosya adı için: "Şirket Raporu (2026)!" -> "sirket-raporu-2026"."""
    s = ascii_yap(kucuk(metin))
    s = "".join(h for h in unicodedata.normalize("NFKD", s) if not unicodedata.combining(h))
    s = re.sub(r"[^a-z0-9]+", ayrac, s.lower())
    return s.strip(ayrac)


def siralama_anahtari(metin: str) -> tuple:
    """sorted(..., key=siralama_anahtari) ile Türk alfabesine göre sıralama."""
    k = kucuk(metin)
    # alfabe dışı karakterler (rakam, noktalama) harflerden önce, kendi aralarında kod sırasıyla
    return tuple((1, _SIRA[h]) if h in _SIRA else (0, ord(h)) for h in k), metin


def sirala(metinler: Iterable[str], ters: bool = False) -> list[str]:
    """Türk alfabesine göre sıralar: ["şeker", "su", "çay", "ceviz"] -> ["ceviz", "çay", "su", "şeker"]."""
    return sorted(metinler, key=siralama_anahtari, reverse=ters)
