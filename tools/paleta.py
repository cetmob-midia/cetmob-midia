"""Rotação quinzenal do fundo do Instagram CETMob, sempre dentro da paleta da marca.

A cada quinzena (dias 1–15 e 16–fim do mês) o tema muda, num ciclo de 4 temas (2 meses).
Só mudam os FUNDOS. Títulos, destaques, barras da marca e logos continuam iguais.

Uso:
    from paleta import tema            # nos scripts de carrossel (sys.path já inclui tools/)
    T = tema()                          # tema de hoje (America/Sao_Paulo)
    T = tema("2027-01-05")              # tema de uma data específica

    python3 tools/paleta.py             # mostra o tema de hoje e o calendário das próximas quinzenas
"""
import datetime as _dt
import sys

try:
    from zoneinfo import ZoneInfo
    _TZ = ZoneInfo("America/Sao_Paulo")
except Exception:  # pragma: no cover
    _TZ = None

# Paleta oficial (GUIA_EDITORIAL.md)
NAVY, BLUE, ORANGE, INK, PAPER = "#2c2793", "#3488c1", "#fc8b3f", "#1b1849", "#f6f5fb"

# escuro: fundo dos slides/cenas escuros (CSS: cor ou degradê)
# escuro_solido: cor única equivalente, para elementos que "furam" o fundo (ex.: miolo dos marcadores do Reel)
# claro: fundo dos slides claros
TEMAS = [
    {"id": "A", "nome": "Marinho + Papel",
     "escuro": NAVY, "escuro_solido": NAVY, "claro": PAPER},
    {"id": "B", "nome": "Noite + Névoa azul",
     "escuro": INK, "escuro_solido": INK, "claro": "#edf4fa"},  # névoa = azul #3488c1 a ~9% sobre branco
    {"id": "C", "nome": "Marinho-azul + Areia",
     "escuro": f"linear-gradient(165deg, {NAVY} 0%, {NAVY} 50%, {BLUE} 150%)",  # marinho que clareia para o azul embaixo (só cores da paleta)
     "escuro_solido": NAVY, "claro": "#fff4ec"},  # areia = laranja #fc8b3f a ~9% sobre branco
    {"id": "D", "nome": "Noite + Papel",
     "escuro": INK, "escuro_solido": INK, "claro": PAPER},
]


def _hoje():
    return _dt.datetime.now(_TZ).date() if _TZ else _dt.date.today()


def quinzena(d):
    """Índice absoluto da quinzena (cresce 1 a cada meia-mês)."""
    return d.year * 24 + (d.month - 1) * 2 + (1 if d.day > 15 else 0)


def tema(data=None):
    """Tema da quinzena. Âncora: 2ª quinzena de dez/2026 = tema A (o visual usado até então)."""
    if data is None:
        import os
        env = os.environ.get("CETMOB_TEMA_DATA")  # força uma data (prévias, testes)
        d = _dt.date.fromisoformat(env) if env else _hoje()
    elif isinstance(data, str):
        d = _dt.date.fromisoformat(data)
    else:
        d = data
    t = dict(TEMAS[(quinzena(d) + 1) % len(TEMAS)])
    t["data"] = d.isoformat()
    return t


def css_reel(t=None):
    """CSS a injetar no HTML do Reel para aplicar o fundo do tema."""
    t = t or tema()
    return (f"html, body {{ background: {t['escuro']} !important; }}\n"
            f".st i {{ background: {t['escuro_solido']} !important; }}\n")


if __name__ == "__main__":
    base = _dt.date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else _hoje()
    t = tema(base)
    print(f"Hoje ({base:%d/%m/%Y}): tema {t['id']} – {t['nome']}")
    print(f"  escuro: {t['escuro']}\n  claro:  {t['claro']}\n")
    print("Próximas quinzenas:")
    d = base.replace(day=1 if base.day <= 15 else 16)
    for _ in range(8):
        t = tema(d)
        fim = 15 if d.day == 1 else ((d.replace(day=28) + _dt.timedelta(days=4)).replace(day=1) - _dt.timedelta(days=1)).day
        print(f"  {d:%d/%m/%Y}–{fim:02d}/{d:%m}: {t['id']} – {t['nome']}")
        d = d.replace(day=16) if d.day == 1 else (d.replace(day=28) + _dt.timedelta(days=4)).replace(day=1)
