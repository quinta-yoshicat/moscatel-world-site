#!/usr/bin/env python3
"""Gera o index.html a partir de template.html + um ficheiro de configuração.

Uso:  python3 build.py                 -> usa config.json, escreve index.html
      python3 build.py outro.json out.html
"""
import json, sys

cfg_path = sys.argv[1] if len(sys.argv) > 1 else "config.json"
out_path = sys.argv[2] if len(sys.argv) > 2 else "index.html"
c = json.load(open(cfg_path, encoding="utf-8"))
html = open("template.html", encoding="utf-8").read()

contract = c["contract"]
explorer = f"https://worldscan.org/token/{contract}"
holders = f"https://worldchain-mainnet.explorer.alchemy.com/token/{contract}?tab=holders"

# Gráfico (opcional): sem chart_url não há iframe nem cartão "Gráfico"
if c.get("chart_url"):
    chart_block = f'''<div class="chart-frame">
          <iframe src="{c['chart_url']}" title="Gráfico {c['ticker']}" loading="lazy" allowfullscreen></iframe>
        </div>'''
    chart_link = f'''<a href="{c['chart_url']}" target="_blank" rel="noopener noreferrer">
              <span>📈</span> Gráfico<small>Defined.fi</small></a>
            '''
else:
    chart_block, chart_link = "", ""

# Links do cartão: Gráfico (se existir), Explorador, Holders e Uniswap (já no template)
explorer_links = f'''{chart_link}<a href="{explorer}" target="_blank" rel="noopener noreferrer">
              <span>🔎</span> Explorador<small>Worldscan</small></a>
            <a href="{holders}" target="_blank" rel="noopener noreferrer">
              <span>👥</span> Holders<small>Explorer Alchemy</small></a>
            '''
# O template tem {{CHART_LINK}} seguido do cartão Uniswap; juntamos aí os links do explorador
chart_link = explorer_links

values = {
    "NAME": c["name"],
    "NAME_UPPER": c["name"].upper(),
    "TICKER": c["ticker"],
    "SUBTITLE": c["subtitle"],
    "OG_DESC": c["og_desc"],
    "BLURB": c["blurb"],
    "CONTRACT": contract,
    "CONTRACT_SHORT": contract[:5] + "..." + contract[-4:],
    "BUY_URL": c["buy_url"],
    "UNISWAP_URL": c["uniswap_url"],
    "UNISWAP_LABEL": c["uniswap_label"],
    "MINIAPP_URL": c["miniapp_url"],
    "BOOK_URL": c["book_url"],
    "IMG_LOGO": c["images"]["logo"],
    "IMG_HERO": c["images"]["hero"],
    "IMG_LORE": c["images"]["lore"],
    "CHART_TITLE": c["chart_title"],
    "HOW_TITLE": c["how_title"],
    "CHART_BLOCK": chart_block,
    "CHART_LINK": chart_link,
    "LORE": "\n          ".join(f"<p>{p}</p>" for p in c["lore"]),
    "SOCIALS": "\n        ".join(
        f'<a href="{u}" target="_blank" rel="noopener noreferrer">{n}</a>' for n, u in c["socials"]),
    "FOOTER_NOTE": c["footer_note"],
}
for k, v in values.items():
    html = html.replace("{{" + k + "}}", v)

left = [w for w in __import__("re").findall(r"\{\{[A-Z_]+\}\}", html)]
if left:
    sys.exit(f"Placeholders por preencher: {left}")
open(out_path, "w", encoding="utf-8").write(html)
print(f"OK: {out_path} gerado a partir de {cfg_path}")
