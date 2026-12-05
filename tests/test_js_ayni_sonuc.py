"""docs/tr-metin.js (web demosu) Python sürümüyle aynı sonucu vermeli."""
import json
import random
import shutil
import subprocess
from pathlib import Path

import pytest

import tr_metin as t

JS = Path(__file__).resolve().parent.parent / "docs" / "tr-metin.js"
KOPRU = """
const api = require(process.argv[1]);
const g = JSON.parse(require("fs").readFileSync(0, "utf8"));
process.stdout.write(JSON.stringify({
  tek: g.metinler.map((s) => [api.kucuk(s), api.buyuk(s), api.baslik(s), api.asciiYap(s), api.slug(s), api.slug(s, "_")]),
  sirali: g.listeler.map((l) => [api.sirala(l), api.sirala(l, true)]),
}));
"""
HARFLER = "abcçdefgğhıijklmnoöprsştuüvyzABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZâîûÂÎÛéàñßQqWwXx0123456789 '-.,()!?_\t"


@pytest.mark.skipif(shutil.which("node") is None, reason="node kurulu değil")
def test_js_python_ile_ayni():
    r = random.Random(11)
    kelime = lambda: "".join(r.choice(HARFLER) for _ in range(r.randint(0, 14)))
    metinler = [kelime() for _ in range(4000)] + ["istanbul'da IŞIK", "(izmir) ve ANKARA", "Crème brûlée", ""]
    listeler = [[kelime() for _ in range(r.randint(0, 12))] for _ in range(400)]
    js = json.loads(subprocess.run(["node", "-e", KOPRU, str(JS)], input=json.dumps({"metinler": metinler, "listeler": listeler}),
                                   capture_output=True, text=True, encoding="utf-8", check=True).stdout)
    py = [[t.kucuk(s), t.buyuk(s), t.baslik(s), t.ascii_yap(s), t.slug(s), t.slug(s, "_")] for s in metinler]
    fark = [(s, a, b) for s, a, b in zip(metinler, py, js["tek"]) if a != b]
    assert fark == [], fark[:3]
    assert js["sirali"] == [[t.sirala(l), t.sirala(l, ters=True)] for l in listeler]
