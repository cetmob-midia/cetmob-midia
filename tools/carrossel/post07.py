"""Gera o post07 (Internacional: pórtico automatizado de recarga de ônibus elétricos no depósito central da Kinetic, Auckland) — 1080x1350.
O slide 03 é animado (inovação 1): gerado à parte por post07_slide03.html + grava_slide.py."""
import asyncio, pathlib
from playwright.async_api import async_playwright
from PIL import Image

ROOT = pathlib.Path(__file__).parent  # tools/carrossel
A = (ROOT.parent / "assets").as_uri()
import sys
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "saida"
OUT.mkdir(exist_ok=True)

NAVY, BLUE, ORANGE, INK, PAPER = "#2c2793", "#3488c1", "#fc8b3f", "#1b1849", "#f6f5fb"
# Fundo da quinzena (rotação de 15 em 15 dias, só cores da paleta): ver tools/paleta.py
sys.path.insert(0, str(ROOT.parent))
from paleta import tema
T = tema()  # para outra data: tema("AAAA-MM-DD")
print(f"Tema da quinzena: {T['id']} – {T['nome']}")
TOTAL = 5

CSS = f"""
@font-face {{ font-family: R; src: url('file:///usr/share/fonts/truetype/google-fonts/ofl/roboto/Roboto[wdth,wght].ttf'); font-weight: 100 900; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ width: 1080px; height: 1350px; overflow: hidden; }}
body {{ font-family: R, sans-serif; position: relative; }}
.dark {{ background: {T['escuro']}; color: #fff; }}
.light {{ background: {T['claro']}; color: {INK}; }}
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
.step {{ display: flex; align-items: center; gap: 28px; background: #fff; border-radius: 20px; padding: 26px 32px; }}
.num {{ flex: 0 0 74px; height: 74px; border-radius: 50%; background: {NAVY}; color: #fff; font-size: 36px; font-weight: 800; display: flex; align-items: center; justify-content: center; }}
.step.o .num {{ background: {ORANGE}; }}
.step.b .num {{ background: {BLUE}; }}
.step h3 {{ font-size: 34px; font-weight: 800; color: {NAVY}; }}
.step p {{ font-size: 29px; line-height: 1.3; color: #3b3870; margin-top: 4px; }}
.arrow {{ width: 6px; height: 26px; background: #c9c6ea; margin-left: 64px; }}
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

EXTRA_CSS = f"""
.ex {{ margin-top: 34px; background: #fff; border-radius: 20px; padding: 26px 30px; }}
.ex .t {{ font-size: 24px; font-weight: 700; letter-spacing: 2px; text-transform: uppercase; color: {ORANGE}; }}
.ex .r {{ display: flex; align-items: center; gap: 18px; margin-top: 16px; }}
.ex .r .l {{ flex: 0 0 400px; font-size: 27px; white-space: nowrap; line-height: 1.25; color: #3b3870; }}
.ex .r .l b {{ color: {NAVY}; }}
.ex .r .b {{ height: 48px; border-radius: 10px; display: flex; align-items: center; padding-left: 16px; font-size: 28px; font-weight: 800; color: #fff; white-space: nowrap; }}
.ex .s {{ font-size: 24px; color: #6b68a0; margin-top: 16px; line-height: 1.3; }}
"""
CSS += EXTRA_CSS

GANTRY = """
<svg width="760" height="279" viewBox="0 0 900 330">
  <!-- pórtico -->
  <rect x="40" y="30" width="820" height="26" rx="8" fill="#3488c1"/>
  <rect x="60" y="56" width="20" height="250" rx="6" fill="#3488c1"/>
  <rect x="820" y="56" width="20" height="250" rx="6" fill="#3488c1"/>
  <!-- carretéis e cabos -->
  <g>
    <circle cx="250" cy="74" r="16" fill="#fc8b3f"/><path d="M250 90 V178" stroke="#fc8b3f" stroke-width="7" stroke-linecap="round"/><rect x="238" y="176" width="24" height="18" rx="5" fill="#fc8b3f"/>
    <circle cx="650" cy="74" r="16" fill="#fc8b3f"/><path d="M650 90 V178" stroke="#fc8b3f" stroke-width="7" stroke-linecap="round"/><rect x="638" y="176" width="24" height="18" rx="5" fill="#fc8b3f"/>
  </g>
  <!-- sensores -->
  <g fill="none" stroke="#b9b6e6" stroke-width="4" stroke-linecap="round" opacity=".8">
    <path d="M150 70 q-14 22 0 44"/><path d="M135 66 q-22 30 0 52"/>
    <path d="M550 70 q-14 22 0 44"/><path d="M535 66 q-22 30 0 52"/>
  </g>
  <circle cx="160" cy="92" r="9" fill="#fff"/><circle cx="560" cy="92" r="9" fill="#fff"/>
  <!-- ônibus -->
  <g>
    <rect x="110" y="196" width="300" height="96" rx="18" fill="#fff"/>
    <rect x="130" y="212" width="60" height="38" rx="6" fill="#2c2793" opacity=".85"/><rect x="200" y="212" width="60" height="38" rx="6" fill="#2c2793" opacity=".85"/><rect x="270" y="212" width="60" height="38" rx="6" fill="#2c2793" opacity=".85"/><rect x="340" y="212" width="52" height="38" rx="6" fill="#2c2793" opacity=".85"/>
    <circle cx="170" cy="294" r="20" fill="#1b1849" stroke="#fff" stroke-width="5"/><circle cx="350" cy="294" r="20" fill="#1b1849" stroke="#fff" stroke-width="5"/>
    <rect x="510" y="196" width="300" height="96" rx="18" fill="#fff"/>
    <rect x="530" y="212" width="60" height="38" rx="6" fill="#2c2793" opacity=".85"/><rect x="600" y="212" width="60" height="38" rx="6" fill="#2c2793" opacity=".85"/><rect x="670" y="212" width="60" height="38" rx="6" fill="#2c2793" opacity=".85"/><rect x="740" y="212" width="52" height="38" rx="6" fill="#2c2793" opacity=".85"/>
    <circle cx="570" cy="294" r="20" fill="#1b1849" stroke="#fff" stroke-width="5"/><circle cx="750" cy="294" r="20" fill="#1b1849" stroke="#fff" stroke-width="5"/>
  </g>
  <!-- raio de energia -->
  <path d="M262 262 l-14 18 h12 l-8 18" fill="none" stroke="#fc8b3f" stroke-width="5" stroke-linejoin="round" stroke-linecap="round" opacity="0"/>
  <rect x="20" y="314" width="860" height="8" rx="4" fill="#b9b6e6" opacity=".5"/>
</svg>"""

# 1 — capa (fixa)
slides.append(page(f"""
<div class="kicker">Tecnologia · Auckland (Nova Zelândia)</div>
<h1 style="font-size:80px">Recarregar 18 ônibus elétricos de uma vez, com os cabos vindo do teto?</h1>
<p class="lead" style="margin-top:28px;font-size:36px">Em 21/12, a operadora Kinetic apresentou um pórtico de recarga automatizado no depósito central de Auckland.</p>
<div style="margin-top:22px;display:flex;justify-content:center">{GANTRY}</div>
<div class="chips">
  <div class="chip"><b>Anúncio</b><span>21/12</span></div>
  <div class="chip"><b>No pórtico</b><span>18 ônibus</span></div>
  <div class="chip"><b>Meta da cidade</b><span>2035</span></div>
</div>
<div class="swipe" style="margin-top:26px">Arraste para entender →</div>
""", 1, True))

# 2 — como funciona
slides.append(page(f"""
<div class="kicker">Por dentro do sistema</div>
<h2>Sensor, carretel e gestão de potência</h2>
<div class="flow" style="margin-top:34px">
  <div class="step b"><div class="num">1</div><div><h3>O ônibus estaciona sob o pórtico</h3><p>Sensores identificam o veículo e conferem se ele está na posição certa</p></div></div>
  <div class="arrow"></div>
  <div class="step b"><div class="num">2</div><div><h3>Carretéis motorizados descem os cabos</h3><p>Os cabos descem do pórtico até o ônibus; fora de uso, ficam recolhidos no alto</p></div></div>
  <div class="arrow"></div>
  <div class="step o"><div class="num">3</div><div><h3>Recarga monitorada à distância</h3><p>A potência é repartida entre os ônibus conforme a necessidade de cada um e a capacidade elétrica do depósito</p></div></div>
  <div class="arrow"></div>
  <div class="step"><div class="num">4</div><div><h3>Fim da carga</h3><p>Os carretéis recolhem os cabos de volta ao pórtico</p></div></div>
</div>
<div class="note" style="margin-top:24px;padding:16px 24px;font-size:28px">Fornecedor e potência (kW) não foram divulgados.</div>
""", 2, False))

slides.append(None)  # 3 — slide animado (post07_slide03.html)

# 4 — olhar de engenharia
slides.append(page(f"""
<div class="kicker">Olhar de engenharia</div>
<h2>O limite é a rede, não o carregador</h2>
<p class="lead" style="font-size:33px;margin-top:26px">Se todos os ônibus puxassem a potência máxima ao mesmo tempo, o depósito precisaria de uma ligação à rede muito maior. A gestão de carga reparte um limite fixo pela prioridade de cada veículo.</p>
<div class="ex">
  <div class="t">Exemplo ilustrativo · números hipotéticos</div>
  <div class="r"><div class="l"><b>Ônibus A</b> · sai às 5h · 20%</div><div class="b" style="width:420px;background:{ORANGE}">300 kW</div></div>
  <div class="r"><div class="l"><b>Ônibus B</b> · sai às 6h30 · 50%</div><div class="b" style="width:280px;background:{BLUE}">200 kW</div></div>
  <div class="r"><div class="l"><b>Ônibus C</b> · sai às 9h · 80%</div><div class="b" style="width:140px;background:{NAVY}">100 kW</div></div>
  <div class="s">Limite do depósito: 600 kW. Quem sai antes e tem menos bateria recebe mais potência.</div>
</div>
<div class="disc" style="margin-top:30px">No CETMob, esse tema passa por <b>Introdução ao Controle e Automação</b>, <b>Infraestrutura e Operação de Transportes</b>, <b>Transporte Público de Passageiros</b> e <b>Mobilidade Urbana e Sustentável</b>.</div>
""", 4, False))

# 5 — linha do tempo + CTA
slides.append(page(f"""
<div class="kicker">Rumo à frota elétrica</div>
<h2>Linha do tempo</h2>
<div class="tl" style="margin-top:44px">
  <div class="ev" style="margin-bottom:36px"><b>Mar/2026</b><span>Kinetic vence o lote 3 da licitação da Auckland Transport (NZ$ 755 mi)</span></div>
  <div class="ev now" style="margin-bottom:36px"><b>21/12/2026</b><span>Pórtico automatizado no depósito central: recarga simultânea vai a 36 ônibus</span></div>
  <div class="ev" style="margin-bottom:36px"><b>Jul/2027</b><span>Início das linhas centrais do novo contrato, com ônibus elétricos</span></div>
  <div class="ev tbd" style="margin-bottom:20px"><b>2035</b><span>Meta da Auckland Transport: frota de ônibus 100% zero emissão</span></div>
</div>
<div class="cta">Na eletrificação dos ônibus da sua cidade, onde estaria o gargalo: no veículo, no carregador ou na rede elétrica? Conta nos comentários.
<div class="src">Fontes: Kinetic, comunicado (21/12/2026) · Sustainable Bus (21/12/2026) · electrive (23/12/2026 e 10/03/2026) · EVs and Beyond (21/12/2026)</div></div>
""", 5, True))

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        for i, html in enumerate(slides, 1):
            if html is None:
                continue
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
