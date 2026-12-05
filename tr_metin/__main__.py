"""Komut satırı: tr-metin <islem> "metin"   (islem: kucuk, buyuk, baslik, ascii, slug)"""
from __future__ import annotations

import argparse
import sys

from tr_metin import ascii_yap, baslik, buyuk, kucuk, slug

_ISLEMLER = {"kucuk": kucuk, "buyuk": buyuk, "baslik": baslik, "ascii": ascii_yap, "slug": slug}


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="tr-metin", description="Türkçe metin dönüşümleri.")
    p.add_argument("islem", choices=sorted(_ISLEMLER))
    p.add_argument("metin", nargs="?", help="verilmezse standart girdiden okunur")
    a = p.parse_args(argv)
    metin = a.metin if a.metin is not None else sys.stdin.read()
    print(_ISLEMLER[a.islem](metin.rstrip("\n")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
