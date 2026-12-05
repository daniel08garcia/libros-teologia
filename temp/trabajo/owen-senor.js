// Unifica «Mr. X» → «el señor X» en los .es.txt de una carpeta de fragmentos de Owen (regla del glosario).
// «de Mr.» → «del señor», «a Mr.» → «al señor»; al inicio de frase, «El señor».
// Uso: node temp/trabajo/owen-senor.js <carpeta de fragmentos> [--prueba]
const fs = require("fs");
const path = require("path");
const [dir, flag] = process.argv.slice(2);
let total = 0;
for (const f of fs.readdirSync(dir).filter((f) => f.endsWith(".es.txt")).sort()) {
  const p = path.join(dir, f);
  const t = fs.readFileSync(p, "utf8");
  let n = 0;
  const r = t
    .replace(/\b(mismo|propio|dicho|buen|docto) (Mr|Sr)\. /g, (m, x) => (n++, x + " señor "))
    .replace(/\b([Dd]el|[Aa]l|[Ee]l) Mr\. /g, (m, x) => (n++, x + " señor "))
    .replace(/\b([Dd]e|[Aa]) Mr\. /g, (m, x) => (n++, x + "l señor "))
    .replace(/(^|[.?!:]\s+|«)Mr\. /gm, (m, x) => (n++, x + "El señor "))
    .replace(/Mr\. /g, () => (n++, "el señor "));
  if (n) {
    total += n;
    if (flag === "--prueba") console.log(`${f}: ${n}`);
    else fs.writeFileSync(p, r);
  }
}
console.log(`total: ${total}`);
