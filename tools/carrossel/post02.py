"""Gera o carrossel 02 (Internacional: robotáxi sem motorista da Motional na Uber, Las Vegas) no template CETMob — 1080x1350."""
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
<div class="kicker">Tecnologia · Las Vegas (EUA)</div>
<h1>Pedir um carro pelo app e vir sem motorista?</h1>
<p class="lead">Desde 02/12, robotáxis da Motional rodam sem ninguém ao volante dentro da Uber, em Las Vegas.</p>
<div style="margin-top:40px;display:flex;justify-content:center">
<svg width="820" height="330" viewBox="0 0 820 330">
  <g fill="none" stroke="#3488c1" stroke-width="5" opacity=".9">
    <ellipse cx="410" cy="200" rx="250" ry="70" stroke-dasharray="14 12"/>
    <ellipse cx="410" cy="200" rx="330" ry="100" opacity=".55" stroke-dasharray="14 12"/>
    <ellipse cx="410" cy="200" rx="400" ry="125" opacity=".3" stroke-dasharray="14 12"/>
  </g>
  <path d="M250 225 L265 170 Q275 140 310 135 L510 135 Q545 140 560 170 L575 225 Z" fill="#3d38a8" stroke="#5b56c4" stroke-width="4"/>
  <rect x="235" y="200" width="350" height="50" rx="16" fill="#3d38a8" stroke="#5b56c4" stroke-width="4"/>
  <path d="M292 175 L305 148 L405 148 L405 185 L292 185 Z" fill="#1b1849"/>
  <path d="M418 148 L515 148 L530 185 L418 185 Z" fill="#1b1849"/>
  <rect x="380" y="112" width="60" height="24" rx="8" fill="#fc8b3f"/>
  <circle cx="410" cy="106" r="10" fill="#fc8b3f"/>
  <circle cx="305" cy="252" r="30" fill="#1b1849" stroke="#b9b6e6" stroke-width="6"/>
  <circle cx="515" cy="252" r="30" fill="#1b1849" stroke="#b9b6e6" stroke-width="6"/>
  <rect x="240" y="212" width="16" height="16" rx="4" fill="#fc8b3f"/>
  <rect x="564" y="212" width="16" height="16" rx="4" fill="#fc8b3f"/>
</svg></div>
<div class="chips">
  <div class="chip"><b>Início</b><span>02/12</span></div>
  <div class="chip"><b>Nível SAE</b><span>4</span></div>
  <div class="chip"><b>Sensores</b><span>30+</span></div>
</div>
<div class="swipe">Arraste para entender →</div>
""", 1, True))

# 2 — números
slides.append(page(f"""
<div class="kicker">O que entrou em operação</div>
<h2>Robotáxi elétrico dentro de um app comum</h2>
<div class="grid">
  <div class="card"><div class="big">30+</div><p>sensores (câmeras, radar e LiDAR) para visão de 360°</p></div>
  <div class="card"><div class="big">Nível 4</div><p>dirige sem motorista dentro da área e das condições definidas</p></div>
  <div class="card o"><div class="big">1 mi <small>milhas</small></div><p>(≈ 1,6 milhão de km) já rodadas de forma autônoma em Las Vegas, segundo a empresa</p></div>
  <div class="card o"><div class="big" style="font-size:54px;line-height:1.05">IONIQ 5</div><p>100% elétrico, da Hyundai, controladora da Motional</p></div>
</div>
<div class="note">Quem pede UberX, Uber Electric, Comfort ou Comfort Electric na área atendida pode ser pareado com o robotáxi, <b>sem custo extra</b>, e pode recusar. Tamanho da frota e horários: <b>não divulgados</b>.</div>
""", 2, False))

# 3 — como funciona
slides.append(page(f"""
<div class="kicker">Por dentro do sistema</div>
<h2>Como o robotáxi decide</h2>
<div class="flow">
  <div class="step b"><div class="num">1</div><div><h3>Perceber</h3><p>Câmeras, radar e LiDAR se complementam e cobrem 360° ao redor do carro</p></div></div>
  <div class="arrow"></div>
  <div class="step b"><div class="num">2</div><div><h3>Reconhecer</h3><p>Um computador de bordo identifica semáforos, cones, veículos, pedestres e ciclistas</p></div></div>
  <div class="arrow"></div>
  <div class="step"><div class="num">3</div><div><h3>Planejar</h3><p>A empresa migra de módulos separados para um planejamento de movimento aprendido “ponta a ponta”</p></div></div>
  <div class="arrow"></div>
  <div class="step o"><div class="num">4</div><div><h3>Aprender com a frota</h3><p>Dados da operação vão à nuvem, que garimpa situações raras para treinar e testar o sistema</p></div></div>
</div>
""", 3, False))

# 4 — olhar de engenharia
slides.append(page(f"""
<div class="kicker">Olhar de engenharia</div>
<h2>Validar antes de escalar</h2>
<ul class="pts">
  <li><i style="background:{BLUE}"></i><div><b>Avaliação independente</b><span>A TÜV SÜD confirmou que o caso de segurança segue a boa prática AVSC-D-04-2025.</span></div></li>
  <li><i style="background:{ORANGE}"></i><div><b>Domínio operacional</b><span>Nível 4 não é “dirige em qualquer lugar”: vale só na área e nas condições validadas.</span></div></li>
  <li><i style="background:{NAVY}"></i><div><b>Custo × escala</b><span>A frota inicial é pequena. A empresa espera sensores e computadores mais baratos para crescer.</span></div></li>
</ul>
<div class="disc">No CETMob, esse tema passa por <b>Sistemas Inteligentes de Transporte</b>, <b>Introdução ao Controle e Automação</b>, <b>Programação voltada à Mobilidade</b> e <b>Segurança Viária</b>.</div>
""", 4, False))

# 5 — linha do tempo + CTA
slides.append(page(f"""
<div class="kicker">Do piloto à operação</div>
<h2>Linha do tempo</h2>
<div class="tl">
  <div class="ev"><b>2022</b><span>Piloto com supervisão humana, com a Uber, em Las Vegas</span></div>
  <div class="ev"><b>Início de 2026</b><span>Novos pilotos supervisionados para validar segurança e qualidade da viagem</span></div>
  <div class="ev now"><b>02/12/2026</b><span>Viagens sem motorista abertas ao público pela Uber</span></div>
  <div class="ev tbd"><b>Próxima geração</b><span>Plataforma com sensores mais baratos para ampliar a frota: sem data oficial</span></div>
</div>
<div class="cta">Você entraria num carro sem motorista? O que precisaria ser provado antes? Conta nos comentários.
<div class="src">Fontes: Uber e Motional, comunicado (02/12/2026) · FOX5 e KSNV News 3 Las Vegas (02/12/2026) · Motional (site oficial) · Hyundai Motor Group (16/01/2026) · Axios (25/11/2026)</div></div>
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
