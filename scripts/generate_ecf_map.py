#!/usr/bin/env python3
"""Generate the self-contained ECF report view of the Information Asset catalogue.

Reads the committed DISCOVERY.yaml projection (generated from CATALOG.yaml)
and writes docs/ecf-map.html: a single offline report view combining a
numbers-only A1-landscape poster grid (Domain x Lifecycle Stage) with an
interactive matrix. Selecting a cell count opens a modal card listing that
cell's Information Assets grouped by consumption form. No network resources;
all data, styles and scripts are embedded.

    python3 scripts/generate_ecf_map.py
"""
from __future__ import annotations

import json
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DISCOVERY = ROOT / "DISCOVERY.yaml"
OUT = ROOT / "docs" / "ecf-map.html"

DOMAINS = [
    ("pr", "Party & Relationship"),
    ("ao", "Agency & Organization"),
    ("eo", "Enablement & Operations"),
    ("fa", "Finance & Accounting"),
    ("ge", "Governance & Existence"),
    ("pv", "Product & Value"),
    ("sd", "Strategy & Direction"),
]
STAGES = ["conceive", "design", "build", "activate", "operate", "improve", "retire"]
CAP_DOMAIN = {
    "agency-organization": "ao",
    "enablement-operations": "eo",
    "finance-accounting": "fa",
    "governance-existence": "ge",
    "party-relationship": "pr",
    "product-value": "pv",
    "strategy-direction": "sd",
}


def ecf_cell(path: str, family: str) -> str | None:
    parts = path.split("/")
    if len(parts) > 3 and parts[2] == "process" and "-" in parts[3]:
        return parts[3]
    if len(parts) > 3 and parts[2] == "capability":
        domain_name, _, stage = parts[3].rpartition("-")
        if domain_name in CAP_DOMAIN and stage in STAGES:
            return f"{CAP_DOMAIN[domain_name]}-{stage}"
    return None


def main() -> None:
    doc = yaml.safe_load(DISCOVERY.read_text(encoding="utf-8"))
    cells: dict[str, list[dict[str, str]]] = {f"{d}-{s}": [] for d, _ in DOMAINS for s in STAGES}
    outside: dict[str, list[dict[str, str]]] = {"metric": [], "capability": [], "ungrounded": []}
    for e in doc["entries"]:
        asset = {
            "id": e["id"],
            "name": e.get("name", e["id"]),
            "form": e.get("consumption_form", "-"),
            "path": e["path"],
        }
        cell = ecf_cell(e["path"], e.get("grounding_family", ""))
        if cell and cell in cells:
            cells[cell].append(asset)
        else:
            family = e.get("grounding_family", "ungrounded")
            outside.setdefault(family, []).append(asset)

    payload = {
        "total": doc["counts"]["entries"],
        "domains": [{"code": d, "name": n} for d, n in DOMAINS],
        "stages": STAGES,
        "cells": {c: {"assets": cells[c]} for c in cells},
        "outside": outside,
    }
    html = TEMPLATE.replace("__DATA__", json.dumps(payload))
    OUT.write_text(html, encoding="utf-8", newline="\n")
    placed = sum(len(v["assets"]) for v in payload["cells"].values())
    print(f"wrote {OUT.relative_to(ROOT)} ({len(html)} bytes, {payload['total']} assets, {placed} ECF-placed)")


TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>OpenDEA Information Asset Catalogue · ECF Report</title>
<style>
:root{--ink:#1c2b36;--blue:#1f5f8b;--blue2:#2e7cb8;--wash:#eef4f8;--line:#c9d6df;--muted:#5b6b77;--card:#ffffff}
*{box-sizing:border-box}
body{margin:0;color:var(--ink);font:15px/1.45 system-ui,-apple-system,"Segoe UI",Arial,sans-serif}
header{padding:1.25rem 2rem;background:var(--blue);color:#fff}
h1{margin:0;font-size:1.6rem}
header p{margin:.35rem 0 0;color:#dcebf5}
main{padding:1rem 2rem 2rem}
h2{color:var(--blue);font-size:1.15rem;margin:1.4rem 0 .5rem}
.grid{display:grid;grid-template-columns:11rem repeat(7,minmax(6.5rem,1fr));gap:.3rem}
.grid .corner,.grid .axis{font-weight:700;color:var(--blue);font-size:.78rem;align-self:center}
.cell{border:1px solid var(--line);border-radius:.35rem;background:var(--wash);padding:.4rem;min-height:3.4rem;text-align:center;font:inherit;cursor:pointer}
.cell:hover,.cell:focus{outline:3px solid #81b5d5;background:#dcebf5}
.cell b{display:block;font-size:1.35rem;color:var(--blue)}
.cell small{color:var(--muted);font-size:.72rem}
.muted{color:var(--muted)}
#modal{position:fixed;inset:0;background:rgba(28,43,54,.55);display:none;align-items:flex-start;justify-content:center;padding:4vh 1rem;z-index:10}
#modal.open{display:flex}
.modal-card{background:var(--card);border-radius:.6rem;box-shadow:0 1rem 3rem rgba(0,0,0,.35);width:min(64rem,100%);max-height:92vh;display:flex;flex-direction:column;overflow:hidden}
.modal-head{display:flex;align-items:baseline;gap:.8rem;padding:1rem 1.4rem;background:var(--blue);color:#fff}
.modal-head h2{margin:0;color:#fff;font-size:1.2rem}
.modal-head .n{background:#ffffff2e;border-radius:1rem;padding:.1rem .7rem;font-weight:700}
.modal-close{margin-left:auto;background:none;border:1px solid #ffffff88;color:#fff;border-radius:.35rem;font:inherit;padding:.25rem .7rem;cursor:pointer}
.modal-close:hover{background:#ffffff22}
.modal-tools{padding:.6rem 1.4rem;border-bottom:1px solid var(--line);background:var(--wash)}
.modal-tools input{width:100%;font:inherit;padding:.5rem .7rem;border:1px solid var(--line);border-radius:.35rem}
.modal-body{overflow:auto;padding:1rem 1.4rem}
.form-group{margin:0 0 1.2rem}
.form-group h3{margin:0 0 .5rem;font-size:.85rem;text-transform:uppercase;letter-spacing:.04em;color:var(--muted)}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(17rem,1fr));gap:.6rem}
.acard{border:1px solid var(--line);border-left:4px solid var(--blue2);border-radius:.4rem;padding:.55rem .7rem;background:#fff}
.acard .nm{font-weight:650;font-size:.9rem}
.acard .badge{display:inline-block;font-size:.68rem;font-weight:700;text-transform:uppercase;letter-spacing:.03em;background:var(--wash);color:var(--blue);border-radius:1rem;padding:.05rem .55rem;margin-bottom:.25rem}
.acard .id{font: .72rem/1.35 ui-monospace,SFMono-Regular,monospace;color:var(--muted);word-break:break-all}
.acard .pt{font: .68rem/1.3 ui-monospace,SFMono-Regular,monospace;color:#8aa0ae;word-break:break-all}
footer{padding:1rem 2rem;color:var(--muted);border-top:1px solid var(--line);font-size:.85rem}
.poster{display:none}
@page{size:A1 landscape;margin:8mm}
@media print{
 body{font-size:11px}
 header,main,#modal{display:none}
 .poster{display:block}
 .pgrid{display:grid;grid-template-columns:26mm repeat(7,minmax(0,1fr));gap:1.5mm}
 .pgrid .axis{font-weight:700;color:var(--blue);font-size:11pt}
 .pcell{min-height:62mm;border:.5mm solid #557185;border-radius:1.2mm;display:flex;flex-direction:column;align-items:center;justify-content:center;background:#fff}
 .pcell b{font-size:26pt;color:var(--blue)}
 .pcell small{color:var(--muted);font-size:8pt}
}
</style>
</head>
<body>
<header>
<h1>Information Asset Catalogue · ECF Report</h1>
<p>Enterprise Concept Framework grid (Domain × Lifecycle Stage) · generated from the committed DISCOVERY.yaml · <span id="counts"></span> · select a cell count to open its asset card</p>
</header>
<main>
<h2>ECF matrix</h2>
<p class="muted">Rows: ECF domains. Columns: lifecycle stages. Each number is the count of canonical Information Assets grounded in that cell — select it to open the cell card. Print this page for the numbers-only A1 landscape poster.</p>
<div class="grid" id="matrix" aria-label="ECF domain and lifecycle matrix"></div>
<h2>Outside the ECF grid</h2>
<p class="muted" id="outside"></p>
</main>
<footer>Self-contained report view: all data, styles and scripts embedded; no network requests. Informative navigation generated from DISCOVERY.yaml — canonical records remain the YAML files under entities/v1-alpha/.</footer>
<div id="modal" role="dialog" aria-modal="true" aria-labelledby="modal-title">
  <div class="modal-card">
    <div class="modal-head"><h2 id="modal-title"></h2><span class="n" id="modal-count"></span><button type="button" class="modal-close" id="modal-close">Close ✕</button></div>
    <div class="modal-tools"><input id="modal-filter" type="search" placeholder="Filter assets in this cell…"></div>
    <div class="modal-body" id="modal-body"></div>
  </div>
</div>
<div class="poster" id="poster"></div>
<script>
const M=__DATA__;
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const cellName=c=>{const [d,s]=c.split('-');const dom=M.domains.find(x=>x.code===d);return dom.name+' × '+s};
document.getElementById('counts').textContent=M.total+' canonical assets · '+Object.values(M.cells).reduce((a,c)=>a+c.assets.length,0)+' ECF-placed';
const grid=document.getElementById('matrix');
grid.innerHTML='<span class="corner"></span>'+M.stages.map(s=>`<span class="axis">${esc(s)}</span>`).join('');
for(const d of M.domains){
  grid.insertAdjacentHTML('beforeend',`<span class="axis">${d.code} · ${esc(d.name)}</span>`);
  for(const s of M.stages){
    const cell=d.code+'-'+s, n=M.cells[cell].assets.length;
    grid.insertAdjacentHTML('beforeend',`<button type="button" class="cell" data-cell="${cell}" title="${esc(cellName(cell))} — ${n} assets"><b>${n}</b><small>${esc(cell)}</small></button>`);
  }
}
const modal=document.getElementById('modal'),mTitle=document.getElementById('modal-title'),mCount=document.getElementById('modal-count'),mBody=document.getElementById('modal-body'),mFilter=document.getElementById('modal-filter');
let current=null;
function renderModal(){
  if(!current)return;
  const cell=current, assets=M.cells[cell].assets, q=mFilter.value.trim().toLowerCase();
  mTitle.textContent=cellName(cell)+'  ·  '+cell;
  mCount.textContent=assets.length+' assets';
  const groups={};
  for(const a of assets)(groups[a.form]=groups[a.form]||[]).push(a);
  const shown=Object.entries(groups).map(([form,list])=>{
    const items=list.filter(a=>!q||a.name.toLowerCase().includes(q)||a.id.includes(q));
    if(!items.length)return '';
    return `<div class="form-group"><h3>${esc(form)} (${items.length})</h3><div class="cards">`+items.map(a=>`<div class="acard"><span class="badge">${esc(a.form)}</span><div class="nm">${esc(a.name)}</div><div class="id">${esc(a.id)}</div><div class="pt">${esc(a.path)}</div></div>`).join('')+'</div></div>';
  }).join('');
  mBody.innerHTML=shown||'<p class="muted">No assets match the filter.</p>';
}
grid.querySelectorAll('.cell').forEach(b=>b.addEventListener('click',()=>{current=b.dataset.cell;mFilter.value='';renderModal();modal.classList.add('open');}));
document.getElementById('modal-close').addEventListener('click',()=>modal.classList.remove('open'));
modal.addEventListener('click',e=>{if(e.target===modal)modal.classList.remove('open')});
document.addEventListener('keydown',e=>{if(e.key==='Escape')modal.classList.remove('open')});
mFilter.addEventListener('input',renderModal);
document.getElementById('outside').textContent=Object.entries(M.outside).filter(([,v])=>v.length).map(([k,v])=>`${k}: ${v.length}`).join(' · ')+' — no canonical process grounding, so no ECF coordinate (never inferred from path alone).';
const poster=document.getElementById('poster');
let ph='<h1>Information Asset Catalogue · ECF Report</h1><div class="pgrid"><span class="corner"></span>'+M.stages.map(s=>`<span class="axis">${esc(s)}</span>`).join('');
for(const d of M.domains){
  ph+=`<span class="axis">${d.code} · ${esc(d.name)}</span>`;
  for(const s of M.stages){
    const n=M.cells[d.code+'-'+s].assets.length;
    ph+=`<div class="pcell"><b>${n}</b><small>${d.code}-${s}</small></div>`;
  }
}
poster.innerHTML=ph+'</div>';
</script>
</body>
</html>
"""


if __name__ == "__main__":
    main()
