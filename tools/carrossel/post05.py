"""Gera o carrossel 05 (Local: nova concessão do transporte municipal de Alvorada e a matemática da idade média da frota) no template CETMob — 1080x1350."""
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
.card .big {{ font-size: 60px; }}
.card p {{ font-size: 27px; }}
.chart {{ margin-top: 34px; background: #fff; border-radius: 22px; padding: 22px 24px 10px; }}
.chart svg text {{ font-family: R, sans-serif; }}
.mini {{ font-size: 25px; color: #6a67a0; margin-top: 18px; line-height: 1.35; }}
ul.pts.tight {{ margin-top: 34px; gap: 26px; }}
ul.pts.tight li div b {{ font-size: 34px; }}
ul.pts.tight li div span {{ font-size: 29px; }}
ul.pts.tight li i {{ height: 54px; }}
"""
CSS += EXTRA_CSS

# 1 — capa
slides.append(page(f"""
<div class="kicker">Mobilidade na RMPA · Alvorada</div>
<h1>Como baixar a idade da frota de 16 para 6 anos?</h1>
<p class="lead">Alvorada homologou a licitação dos ônibus municipais: nova operadora, contrato de 15 anos e teto de 6 anos de idade média.</p>
<div style="margin-top:40px;display:flex;align-items:center;justify-content:center;gap:40px">
<svg width="380" height="250" viewBox="0 0 380 250">
  <rect x="10" y="30" width="360" height="170" rx="30" fill="#3d38a8" stroke="#5b56c4" stroke-width="5"/>
  <g fill="#1b1849"><rect x="36" y="56" width="70" height="66" rx="10"/><rect x="118" y="56" width="70" height="66" rx="10"/><rect x="200" y="56" width="70" height="66" rx="10"/><rect x="282" y="56" width="62" height="96" rx="10"/></g>
  <rect x="10" y="150" width="270" height="12" fill="#3488c1"/>
  <circle cx="90" cy="204" r="28" fill="#1b1849" stroke="#b9b6e6" stroke-width="6"/>
  <circle cx="290" cy="204" r="28" fill="#1b1849" stroke="#b9b6e6" stroke-width="6"/>
  <rect x="340" y="164" width="22" height="14" rx="5" fill="#fc8b3f"/>
</svg>
<div style="display:flex;align-items:center;gap:22px">
  <span style="font-size:120px;font-weight:800;color:#b9b6e6;text-decoration:line-through;text-decoration-thickness:10px;text-decoration-color:#fc8b3f">16</span>
  <span style="font-size:70px;font-weight:800;color:#fc8b3f">→</span>
  <span style="font-size:150px;font-weight:800;color:#fff">6</span>
  <span style="font-size:34px;font-weight:700;color:#dcdaf3;line-height:1.1">anos de<br>idade<br>média</span>
</div></div>
<div class="chips">
  <div class="chip"><b>Homologação</b><span>16/12</span></div>
  <div class="chip"><b>Concessão</b><span>15 anos</span></div>
  <div class="chip"><b>Teto</b><span>6 anos</span></div>
</div>
<div class="swipe">Arraste para entender →</div>
""", 1, True))

# 2 — o que diz o contrato
slides.append(page(f"""
<div class="kicker">O que muda em Alvorada</div>
<h2>Nova operadora depois de 75&nbsp;anos</h2>
<div class="grid">
  <div class="card o"><div class="big">16 → 6 <small>anos</small></div><p>Idade média da frota: hoje cerca de 16; teto de 6 em toda a concessão</p></div>
  <div class="card"><div class="big">15 <small>anos</small></div><p>Prazo da nova concessão das linhas municipais</p></div>
  <div class="card"><div class="big">0 km</div><p>Frota inicial nova, com <span style="white-space:nowrap">ar-condicionado</span> e plataforma elevatória</p></div>
  <div class="card o"><div class="big">GPS + Pix</div><p>Monitoramento em tempo real e pagamento via Pix previstos</p></div>
</div>
<div class="note">Sai a Soul (fundada em 1951), entra a <b>Expresso Charqueadas</b>: a 1ª troca de operadora desde a emancipação do município, há 61 anos. As linhas intermunicipais seguem com o Estado. Início da operação: <b>sem data oficial</b>.</div>
""", 2, False))

# 3 — olhar de engenharia: a conta
def fleet_svg():
    # 12 coortes iguais (idades 0..11), média ~6: barras iguais e linha da média
    w, h, x0, y0 = 860, 250, 70, 200
    bw = 54
    out = [f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}">']
    for i in range(12):
        x = x0 + i * 64
        col = ORANGE if i == 11 else BLUE
        out.append(f'<rect x="{x}" y="{y0-120}" width="{bw}" height="120" rx="6" fill="{col}"/>')
        out.append(f'<text x="{x+bw/2}" y="{y0+34}" text-anchor="middle" font-size="24" fill="#3b3870">{i}</text>')
    xm = x0 + 6 * 64 - 5
    out.append(f'<line x1="{xm}" y1="40" x2="{xm}" y2="{y0+4}" stroke="{NAVY}" stroke-width="5" stroke-dasharray="10 8"/>')
    out.append(f'<text x="{xm+12}" y="58" font-size="26" font-weight="800" fill="{NAVY}">média ≈ 6 anos</text>')
    out.append(f'<text x="{x0-56}" y="{y0+34}" font-size="22" fill="#6a67a0">anos</text>')
    out.append(f'<text x="{x0+11*64+bw/2}" y="{y0-132}" text-anchor="middle" font-size="22" font-weight="700" fill="{ORANGE}">sai</text>')
    out.append('</svg>')
    return "".join(out)

slides.append(page(f"""
<div class="kicker">Olhar de engenharia</div>
<h2>Idade média ≈ metade da vida&nbsp;útil</h2>
<div class="chart">{fleet_svg()}</div>
<div class="flow" style="margin-top:28px">
  <div class="step b"><div class="num">1</div><div><h3>Compras todo ano</h3><p>As idades se espalham por igual entre 0 e a vida útil V</p></div></div>
  <div class="arrow" style="height:22px"></div>
  <div class="step b"><div class="num">2</div><div><h3>Média = V ÷ 2</h3><p>Teto de 6 anos: cada ônibus roda até cerca de 12 anos</p></div></div>
  <div class="arrow" style="height:22px"></div>
  <div class="step o"><div class="num">3</div><div><h3>Reposição = 1 ÷ V por ano</h3><p>Cerca de 8 ônibus novos a cada 100, todo ano</p></div></div>
</div>
<div class="mini">Conta ilustrativa com 100 ônibus: o tamanho da frota de Alvorada não foi divulgado.</div>
""", 3, False))

# 4 — o risco da frota toda nova
def age_svg():
    w, h = 880, 300
    x0, y0, sx, sy = 80, 250, 92, 28
    def P(t, a): return x0 + t * sx, y0 - a * sy
    out = [f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}">']
    # teto
    tx1, ty = P(0, 6); tx2, _ = P(8.4, 6)
    out.append(f'<line x1="{tx1}" y1="{ty}" x2="{tx2}" y2="{ty}" stroke="{ORANGE}" stroke-width="4" stroke-dasharray="12 8"/>')
    out.append(f'<text x="{tx1+6}" y="{ty-12}" font-size="24" font-weight="800" fill="{ORANGE}">teto: 6 anos</text>')
    # eixos
    out.append(f'<line x1="{x0}" y1="{y0}" x2="{P(8.4,0)[0]}" y2="{y0}" stroke="#c9c6ea" stroke-width="3"/>')
    for t in range(0, 9):
        x, _ = P(t, 0)
        out.append(f'<text x="{x}" y="{y0+32}" text-anchor="middle" font-size="22" fill="#6a67a0">{t}</text>')
    out.append(f'<text x="{x0-70}" y="{y0+32}" font-size="22" fill="#6a67a0">ano</text>')
    # sem reposição: 0..7
    a = P(0, 0); b = P(6, 6); c = P(7, 7)
    out.append(f'<polyline points="{a[0]},{a[1]} {b[0]},{b[1]}" fill="none" stroke="{BLUE}" stroke-width="7" stroke-linecap="round"/>')
    out.append(f'<polyline points="{b[0]},{b[1]} {c[0]},{c[1]}" fill="none" stroke="#b9b6e6" stroke-width="6" stroke-dasharray="10 8"/>')
    out.append(f'<circle cx="{c[0]}" cy="{c[1]}" r="10" fill="#b9b6e6"/>')
    out.append(f'<text x="{c[0]+16}" y="{c[1]+8}" font-size="23" fill="#6a67a0">7 sem troca</text>')
    # com 15 trocas no ano 7
    d = P(7, 5.95)
    out.append(f'<polyline points="{b[0]},{b[1]} {d[0]},{d[1]-2}" fill="none" stroke="{NAVY}" stroke-width="7" stroke-linecap="round"/>')
    out.append(f'<circle cx="{d[0]}" cy="{d[1]}" r="11" fill="{NAVY}"/>')
    out.append(f'<text x="{d[0]+40}" y="{d[1]+44}" text-anchor="end" font-size="23" font-weight="800" fill="{NAVY}">5,95 com 15 trocas</text>')
    out.append(f'<text x="{P(1.2,0)[0]}" y="{P(0,3.6)[1]}" font-size="23" fill="{BLUE}" font-weight="700">idade média</text>')
    out.append('</svg>')
    return "".join(out)

slides.append(page(f"""
<div class="kicker">O risco escondido</div>
<h2>Frota toda nova envelhece junta</h2>
<div class="chart">{age_svg()}</div>
<ul class="pts tight">
  <li><i style="background:{BLUE}"></i><div><b>Anos 0 a 6</b><span>Sem trocas, a média sobe 1 ano por ano e bate no teto no 6º&nbsp;ano.</span></div></li>
  <li><i style="background:{NAVY}"></i><div><b>Ano 7: 15 de cada 100 de uma vez</b><span>85 ônibus com 7 anos e 15 novos: 85 × 7 ÷ 100 = 5,95 anos.</span></div></li>
  <li><i style="background:{ORANGE}"></i><div><b>Saída: escalonar as compras</b><span>Planejar a renovação desde o 1º ano evita picos de investimento.</span></div></li>
</ul>
<div class="disc" style="margin-top:34px">No CETMob, esse tema passa por <b>Transporte Público de Passageiros</b>, <b>Planejamento de Transportes</b> e <b>Sistemas Inteligentes de Transporte</b>.</div>
""", 4, False))

# 5 — linha do tempo + CTA
slides.append(page(f"""
<div class="kicker">Próximos passos</div>
<h2>Linha do tempo</h2>
<div class="tl" style="margin-top:44px">
  <div class="ev" style="margin-bottom:34px"><b>09/07/1951</b><span>Fundada a Soul, operadora até hoje</span></div>
  <div class="ev" style="margin-bottom:34px"><b>Abr/2026</b><span>Projeto do Estado para os ônibus metropolitanos também prevê média de 6 anos (hoje 13)</span></div>
  <div class="ev" style="margin-bottom:34px"><b>Ago/2026</b><span>Alvorada publica o edital: 15 anos, frota 0 km, teto de 6 anos</span></div>
  <div class="ev now" style="margin-bottom:34px"><b>16/12/2026</b><span>Licitação homologada: vence a Expresso Charqueadas</span></div>
  <div class="ev tbd" style="margin-bottom:16px"><b>Início da operação</b><span>Sem data oficial</span></div>
</div>
<div class="cta">Que regra de renovação de frota você colocaria num contrato de ônibus? Conta nos comentários.
<div class="src">Fontes: Diário do Transporte (22/08 e 20/12/2026) · Jornal do Comércio (24/08 e 17/12/2026) · Governo do RS (09/04/2026)</div></div>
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
