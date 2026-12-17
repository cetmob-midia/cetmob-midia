"""Gera o carrossel 04 (Internacional: operação automática GoA2.5 na Linha Marunouchi do metrô de Tóquio) no template CETMob — 1080x1350."""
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

EXTRA_CSS = f"""
.ladder {{ margin-top: 40px; display: flex; flex-direction: column; gap: 14px; }}
.rung {{ display: flex; align-items: center; gap: 26px; background: #fff; border-radius: 18px; padding: 20px 28px; }}
.rung .lv {{ flex: 0 0 150px; font-size: 40px; font-weight: 800; color: {NAVY}; }}
.rung p {{ font-size: 29px; line-height: 1.3; color: #3b3870; }}
.rung p b {{ color: {NAVY}; }}
.rung.now {{ border-left: 12px solid {BLUE}; }}
.rung.hi {{ background: {NAVY}; }}
.rung.hi .lv {{ color: {ORANGE}; }}
.rung.hi p, .rung.hi p b {{ color: #fff; }}
.tag {{ display: inline-block; font-size: 21px; font-weight: 700; letter-spacing: 1.5px; text-transform: uppercase; border-radius: 8px; padding: 4px 10px; margin-left: 10px; vertical-align: 3px; }}
.tag.b {{ background: {BLUE}; color: #fff; }}
.tag.o {{ background: {ORANGE}; color: #fff; }}
"""
CSS += EXTRA_CSS

# 1 — capa
slides.append(page(f"""
<div class="kicker">Tecnologia · Tóquio (Japão)</div>
<h1>Quem vai na frente do metrô não precisa ser maquinista?</h1>
<p class="lead">Em 08/12, a Tokyo Metro mostrou à imprensa os testes de operação automática “GoA2.5” na Linha Marunouchi.</p>
<div style="margin-top:34px;display:flex;justify-content:center">
<svg width="840" height="320" viewBox="0 0 840 320">
  <g fill="none" stroke="#3488c1" stroke-width="5" stroke-linecap="round">
    <path d="M610 92 q34 -34 0 -68" opacity=".9"/>
    <path d="M640 112 q58 -56 0 -112" opacity=".55"/>
    <path d="M230 92 q-34 -34 0 -68" opacity=".9"/>
    <path d="M200 112 q-58 -56 0 -112" opacity=".55"/>
  </g>
  <rect x="270" y="40" width="300" height="230" rx="40" fill="#3d38a8" stroke="#5b56c4" stroke-width="5"/>
  <rect x="300" y="72" width="240" height="100" rx="18" fill="#1b1849"/>
  <circle cx="420" cy="122" r="22" fill="#fc8b3f"/>
  <rect x="404" y="146" width="32" height="20" rx="8" fill="#fc8b3f"/>
  <rect x="300" y="190" width="60" height="22" rx="8" fill="#fff" opacity=".9"/>
  <rect x="480" y="190" width="60" height="22" rx="8" fill="#fff" opacity=".9"/>
  <rect x="380" y="222" width="80" height="16" rx="6" fill="#fc8b3f"/>
  <rect x="60" y="282" width="720" height="10" rx="5" fill="#b9b6e6" opacity=".6"/>
  <g fill="#b9b6e6" opacity=".45"><rect x="100" y="296" width="40" height="10" rx="3"/><rect x="220" y="296" width="40" height="10" rx="3"/><rect x="340" y="296" width="40" height="10" rx="3"/><rect x="460" y="296" width="40" height="10" rx="3"/><rect x="580" y="296" width="40" height="10" rx="3"/><rect x="700" y="296" width="40" height="10" rx="3"/></g>
</svg></div>
<div class="chips">
  <div class="chip"><b>Teste</b><span>08/12</span></div>
  <div class="chip"><b>Nível</b><span>GoA2.5</span></div>
  <div class="chip"><b>Meta</b><span>2027/28</span></div>
</div>
<div class="swipe">Arraste para entender →</div>
""", 1, True))

