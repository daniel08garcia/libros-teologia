// Reordena las tablas «S. S.» / «Lib. Arbit.» de A Display of Arminianism (Owen, vol. 5).
// En la edición de Russell cada tabla tiene dos columnas (Sagrada Escritura frente a los arminianos) que siguen de
// página en página; el OCR las dejó intercaladas y con citas partidas. El inglés (fragmentos .en.txt) y el español
// (sermones/sNN.es.txt) tienen los mismos párrafos, así que el orden se calcula con el inglés y se aplica al español.
// Cada tabla queda como dos listas seguidas: «Sagrada Escritura» y «Libre albedrío».
// Uso: node temp/trabajo/owen-tablas.js <carpeta de trabajo> <claves...> [--prueba]  (ejecutar después de unir)
const fs = require("fs");
const path = require("path");
const [dir, ...resto] = process.argv.slice(2);
const PRUEBA = resto.includes("--prueba");
const claves = resto.filter((a) => !a.startsWith("--"));
const ROT = { SS: "Sagrada Escritura", LA: "Libre albedrío" };
const parr = (t) => t.replace(/\r/g, "").split(/\n\s*\n/).map((p) => p.trim()).filter(Boolean);

const etiquetaEn = (p) => (p === "S. S." ? "SS" : p === "Lib. Arbit." ? "LA" : null);
const completo = (t) => /.'[;,.]?(\s|$)/.test(t.slice(1)) || /'$/.test(t);

function plan(en) {
  // Devuelve una lista de operaciones por párrafo: {i, op: "rot"|"nuevo"|"unir", col, cola}
  const ops = [];
  let i = 0;
  while (i < en.length) {
    const lab = etiquetaEn(en[i]) || (en[i].match(/^(S\. S\.|Lib\. Arbit\.)\s+'/) ? etiquetaEn(en[i].match(/^(S\. S\.|Lib\. Arbit\.)/)[1]) : null);
    if (!lab) { i++; continue; }
    const tabla = { inicio: i, pasos: [], orden: [] };
    const ultimo = { SS: null, LA: null };
    let cur = null;
    for (; i < en.length; i++) {
      let p = en[i];
      const l = etiquetaEn(p);
      if (l) { cur = l; if (!tabla.orden.includes(l)) tabla.orden.push(l); tabla.pasos.push({ i, op: "rot", col: l }); continue; }
      const lead = p.match(/^(S\. S\.|Lib\. Arbit\.)\s+(.*)$/s);
      if (lead) {
        cur = etiquetaEn(lead[1]); if (!tabla.orden.includes(cur)) tabla.orden.push(cur);
        const nuevo = lead[2].startsWith("'") || ultimo[cur] == null;
        tabla.pasos.push({ i, op: nuevo ? "nuevo" : "unir", col: cur, cabeza: true });
        ultimo[cur] = nuevo ? lead[2] : ultimo[cur] + " " + lead[2]; continue;
      }
      const trail = p.match(/^(.*\S)\s+(S\. S\.|Lib\. Arbit\.)$/s);
      const texto = trail ? trail[1] : p;
      let paso;
      if (texto.startsWith("'") && cur) paso = { i, op: "nuevo", col: cur };
      else if (cur && ultimo[cur] != null && !completo(ultimo[cur])) paso = { i, op: "unir", col: cur };
      else {
        const otra = ["SS", "LA"].find((c) => ultimo[c] != null && !completo(ultimo[c]));
        if (otra) paso = { i, op: "unir", col: otra }; else break;
      }
      if (trail) paso.cola = true;
      tabla.pasos.push(paso);
      ultimo[paso.col] = paso.op === "nuevo" ? texto : ultimo[paso.col] + " " + texto;
      if (trail) { cur = etiquetaEn(trail[2]); if (!tabla.orden.includes(cur)) tabla.orden.push(cur); }
    }
    tabla.fin = i;
    ops.push(tabla);
  }
  return ops;
}

function aplicar(ps, tablas, esEs) {
  const out = [];
  let k = 0;
  for (const t of tablas) {
    while (k < t.inicio) out.push(ps[k++]);
    const cols = { SS: [], LA: [] };
    for (const s of t.pasos) {
      let p = ps[s.i];
      if (s.op === "rot") continue;
      if (s.cabeza) p = p.replace(/^(S\. [SE]\.|Lib\. Arbit\.)\s+/, "");
      if (s.cola) p = p.replace(/\s*(S\. [SE]\.|Lib\. Arbit\.)\s*$/, "");
      const c = cols[s.col];
      if (s.op === "nuevo" || !c.length) c.push(p);
      else c[c.length - 1] = /-$/.test(c[c.length - 1]) ? c[c.length - 1].replace(/-$/, "") + p : c[c.length - 1] + " " + p;
    }
    for (const col of t.orden) { out.push(ROT[col] + ":"); out.push(...cols[col]); }
    k = t.fin;
  }
  while (k < ps.length) out.push(ps[k++]);
  return out;
}

for (const cl of claves) {
  const frs = fs.readdirSync(path.join(dir, "fragmentos")).filter((f) => f.startsWith(cl + "-f") && f.endsWith(".en.txt")).sort();
  const en = frs.flatMap((f) => parr(fs.readFileSync(path.join(dir, "fragmentos", f), "utf8")));
  const fes = path.join(dir, "sermones", cl + ".es.txt");
  const es = fs.existsSync(fes) ? parr(fs.readFileSync(fes, "utf8")) : null;
  const tablas = plan(en);
  if (!tablas.length) continue;
  if (es && es.length !== en.length) { console.log(`${cl}: el español tiene ${es.length} párrafos y el inglés ${en.length}; no se toca`); continue; }
  console.log(`${cl}: ${tablas.length} tabla(s): ` + tablas.map((t) => `${t.inicio}-${t.fin - 1}`).join(", "));
  if (PRUEBA) {
    for (const p of aplicar(en, tablas).slice(tablas[0].inicio, tablas[0].inicio + 40)) console.log("   | " + p.slice(0, 110));
    continue;
  }
  if (es) fs.writeFileSync(fes, aplicar(es, tablas, true).join("\n\n") + "\n");
}
