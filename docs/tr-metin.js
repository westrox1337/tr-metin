// tr_metin'in JavaScript karşılığı (tarayıcı ve Node). Python sürümüyle aynı sonucu verir.
(function (kok) {
  "use strict";
  const ALFABE = "abcçdefgğhıijklmnoöprsştuüvyz";
  const ASCII = { ç: "c", ğ: "g", ı: "i", ö: "o", ş: "s", ü: "u", Ç: "C", Ğ: "G", İ: "I", Ö: "O", Ş: "S", Ü: "U",
                  â: "a", î: "i", û: "u", Â: "A", Î: "I", Û: "U" };

  const kucuk = (s) => s.replace(/I/g, "ı").replace(/İ/g, "i").toLowerCase();
  const buyuk = (s) => s.replace(/i/g, "İ").replace(/ı/g, "I").toUpperCase();

  function baslik(s) {
    return s.replace(/\S+/g, (k) => {
      const h = [...k], i = h.findIndex((c) => /\p{L}/u.test(c));
      return i < 0 ? k : h.slice(0, i).join("") + buyuk(h[i]) + kucuk(h.slice(i + 1).join(""));
    });
  }

  const asciiYap = (s) => s.replace(/[çğıöşüÇĞİÖŞÜâîûÂÎÛ]/g, (c) => ASCII[c]);

  function slug(s, ayrac = "-") {
    let t = asciiYap(kucuk(s)).normalize("NFKD").replace(/\p{Mn}/gu, "");
    t = t.toLowerCase().replace(/[^a-z0-9]+/g, ayrac);
    while (ayrac && t.startsWith(ayrac)) t = t.slice(ayrac.length);
    while (ayrac && t.endsWith(ayrac)) t = t.slice(0, -ayrac.length);
    return t;
  }

  // Python'daki siralama_anahtari: alfabe dışı karakterler (0, kod), harfler (1, sıra); eşitlikte metnin kendisi
  const anahtar = (s) => [...kucuk(s)].map((c) => (ALFABE.includes(c) ? [1, ALFABE.indexOf(c)] : [0, c.codePointAt(0)]));
  function karsilastir(a, b) {
    const x = anahtar(a), y = anahtar(b);
    for (let i = 0; i < Math.min(x.length, y.length); i++) {
      if (x[i][0] !== y[i][0]) return x[i][0] - y[i][0];
      if (x[i][1] !== y[i][1]) return x[i][1] - y[i][1];
    }
    if (x.length !== y.length) return x.length - y.length;
    const p = [...a].map((c) => c.codePointAt(0)), q = [...b].map((c) => c.codePointAt(0));
    for (let i = 0; i < Math.min(p.length, q.length); i++) if (p[i] !== q[i]) return p[i] - q[i];
    return p.length - q.length;
  }
  const sirala = (liste, ters = false) => [...liste].sort((a, b) => (ters ? -1 : 1) * karsilastir(a, b));

  const api = { kucuk, buyuk, baslik, asciiYap, slug, sirala, karsilastir };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else kok.TrMetin = api;
})(this);
