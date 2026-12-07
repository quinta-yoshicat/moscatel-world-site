# Moscatel de Setúbal ($MOSCATEL) – Website (World Chain)

Landing page single-page do token **Moscatel de Setúbal** na rede **World Chain**.
Feita a partir de um modelo reutilizável (o mesmo do site Yoshi_Cat). Site bilingue PT/EN, com botão de idioma.

## Links
- **Contrato:** `0xD9D3c9c6784DaAEe39909b9067F4FCb7156B1B7C`
- **Uniswap (token):** https://app.uniswap.org/explore/tokens/worldchain/0xd9d3c9c6784daaee39909b9067f4fcb7156b1b7c
- **Explorador (Worldscan):** https://worldscan.org/token/0xD9D3c9c6784DaAEe39909b9067F4FCb7156B1B7C
- **Holders (Explorer Alchemy):** https://worldchain-mainnet.explorer.alchemy.com/token/0xD9D3c9c6784DaAEe39909b9067F4FCb7156B1B7C?tab=holders
- **Gráfico:** ainda sem pool (preencher `chart_url` em `config.json` quando houver)
- **Livro da Quinta:** https://quinta-yoshicat.github.io/livro-da-quinta/
- **Mini-app World:** https://worldcoin.org/mini-app?app_id=app_0d4b759921490adc1f2bd569fda9b53a&app_mode=mini-app
- **X:** https://x.com/fygmocripto
- **Telegram (Canal):** https://t.me/YoshiCatQuintaCanal
- **Telegram (Perfil):** https://t.me/Yoshi_Cat_Quinta
- **Discord:** https://discord.gg/EUCR9fTBNT

## Ficheiros
| Ficheiro | Para quê |
|---|---|
| `index.html` | A página final (é isto que o GitHub Pages mostra). Gerado, não editar à mão. |
| `config.json` | Todos os dados do token: nome, contrato, links, textos, imagens. |
| `template.html` | O desenho da página (modelo comum a todos os tokens). |
| `build.py` | Junta `template.html` + `config.json` e gera `index.html`. |
| `examples/yoshicat.json` | Configuração do site Yoshi_Cat, como exemplo. |
| `logo.png`, `hero.jpg`, `lore.jpg` | Imagens (logo, imagem principal, imagem da lenda). |

## Como criar um site para outro token
1. Cria um repositório novo e copia estes ficheiros.
2. Edita `config.json` (contrato, nome, links, textos) e troca as imagens.
3. Corre `python3 build.py` para gerar o `index.html`.
4. Ativa o GitHub Pages: Settings → Pages → `main` / `(root)`.

## Quando houver pool
Em `config.json`, preenche `buy_url` e `uniswap_url` com o link da pool, muda `uniswap_label` para `"Pool"`
e, se o gráfico estiver disponível, preenche `chart_url`. Depois corre `python3 build.py`.

## Idiomas (PT / EN)
O site abre no idioma do browser e tem um botão **EN/PT** no topo. Os textos comuns estão em `build.py` (dicionário `UI`);
os textos do token (subtítulo, apresentação, lenda, etc.) estão em `config.json` com a forma `{"pt": "...", "en": "..."}`.
A secção "Sobre o Moscatel de Setúbal" (com links da Wikipédia e do site Vinhos de Setúbal) é opcional: vem do bloco `about` do `config.json`.
