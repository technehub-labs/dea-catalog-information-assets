#!/usr/bin/env python3
"""Generate the self-contained ECF map of the Information Asset catalogue.

Reads the committed DISCOVERY.yaml projection (generated from CATALOG.yaml)
and writes docs/ecf-map.html: a single offline file combining an A1-landscape
poster grid (Domain x Lifecycle Stage) with an interactive cell matrix.
No network resources; all data, styles and scripts are embedded.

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
            if family == "capability":
                family = "capability"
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
<title>OpenDEA Information Asset Catalogue · ECF Map</title>
<style>
:root{--ink:#1c2b36;--blue:#1f5f8b;--wash:#eef4f8;--line:#c9d6df;--muted:#5b6b77}
*{box-sizing:border-box}
body{margin:0;color:var(--ink);font:15px/1.45 system-ui,-apple-system,"Segoe UI",Arial,sans-serif}
header{padding:1.25rem 2rem;background:var(--blue);color:#fff}
h1{margin:0;font-size:1.6rem}
header p{margin:.35rem 0 0;color:#dcebf5}
main{padding:1rem 2rem 2rem}
h2{color:var(--blue);font-size:1.15rem;margin:1.4rem 0 .5rem}
.grid{display:grid;grid-template-columns:11rem repeat(7,minmax(6.5rem,1fr));gap:.3rem}
.grid .corner,.grid .axis{font-weight:700;color:var(--blue);font-size:.78rem;align-self:center}
.cell{border:1px solid var(--line);border-radius:.35rem;background:var(--wash);padding:.4rem;min-height:3.4rem;text-align:left;font:inherit;cursor:pointer}
.cell:hover,.cell:focus{outline:3px solid #81b5d5}
.cell b{display:block;font-size:.95rem}
.cell small{color:var(--muted);font-size:.72rem}
.cell.sel{outline:3px solid var(--blue);background:#dcebf5}
.results{margin-top:.8rem;max-height:26rem;overflow:auto;border:1px solid var(--line);border-radius:.35rem;padding:.6rem}
.asset{display:block;width:100%;margin:.2rem 0;padding:.35rem .5rem;text-align:left;font:inherit;border:1px solid var(--line);border-radius:.3rem;background:#fff}
.asset small{display:block;color:var(--muted);word-break:break-all}
.muted{color:var(--muted)}
.poster{display:none}
footer{padding:1rem 2rem;color:var(--muted);border-top:1px solid var(--line);font-size:.85rem}
@page{size:A1 landscape;margin:8mm}
@media print{
 body{font-size:11px}
 header,main,.results{display:none}
 .poster{display:block}
 .pgrid{display:grid;grid-template-columns:24mm repeat(7,minmax(0,1fr));gap:1.2mm}
 .pgrid .axis{font-weight:700;color:var(--blue);font-size:9pt}
 .pcell{min-height:60mm;border:.4mm solid #557185;border-radius:1mm;padding:1.2mm;overflow:hidden;background:#fff}
 .pcell b{font-size:13pt}
 .pcell ul{margin:.2mm 0 0;padding-left:3.5mm;font-size:7.5pt}
}
</style>
</head>
<body>
<header>
<h1>Information Asset Catalogue · ECF Map</h1>
<p>Enterprise Concept Framework grid (Domain × Lifecycle Stage) · generated from the committed DISCOVERY.yaml · <span id="counts"></span></p>
</header>
<main>
<h2>ECF matrix — select a cell to list its assets</h2>
<p class="muted">Rows: ECF domains. Columns: lifecycle stages. Values: canonical Information Assets grounded in that cell. Print this page for the A1 landscape poster.</p>
<div class="grid" id="matrix" aria-label="ECF domain and lifecycle matrix"></div>
<div class="results" id="results"><p class="muted">Select a cell above.</p></div>
<h2>Outside the ECF grid</h2>
<p class="muted" id="outside"></p>
</main>
<footer>Self-contained file: all data, styles and scripts embedded; no network requests. Informative navigation view generated from DISCOVERY.yaml — canonical records remain the YAML files under entities/v1-alpha/.</footer>
<div class="poster" id="poster"></div>
<script>
const M=__DATA__;
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
document.getElementById('counts').textContent=M.total+' canonical assets · '+Object.values(M.cells).reduce((a,c)=>a+c.assets.length,0)+' ECF-placed';
const grid=document.getElementById('matrix');
grid.innerHTML='<span class="corner"></span>'+M.stages.map(s=>`<span class="axis">${esc(s)}</span>`).join('');
let sel=null;
for(const d of M.domains){
  grid.insertAdjacentHTML('beforeend',`<span class="axis">${d.code} · ${esc(d.name)}</span>`);
  for(const s of M.stages){
    const cell=d.code+'-'+s, n=M.cells[cell].assets.length;
    grid.insertAdjacentHTML('beforeend',`<button type="button" class="cell" data-cell="${cell}"><b>${n}</b><small>${esc(s)}</small></button>`);
  }
}
grid.querySelectorAll('.cell').forEach(b=>b.addEventListener('click',()=>{
  sel=b.dataset.cell; grid.querySelectorAll('.cell').forEach(x=>x.classList.toggle('sel',x===b)); render();
}));
function render(){
  const r=document.getElementById('results');
  if(!sel){r.innerHTML='<p class="muted">Select a cell above.</p>';return}
  const assets=M.cells[sel].assets;
  r.innerHTML=`<p class="muted">${sel} — ${assets.length} asset(s)</p>`+assets.map(a=>`<button type="button" class="asset">${esc(a.name)} · ${esc(a.form)}<small>${esc(a.id)}<br>${esc(a.path)}</small></button>`).join('');
}
document.getElementById('outside').textContent=Object.entries(M.outside).filter(([,v])=>v.length).map(([k,v])=>`${k}: ${v.length}`).join(' · ')+' — no canonical process grounding, so no ECF coordinate (never inferred from path alone).';
const poster=document.getElementById('poster');
let ph='<h1>Information Asset Catalogue · ECF Map</h1><div class="pgrid"><span class="corner"></span>'+M.stages.map(s=>`<span class="axis">${esc(s)}</span>`).join('');
for(const d of M.domains){
  ph+=`<span class="axis">${d.code} · ${esc(d.name)}</span>`;
  for(const s of M.stages){
    const cell=d.code+'-'+s, assets=M.cells[cell].assets;
    ph+=`<div class="pcell"><b>${assets.length}</b> ${esc(s)}<ul>`+assets.slice(0,40).map(a=>`<li>${esc(a.name)}</li>`).join('')+(assets.length>40?`<li>… ${assets.length-40} more</li>`:'')+'</ul></div>';
  }
}
poster.innerHTML=ph+'</div>';
</script>
</body>
</html>
"""


if __name__ == "__main__":
    main()
