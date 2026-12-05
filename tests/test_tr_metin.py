import pytest

from tr_metin import ascii_yap, baslik, buyuk, kucuk, sirala, slug
from tr_metin.__main__ import main


def test_kucuk():
    assert kucuk("IŞIK İZMİR") == "ışık izmir"
    assert kucuk("İ") == "i" and len(kucuk("İ")) == 1  # Python'un lower()'ı noktalı i bırakır


def test_buyuk():
    assert buyuk("ışık izmir") == "IŞIK İZMİR"
    assert buyuk("çiğdem") == "ÇİĞDEM"


def test_gidis_donus():
    for s in ["Iğdır", "İstanbul", "ılık", "irmik", "ÇÖĞÜŞ"]:
        assert kucuk(buyuk(s)) == kucuk(s)


@pytest.mark.parametrize("girdi,beklenen", [
    ("istanbul'da IŞIK", "İstanbul'da Işık"),
    ("ılık su", "Ilık Su"),
    ("(izmir) ve ANKARA", "(İzmir) Ve Ankara"),
    ("  çift  boşluk ", "  Çift  Boşluk "),
    ("123 abc", "123 Abc"),
])
def test_baslik(girdi, beklenen):
    assert baslik(girdi) == beklenen


def test_ascii_yap():
    assert ascii_yap("Çağrı Işık Öztürk Şahin İnce") == "Cagri Isik Ozturk Sahin Ince"
    assert ascii_yap("kâğıt") == "kagit"


@pytest.mark.parametrize("girdi,beklenen", [
    ("Şirket Raporu (2026)!", "sirket-raporu-2026"),
    ("IĞDIR İL MERKEZİ", "igdir-il-merkezi"),
    ("  --çok   boşluk--  ", "cok-bosluk"),
    ("Crème brûlée", "creme-brulee"),
    ("", ""),
])
def test_slug(girdi, beklenen):
    assert slug(girdi) == beklenen


def test_slug_ayrac():
    assert slug("Güzel Dosya Adı", ayrac="_") == "guzel_dosya_adi"


def test_sirala():
    assert sirala(["şeker", "su", "çay", "ceviz", "ılık", "iğne", "Ömer", "ot"]) == \
        ["ceviz", "çay", "ılık", "iğne", "ot", "Ömer", "su", "şeker"]


def test_sirala_buyuk_kucuk_karisik_ve_ters():
    assert sirala(["İzmir", "Iğdır", "ankara"]) == ["ankara", "Iğdır", "İzmir"]
    assert sirala(["a", "b", "c"], ters=True) == ["c", "b", "a"]


def test_cli(capsys):
    assert main(["slug", "Merhaba Dünya"]) == 0
    assert capsys.readouterr().out.strip() == "merhaba-dunya"
