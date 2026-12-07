"""Gera o carrossel 03 (Local: consulta de preços de 100 ônibus elétricos e recarga, E-Bus POA) no template CETMob — 1080x1350."""
import asyncio, pathlib
from playwright.async_api import async_playwright
from PIL import Image

ROOT = pathlib.Path(__file__).parent  # tools/carrossel
A = (ROOT.parent / "assets").as_uri()
import sys
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "saida"
OUT.mkdir(exist_ok=True)

NAVY, BLUE, ORANGE, INK, PAPER = "#2c2793", "#3488c1", "#fc8b3f", "#1b1849", "#f6f5fb"
TOTAL = 5

CSS = f"""
@font-face {{ font-family: R; src: url('file:///usr/share/fonts/truetype/google-fonts/ofl/roboto/Roboto[wdth,wght].ttf'); font-weight: 100 900; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ width: 1080px; height: 1350px; overflow: hidden; }}
body {{ font-family: R, sans-serif; position: relative; }}
.dark {{ background: {NAVY}; color: #fff; }}
.light {{ background: {PAPER}; color: {INK}; }}
.pad {{ position: absolute; inset: 0; padding: 96px 88px 150px; display: flex; flex-direction: column; }}
/* faixas da marca no canto */
.bars {{ position: absolute; top: 0; right: 88px; display: flex; gap: 14px; align-items: flex-start; }}
.bars i {{ display: block; width: 22px; border-radius: 0 0 6px 6px; }}
.kicker {{ font-size: 30px; font-weight: 700; letter-spacing: 3px; text-transform: uppercase; color: {ORANGE}; margin-bottom: 28px; }}
h1 {{ font-size: 92px; line-height: 1.02; font-weight: 800; letter-spacing: -1.5px; }}
h2 {{ font-size: 64px; line-height: 1.06; font-weight: 800; letter-spacing: -1px; color: {NAVY}; }}
.dark h2 {{ color: #fff; }}
.lead {{ font-size: 38px; line-height: 1.35; font-weight: 400; margin-top: 36px; }}
.dark .lead {{ color: #dcdaf3; }}
.light .lead {{ color: #3b3870; }}
footer {{ position: absolute; left: 88px; right: 88px; bottom: 56px; display: flex; align-items: center; justify-content: space-between; }}
footer img {{ height: 52px; }}
footer .pg {{ font-size: 26px; font-weight: 600; letter-spacing: 2px; }}
.dark footer .pg {{ color: #b9b6e6; }}
.light footer .pg {{ color: #8a87b8; }}
.chips {{ display: flex; gap: 20px; margin-top: auto; }}
.chip {{ border: 3px solid {ORANGE}; border-radius: 18px; padding: 22px 28px; }}
.chip b {{ display: block; font-size: 26px; font-weight: 600; text-transform: uppercase; letter-spacing: 2px; color: {ORANGE}; }}
.chip span {{ display: block; font-size: 54px; font-weight: 800; margin-top: 4px; }}
.swipe {{ font-size: 28px; font-weight: 600; color: {ORANGE}; margin-top: 40px; letter-spacing: 1px; }}
.grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 24px; margin-top: 48px; }}
.card {{ background: #fff; border-radius: 22px; padding: 40px 34px 40px; border-top: 10px solid {BLUE}; box-shadow: 0 2px 0 rgba(44,39,147,.06); }}
.card.o {{ border-top-color: {ORANGE}; }}
.card .big {{ font-size: 66px; font-weight: 800; color: {NAVY}; line-height: 1; letter-spacing: -1px; }}
.card .big small {{ font-size: 36px; font-weight: 700; }}
.card p {{ font-size: 28px; line-height: 1.32; color: #3b3870; margin-top: 14px; }}
.note {{ margin-top: 40px; font-size: 31px; line-height: 1.4; color: #3b3870; background: #e9e7f6; border-left: 8px solid {NAVY}; border-radius: 0 14px 14px 0; padding: 22px 26px; }}
.flow {{ margin-top: 44px; display: flex; flex-direction: column; gap: 0; }}
.step {{ display: flex; align-items: center; gap: 28px; background: #fff; border-radius: 20px; padding: 30px 32px; }}
.num {{ flex: 0 0 74px; height: 74px; border-radius: 50%; background: {NAVY}; color: #fff; font-size: 36px; font-weight: 800; display: flex; align-items: center; justify-content: center; }}
.step.o .num {{ background: {ORANGE}; }}
.step.b .num {{ background: {BLUE}; }}
.step h3 {{ font-size: 34px; font-weight: 800; color: {NAVY}; }}
.step p {{ font-size: 29px; line-height: 1.3; color: #3b3870; margin-top: 4px; }}
.arrow {{ width: 6px; height: 36px; background: #c9c6ea; margin-left: 64px; }}
ul.pts {{ list-style: none; margin-top: 56px; display: flex; flex-direction: column; gap: 44px; }}
ul.pts li {{ display: flex; gap: 26px; align-items: flex-start; }}
ul.pts li i {{ flex: 0 0 18px; height: 64px; border-radius: 6px; margin-top: 4px; }}
ul.pts li div b {{ display: block; font-size: 40px; font-weight: 800; color: {NAVY}; }}
ul.pts li div span {{ display: block; font-size: 32px; line-height: 1.35; color: #3b3870; margin-top: 6px; }}
.disc {{ margin-top: auto; background: {NAVY}; color: #fff; border-radius: 20px; padding: 28px 32px; font-size: 31px; line-height: 1.4; }}
.disc b {{ color: {ORANGE}; }}
.tl {{ margin-top: 50px; position: relative; padding-left: 72px; }}
.tl:before {{ content: ''; position: absolute; left: 23px; top: 16px; bottom: 40px; width: 6px; background: rgba(255,255,255,.25); border-radius: 3px; }}
.ev {{ position: relative; margin-bottom: 46px; }}
.ev:before {{ content: ''; position: absolute; left: -72px; top: 6px; width: 40px; height: 40px; border-radius: 50%; background: {NAVY}; border: 6px solid {BLUE}; }}
.ev.now:before {{ border-color: {ORANGE}; background: {ORANGE}; }}
.ev.tbd:before {{ border-style: dashed; border-color: #b9b6e6; }}
.ev b {{ font-size: 40px; font-weight: 800; }}
.ev.now b {{ color: {ORANGE}; }}
.ev span {{ display: block; font-size: 30px; color: #dcdaf3; margin-top: 4px; line-height: 1.3; }}
.cta {{ margin-top: auto; font-size: 34px; line-height: 1.35; font-weight: 600; border-top: 3px solid rgba(255,255,255,.2); padding-top: 30px; }}
.src {{ font-size: 23px; color: #b9b6e6; margin-top: 18px; font-weight: 400; }}
"""

