// Devuelve al latín original las notas latinas que un traductor pasó al español (criterio: el latín se deja tal cual).
// Una nota ("[n] ...") es latina si en inglés tiene muchas palabras latinas y casi ninguna inglesa.
// Uso: node temp/trabajo/owen-notas-latin.js <carpeta de fragmentos> [--prueba]
const fs = require("fs"), path = require("path");
const [dir, flag] = process.argv.slice(2);
const LAT = new Set("et est quod non ad qui quae vero enim sed cum ut quid hoc esse sunt etiam autem ex de quam nec neque sive igitur ergo atque illud ipse esset hic haec id in".split(" "));
const ENG = new Set("the and of that is which to be it this was with for not by as he they are from".split(" "));
const latina = (p) => { const w = p.toLowerCase().match(/[a-zæœ]+/g) || []; let l = 0, e = 0; for (const x of w) { if (LAT.has(x)) l++; if (ENG.has(x)) e++; } return l >= 4 && e <= Math.max(1, l / 8); };
const parr = (t) => t.replace(/\r/g, "").split(/\n\s*\n/).map((p) => p.trim()).filter(Boolean);
let total = 0;
for (const f of fs.readdirSync(dir).filter((f) => f.endsWith(".en.txt")).sort()) {
  const k = f.slice(0, -7), fes = path.join(dir, k + ".es.txt");
  if (!fs.existsSync(fes)) continue;
  const en = parr(fs.readFileSync(path.join(dir, f), "utf8")), es = parr(fs.readFileSync(fes, "utf8"));
  if (en.length !== es.length) { console.log(k, "párrafos distintos"); continue; }
  let n = 0;
  for (let i = 0; i < en.length; i++) if (/^\[\d+\]/.test(en[i]) && latina(en[i]) && es[i] !== en[i]) { if (flag === "--prueba") console.log(k, i + 1, "|", es[i].slice(0, 70)); es[i] = en[i]; n++; }
  if (n) { total += n; if (flag !== "--prueba") fs.writeFileSync(fes, es.join("\n\n") + "\n"); }
}
console.log("notas devueltas al latín:", total);
