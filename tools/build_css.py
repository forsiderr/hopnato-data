#!/usr/bin/env python3
"""Vygeneruje app/static/app.css z app/DESIGN.md (front matter = tokeny)."""
from pathlib import Path

import yaml

BASE = Path(__file__).resolve().parent.parent   # app/
DESIGN = BASE / "DESIGN.md"
OUT = BASE / "static" / "app.css"

FONT = {
    "page-title": "'.SF Pro Display',-apple-system,BlinkMacSystemFont,'Segoe UI',Inter,sans-serif",
    "section-title": "'.SF Pro Display',-apple-system,BlinkMacSystemFont,'Segoe UI',Inter,sans-serif",
    "body": "'.SF Pro Text',-apple-system,BlinkMacSystemFont,'Segoe UI',Inter,sans-serif",
    "label": "'.SF Pro Text',-apple-system,BlinkMacSystemFont,'Segoe UI',Inter,sans-serif",
    "metric": "'.SF Pro Display',-apple-system,BlinkMacSystemFont,'Segoe UI',Inter,sans-serif",
    "mono": "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,monospace",
}

t = yaml.safe_load(DESIGN.read_text(encoding="utf-8").split("---")[1])
vars_c = "\n".join(f"  --{k}: {v};" for k, v in t["colors"].items())
vars_s = "\n".join(f"  --s-{k}: {v};" for k, v in t["spacing"].items())
vars_r = "\n".join(f"  --r-{k}: {v};" for k, v in t["rounded"].items())
vars_t = "\n".join(
    f"  --t-{k}: {v['fontWeight']} {v['fontSize']}/{v['lineHeight']} {FONT.get(k, 'inherit')};\n"
    f"  --t-{k}-ls: {v.get('letterSpacing', '0')};" for k, v in t["typography"].items())

OUT.write_text(f""":root {{
{vars_c}
{vars_s}
{vars_r}
{vars_t}
}}
* {{ box-sizing: border-box; }}
html, body {{ margin: 0; padding: 0; background: var(--canvas); color: var(--ink); }}
body {{ font: var(--t-body); letter-spacing: var(--t-body-ls); padding: var(--s-lg) var(--s-lg) var(--s-xxl); }}
.wrap {{ max-width: 1240px; }}
.top {{ display: flex; justify-content: space-between; align-items: flex-start; gap: var(--s-md); margin-bottom: var(--s-lg); flex-wrap: wrap; }}
h1 {{ font: var(--t-page-title); letter-spacing: var(--t-page-title-ls); margin: 0 0 var(--s-xxs); }}
.sub {{ color: var(--ink-subtle); }}
h2 {{ font: var(--t-section-title); letter-spacing: var(--t-section-title-ls); margin: 0; }}
.sechead {{ display: flex; align-items: baseline; gap: var(--s-sm); margin-bottom: var(--s-sm); }}
.hint {{ color: var(--ink-tertiary); font-size: 11px; }}
.row {{ display: flex; align-items: center; gap: var(--s-sm); flex-wrap: wrap; }}
.kpis {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr)); gap: var(--s-sm); margin-bottom: var(--s-xl); }}
.kpi {{ background: var(--surface-1); border: 1px solid var(--hairline); border-radius: var(--r-md); padding: var(--s-md); }}
.kpi .label {{ font: var(--t-label); letter-spacing: var(--t-label-ls); color: var(--ink-subtle); text-transform: uppercase; }}
.kpi .val {{ font: var(--t-metric); letter-spacing: var(--t-metric-ls); margin-top: var(--s-xxs); }}
.kpi .hint {{ margin-top: 2px; }}
section {{ margin-bottom: var(--s-xl); }}
.panel {{ background: var(--surface-1); border: 1px solid var(--hairline); border-radius: var(--r-md); overflow: hidden; }}
table {{ width: 100%; border-collapse: collapse; font: var(--t-mono); }}
th {{ position: sticky; top: 0; z-index: 1; background: var(--surface-2); color: var(--ink-subtle);
      font: var(--t-label); letter-spacing: var(--t-label-ls); text-transform: uppercase;
      text-align: left; padding: var(--s-xs) var(--s-sm); border-bottom: 1px solid var(--hairline); white-space: nowrap; cursor: pointer; }}
td {{ padding: 6px var(--s-sm); border-bottom: 1px solid var(--hairline); color: var(--ink-muted);
      white-space: nowrap; overflow: hidden; text-overflow: ellipsis; max-width: 380px; }}
tr:last-child td {{ border-bottom: none; }}
th.r, td.r {{ text-align: right; font-variant-numeric: tabular-nums; }}
th.l, td.l {{ text-align: left; }}
.scroll {{ max-height: 520px; overflow: auto; }}
.scroll.short {{ max-height: 260px; }}
.pill {{ display: inline-block; font: var(--t-label); letter-spacing: var(--t-label-ls);
         border: 1px solid var(--hairline-strong); border-radius: var(--r-pill);
         padding: 2px 8px; text-transform: uppercase; color: var(--ink-subtle); white-space: nowrap; }}
.pill.ok {{ color: var(--success); border-color: var(--success); }}
.pill.warn {{ color: var(--warning); border-color: var(--warning); }}
.pill.fail {{ color: var(--danger); border-color: var(--danger); }}
.btn {{ background: var(--surface-2); color: var(--ink); border: 1px solid var(--hairline-strong);
        border-radius: var(--r-sm); font: var(--t-label); letter-spacing: var(--t-label-ls);
        text-transform: uppercase; padding: 6px 10px; cursor: pointer; }}
.btn:hover {{ border-color: var(--primary); color: var(--primary-hover); }}
.tabs {{ display: flex; gap: var(--s-md); border-bottom: 1px solid var(--hairline); margin-bottom: var(--s-sm); flex-wrap: wrap; }}
.tab {{ background: none; border: none; color: var(--ink-subtle); font: var(--t-label);
        letter-spacing: var(--t-label-ls); text-transform: uppercase; padding: 8px 0; cursor: pointer; }}
.tab.on {{ color: var(--ink); box-shadow: inset 0 -2px 0 var(--primary); }}
.tools {{ margin-bottom: 10px; }}
input[type=search], select {{ background: var(--surface-2); border: 1px solid var(--hairline-strong);
  border-radius: var(--r-sm); color: var(--ink); font: var(--t-body); padding: 7px 10px; }}
input[type=search] {{ min-width: 300px; }}
input[type=search]:focus, select:focus {{ outline: 2px solid var(--primary); outline-offset: -1px; }}
.foot {{ color: var(--ink-tertiary); font-size: 11px; border-top: 1px solid var(--hairline); padding-top: var(--s-sm); }}
@media (max-width: 700px) {{
  body {{ padding: var(--s-md); }}
  input[type=search] {{ min-width: 0; flex: 1; }}
}}
""", encoding="utf-8")
print(f"{OUT} | {OUT.stat().st_size} B")
