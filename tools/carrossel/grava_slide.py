"""Grava um SLIDE ANIMADO de carrossel (MP4 1080x1350, 30 fps, H.264 + trilha AAC silenciosa).

Uso: python3 tools/carrossel/grava_slide.py <slide.html> <saida.mp4> [duracao_s=6.5] [escuro|claro]

O HTML precisa ter uma função global render(t) (t em segundos), como em slide_animado_exemplo.html.
O fundo do tema da quinzena (tools/paleta.py) é aplicado automaticamente: 'escuro' (padrão) ou 'claro'.
Também grava <saida>_ultimo.png (último quadro) para conferência.
"""
import asyncio, pathlib, subprocess, sys
from playwright.async_api import async_playwright

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from paleta import tema

HTML, OUT = pathlib.Path(sys.argv[1]).resolve(), pathlib.Path(sys.argv[2]).resolve()
DUR = float(sys.argv[3]) if len(sys.argv) > 3 else 6.5
FUNDO = sys.argv[4] if len(sys.argv) > 4 else "escuro"
FPS = 30
T = tema()
print(f"Tema da quinzena: {T['id']} – {T['nome']} (fundo {FUNDO})", flush=True)

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        await pg.goto(HTML.as_uri())
        await pg.add_style_tag(content=f"html, body {{ background: {T[FUNDO]} !important; }}")
        await pg.wait_for_timeout(600)
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
                               "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-map", "0:v", "-map", "1:a",
                               "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS),
                               "-c:a", "aac", "-shortest", "-movflags", "+faststart", str(OUT)], stdin=subprocess.PIPE)
        for i in range(round(DUR * FPS)):
            await pg.evaluate(f"render({i / FPS})")
            ff.stdin.write(await pg.screenshot(type="jpeg", quality=92))
        await pg.screenshot(path=str(OUT.with_name(OUT.stem + "_ultimo.png")))
        ff.stdin.close()
        rc = ff.wait()
        await b.close()
    print("ok" if rc == 0 else "ERRO no ffmpeg")

asyncio.run(main())