def bars(colors=(ORANGE, BLUE, ORANGE), heights=(150, 110, 70)):
    return '<div class="bars">' + "".join(f'<i style="background:{c};height:{h}px"></i>' for c, h in zip(colors, heights)) + "</div>"

def footer(n, dark):
    logo = "CETMob-logo-reduzido-horizontal-BRANCO.svg" if dark else "CETMob-logo-reduzido-horizontal-COLORIDO.svg"
    return f'<footer><img src="{A}/{logo}"><span class="pg">{n:02d} / {TOTAL:02d}</span></footer>'

def page(body, n, dark):
    cls = "dark" if dark else "light"
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body class="{cls}">{bars()}<div class="pad">{body}</div>{footer(n, dark)}</body></html>'

slides = []

# 1 — capa
slides.append(page(f"""
<div class="kicker">Local · Porto Alegre</div>
<h1>100 ônibus elétricos: quanta energia isso pede?</h1>
<p class="lead">A consulta de preços para os novos ônibus e carregadores do E-Bus POA terminou em 25/11. Agora a prefeitura analisa as propostas.</p>
<div style="margin-top:34px;display:flex;justify-content:center">
<svg width="860" height="320" viewBox="0 0 860 320">
  <line x1="20" y1="282" x2="840" y2="282" stroke="#5b56c4" stroke-width="4"/>
  <rect x="70" y="92" width="560" height="168" rx="26" fill="#3d38a8" stroke="#5b56c4" stroke-width="4"/>
  <rect x="96" y="118" width="88" height="70" rx="8" fill="#1b1849"/>
  <rect x="196" y="118" width="88" height="70" rx="8" fill="#1b1849"/>
  <rect x="296" y="118" width="88" height="70" rx="8" fill="#1b1849"/>
  <rect x="396" y="118" width="88" height="70" rx="8" fill="#1b1849"/>
  <rect x="496" y="118" width="110" height="70" rx="8" fill="#1b1849"/>
  <rect x="150" y="74" width="300" height="20" rx="8" fill="#3488c1"/>
  <rect x="96" y="206" width="510" height="10" rx="5" fill="#fc8b3f"/>
  <circle cx="170" cy="262" r="32" fill="#1b1849" stroke="#b9b6e6" stroke-width="6"/>
  <circle cx="530" cy="262" r="32" fill="#1b1849" stroke="#b9b6e6" stroke-width="6"/>
  <rect x="730" y="110" width="80" height="172" rx="14" fill="#3d38a8" stroke="#5b56c4" stroke-width="4"/>
  <rect x="746" y="128" width="48" height="40" rx="6" fill="#1b1849"/>
  <path d="M774 132 L760 152 L772 152 L766 166 L784 144 L772 144 Z" fill="#fc8b3f"/>
  <path d="M730 200 C 690 200, 680 170, 640 170" fill="none" stroke="#fc8b3f" stroke-width="8" stroke-linecap="round"/>
</svg></div>
<div class="chips">
  <div class="chip"><b>Ônibus</b><span>100</span></div>
  <div class="chip"><b>Financiamento</b><span>R$ 447,7 mi</span></div>
  <div class="chip"><b>Prazo</b><span>25/11</span></div>
</div>
<div class="swipe">Arraste para entender →</div>
""", 1, True))

