"""Gera o post06 (série Ingresso 2027, EXTRA) no template CETMob — 1080x1350."""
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
<div class="kicker">Ingresso 2027 · SiSU</div>
<h1>Quer ser engenheiro de transporte e mobilidade?</h1>
<p class="lead">O CETMob, curso da UERGS e da UFPel em Porto Alegre, tem <b style="color:#fff">40 vagas em 2027</b>, com ingresso pelo SiSU.</p>
<div style="margin-top:60px;display:flex;align-items:center;gap:30px">
<svg width="520" height="250" viewBox="0 0 520 250">
  <rect x="10" y="40" width="420" height="150" rx="34" fill="#3d38a8" stroke="#5b56c4" stroke-width="4"/>
  <g fill="#1b1849"><rect x="44" y="70" width="80" height="60" rx="10"/><rect x="140" y="70" width="80" height="60" rx="10"/><rect x="236" y="70" width="80" height="60" rx="10"/></g>
  <rect x="340" y="70" width="60" height="100" rx="10" fill="#fc8b3f"/>
  <circle cx="100" cy="196" r="26" fill="#1b1849" stroke="#6fb3e3" stroke-width="8"/>
  <circle cx="330" cy="196" r="26" fill="#1b1849" stroke="#6fb3e3" stroke-width="8"/>
  <path d="M440 115 h60 m-22 -22 l22 22 l-22 22" stroke="#fc8b3f" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
</svg></div>
<div class="chips">
  <div class="chip"><b>Inscrições</b><span>19 a 23/01</span></div>
  <div class="chip"><b>Resultado</b><span>29/01</span></div>
</div>
<div class="swipe">Arraste e salve este post →</div>
""", 1, True))

# 2 — o curso
slides.append(page(f"""
<div class="kicker">O curso</div>
<h2>Engenharia de Transporte e Mobilidade</h2>
<p class="lead" style="font-size:32px;margin-top:22px">Bacharelado oferecido em conjunto pela UERGS e pela UFPel, no Campus Central da UERGS, no Centro Histórico de Porto Alegre.</p>
<div class="grid" style="margin-top:34px">
  <div class="card"><div class="big" style="font-size:54px">Noturno</div><p>presencial, pensado também para quem trabalha durante o dia</p></div>
  <div class="card"><div class="big">3.870 <small>h</small></div><p>de carga horária total</p></div>
  <div class="card o"><div class="big">10 <small>semestres</small></div><p>no mínimo, em regime semestral</p></div>
  <div class="card o"><div class="big" style="font-size:54px">Bacharel</div><p>em Engenharia de Transporte e Mobilidade</p></div>
</div>
<div class="note" style="margin-top:28px;font-size:29px">Formação em física, circuitos e programação, planejamento e operação de transportes, sistemas inteligentes, mobilidade sustentável, acessibilidade, segurança viária e logística.</div>
""", 2, False))

# 3 — como entrar
slides.append(page(f"""
<div class="kicker">Como entrar em 2027</div>
<h2>Pelo SiSU, com a nota do Enem</h2>
<div class="flow">
  <div class="step b"><div class="num">1</div><div><h3>Nota do Enem</h3><p>Valem as edições de 2024, 2025 ou 2026, conforme o edital do SiSU</p></div></div>
  <div class="arrow"></div>
  <div class="step b"><div class="num">2</div><div><h3>Inscrição no SiSU</h3><p>De 19 a 23/01, com conta gov.br, em acessounico.mec.gov.br/sisu</p></div></div>
  <div class="arrow"></div>
  <div class="step"><div class="num">3</div><div><h3>Escolha o curso</h3><p>Engenharia de Transporte e Mobilidade, noturno: há vagas pela UFPel e pela UERGS</p></div></div>
  <div class="arrow"></div>
  <div class="step o"><div class="num">4</div><div><h3>Resultado e lista de espera</h3><p>Resultado em 29/01; lista de espera de 29/01 a 02/02</p></div></div>
</div>
<div class="note" style="margin-top:34px">Vagas, ações afirmativas, documentos e matrícula: conforme o edital de cada universidade.</div>
""", 3, False))

# 4 — onde ler as regras
slides.append(page(f"""
<div class="kicker">Fontes oficiais</div>
<h2>Onde ler as regras</h2>
<ul class="pts">
  <li><i style="background:{BLUE}"></i><div><b>SiSU (MEC)</b><span>acessounico.mec.gov.br/sisu</span></div></li>
  <li><i style="background:{NAVY}"></i><div><b>Enem (Inep)</b><span>gov.br/inep</span></div></li>
  <li><i style="background:{ORANGE}"></i><div><b>UFPel: editais do SiSU</b><span>wp.ufpel.edu.br/sisu</span></div></li>
  <li><i style="background:{ORANGE}"></i><div><b>UERGS: Ingresso 2027</b><span>uergs.edu.br/ingresso2027</span></div></li>
</ul>
<div class="disc">Valem sempre as regras do <b>edital oficial</b> da universidade escolhida. Leia antes de se inscrever.</div>
""", 4, False))

# 5 — datas + CTA
slides.append(page(f"""
<div class="kicker">Anote as datas</div>
<h2>SiSU 2027</h2>
<div class="tl">
  <div class="ev"><b>18/01</b><span>Resultado do Enem 2026</span></div>
  <div class="ev now"><b>19 a 23/01</b><span>Inscrições no SiSU, até 23h59 do dia 23</span></div>
  <div class="ev now"><b>29/01</b><span>Resultado da chamada regular</span></div>
  <div class="ev"><b>29/01 a 02/02</b><span>Manifestação de interesse na lista de espera</span></div>
  <div class="ev tbd"><b>Matrícula</b><span>Datas e documentos nos editais da UFPel e da UERGS</span></div>
</div>
<div class="cta">Salve e mande para quem vai fazer o SiSU. Dúvidas? Chama a gente no direct.
<div class="src">Fontes: Edital SESu/MEC nº 98/2026 (DOU de 18/12/2026) · UFPel (wp.ufpel.edu.br/sisu) · UERGS (uergs.edu.br/ingresso2027)</div></div>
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