# 2 — escada de automação
slides.append(page(f"""
<div class="kicker">Graus de automação (GoA)</div>
<h2>Do maquinista ao trem sem ninguém</h2>
<div class="ladder">
  <div class="rung"><div class="lv">GoA1</div><p>Condução <b>manual</b> pelo maquinista</p></div>
  <div class="rung now"><div class="lv">GoA2</div><p>Trem acelera e freia sozinho (ATO), <b>maquinista</b> na cabine <span class="tag b">Marunouchi hoje</span></p></div>
  <div class="rung hi"><div class="lv">GoA2.5</div><p>Na cabine vai um <b>agente sem habilitação de maquinista</b>: emergência e evacuação <span class="tag o">a meta</span></p></div>
  <div class="rung"><div class="lv">GoA3</div><p>Sem maquinista; agente a bordo, <b>fora da cabine</b></p></div>
  <div class="rung"><div class="lv">GoA4</div><p><b>Ninguém</b> da operação a bordo</p></div>
</div>
<div class="note">GoA0 a GoA4 seguem a norma IEC 62267. O <b>GoA2.5 é uma classificação japonesa</b>, fora da norma.</div>
""", 2, False))

# 3 — como funciona
slides.append(page(f"""
<div class="kicker">Por dentro do sistema</div>
<h2>Rádio, ATO e dois botões</h2>
<div class="flow">
  <div class="step b"><div class="num">1</div><div><h3>CBTC: controle por rádio</h3><p>Desde 07/12/2024 em toda a linha. O trem e a via trocam dados por rádio, e a distância segura é calculada até o trem da frente</p></div></div>
  <div class="arrow"></div>
  <div class="step b"><div class="num">2</div><div><h3>ATO: condução automática</h3><p>O sistema acelera, freia e para na posição certa da plataforma</p></div></div>
  <div class="arrow"></div>
  <div class="step o"><div class="num">3</div><div><h3>Agente na cabine</h3><p>Libera a partida com dois botões, com o controlador travado. Atua em emergências e orienta passageiros</p></div></div>
</div>
<div class="note">Por quê: a Tokyo Metro cita a queda da natalidade e o envelhecimento da população. O treinamento do agente é <b>mais curto</b> que a formação de maquinista.</div>
""", 3, False))

# 4 — olhar de engenharia
slides.append(page(f"""
<div class="kicker">Olhar de engenharia</div>
<h2>O teste é o imprevisto</h2>
<ul class="pts" style="margin-top:46px;gap:36px">
  <li><i style="background:{BLUE}"></i><div><b>Passou do ponto de parada</b><span>O trem recua sozinho até alinhar as portas com as portas de plataforma.</span></div></li>
  <li><i style="background:{ORANGE}"></i><div><b>Falta de energia</b><span>Segue com a bateria de emergência, com potência limitada, até a estação.</span></div></li>
  <li><i style="background:{NAVY}"></i><div><b>Incêndio numa estação</b><span>Passa direto pela estação ou volta pela via, com a rota enviada pelo centro de controle.</span></div></li>
</ul>
<div class="disc">No CETMob, esse tema passa por <b>Introdução ao Controle e Automação</b>, <b>Sistemas Inteligentes de Transporte</b>, <b>Infraestrutura e Operação de Transportes</b> e <b>Transporte Público de Passageiros</b>.</div>
""", 4, False))

# 5 — linha do tempo + CTA
slides.append(page(f"""
<div class="kicker">Do teste à operação</div>
<h2>Linha do tempo</h2>
<div class="tl" style="margin-top:44px">
  <div class="ev" style="margin-bottom:36px"><b>24/03/2023</b><span>Tokyo Metro anuncia os testes de GoA2.5</span></div>
  <div class="ev" style="margin-bottom:36px"><b>07/12/2024</b><span>CBTC entra em operação em toda a Linha Marunouchi</span></div>
  <div class="ev" style="margin-bottom:36px"><b>Desde 2025</b><span>Testes de madrugada, sem passageiros, com 1 trem adaptado</span></div>
  <div class="ev now" style="margin-bottom:36px"><b>08/12/2026</b><span>Demonstração para a imprensa</span></div>
  <div class="ev tbd" style="margin-bottom:20px"><b>Até mar/2028</b><span>Meta: início parcial com passageiros (2º semestre do ano fiscal 2027)</span></div>
</div>
<div class="cta">Na sua opinião, qual imprevisto é o mais difícil de automatizar num metrô? Conta nos comentários.
<div class="src">Fontes: NHK (08/12/2026) · Tetsudo.com (12/12/2026) · Tokyo Metro, comunicado (24/03/2023) · Mitsubishi Electric (18/06/2025) · Railway Gazette International</div></div>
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