# 2 — os fatos
slides.append(page(f"""
<div class="kicker">O que está em jogo</div>
<h2>E-Bus POA: frota e recarga no mesmo pacote</h2>
<div class="grid">
  <div class="card"><div class="big">100</div><p>ônibus elétricos novos, de fabricação nacional: padron e articulados</p></div>
  <div class="card"><div class="big">240 <small>e</small> 320 <small>kW</small></div><p>potências de referência dos carregadores, com implantação gradual</p></div>
  <div class="card o"><div class="big">R$ 447,7 <small>mi</small></div><p>teto do financiamento do Fundo Clima/BNDES, contratado em julho de 2026</p></div>
  <div class="card o"><div class="big" style="font-size:54px;line-height:1.05">Turnkey</div><p>recarga “chave na mão”: projeto, obra, ligação com a distribuidora e testes</p></div>
</div>
<div class="note">Consulta de preços <b>não é licitação</b>: os valores viram referência. Pelo modelo, as operadoras compram e a prefeitura paga a parte subsidiada direto ao fornecedor. Ao fim dos contratos, os ônibus voltam ao município.</div>
""", 2, False))

# 3 — o que a frota atual já mostra
slides.append(page(f"""
<div class="kicker">Dados reais da Capital</div>
<h2>2 anos de ônibus elétricos em POA</h2>
<div class="grid">
  <div class="card"><div class="big">12</div><p>ônibus 100% elétricos em operação desde agosto de 2024</p></div>
  <div class="card"><div class="big">1,3 <small>mi km</small></div><p>rodados em cerca de 130 mil viagens</p></div>
  <div class="card o"><div class="big">1,29 <small>kWh/km</small></div><p>consumo médio medido: 1.686.874 kWh em 3 carregadores rápidos</p></div>
  <div class="card o"><div class="big">2,8 <small>mi</small></div><p>de passageiros transportados até agosto de 2026</p></div>
</div>
<div class="note">Esse é o dado que mais importa para projetar a nova frota: o <b>consumo por km medido na operação</b>, e não o do catálogo.</div>
""", 3, False))

# 4 — olhar de engenharia
slides.append(page(f"""
<div class="kicker">Olhar de engenharia</div>
<h2>A conta de bolso da recarga</h2>
<ul class="pts">
  <li><i style="background:{BLUE}"></i><div><b>≈ 150 km por ônibus/dia</b><span>Média da frota atual: 1,3 milhão de km ÷ 12 ônibus ÷ 2 anos.</span></div></li>
  <li><i style="background:{ORANGE}"></i><div><b>≈ 190 kWh por dia</b><span>150 km × 1,29 kWh/km. Num carregador de 240 kW, ≈ 50 min no caso ideal, sem perdas.</span></div></li>
  <li><i style="background:{NAVY}"></i><div><b>≈ 19 MWh por dia para 100</b><span>Ordem de grandeza com o consumo atual. Articulados gastam mais: isso define garagem, rede elétrica e horários de recarga.</span></div></li>
</ul>
<div class="disc">No CETMob, esse tema passa por <b>Transporte Público de Passageiros</b>, <b>Mobilidade Urbana e Sustentável</b>, <b>Infraestrutura e Operação de Transportes 1 e 2</b> e <b>Planejamento de Transportes</b>.</div>
""", 4, False))

# 5 — linha do tempo + CTA
slides.append(page(f"""
<div class="kicker">Do piloto à frota</div>
<h2>Linha do tempo</h2>
<div class="tl">
  <div class="ev"><b>Ago/2024</b><span>12 ônibus elétricos entram em operação regular</span></div>
  <div class="ev"><b>Jul/2026</b><span>Contrato com o BNDES: até R$ 447,7 milhões do Fundo Clima</span></div>
  <div class="ev now"><b>25/11/2026</b><span>Fim do prazo da consulta de preços de ônibus e carregadores</span></div>
  <div class="ev tbd"><b>Próximas etapas</b><span>Análise das propostas, preços de referência e compra pelas operadoras: sem data oficial</span></div>
</div>
<div class="cta">Onde você instalaria os carregadores: na garagem ou nos terminais? Conta nos comentários.
<div class="src">Fontes: Prefeitura de Porto Alegre/SMMU (20/08 e 25/11/2026) · Diário do Transporte (04/11 e 21/11/2026) · O Sul (07/11/2026)</div></div>
""", 5, True))

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        for i, html in enumerate(slides, 1):
            f = OUT / f"slide{i:02d}.html"
            f.write_text(html, encoding="utf-8")
            await pg.goto(f.as_uri())
            await pg.wait_for_timeout(400)
            png = OUT / f"slide{i:02d}.png"
            await pg.screenshot(path=str(png))
            Image.open(png).convert("RGB").save(OUT / f"slide{i:02d}.jpg", "JPEG", quality=92)  # Instagram exige JPEG
        await b.close()

asyncio.run(main())
print("ok")
