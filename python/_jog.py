"""Letras das figuras do Paper 3 pela regra do *Journal of Geodesy*: Helvetica ou Arial, 8–12 pt
no tamanho IMPRESSO (*Artwork and Illustrations Guidelines → Figure Lettering*).

⚠️ **O tamanho só é real se a figura não for escalada.** Ela grava-se a `LARGURA_IN`, que é a
largura do texto do `docs/build_pdf.sh` (carta, margens de 1 in: `6,5 in`), e SEM
`bbox_inches="tight"`, que mudaria a largura. O `\\pandocbounded` do pandoc só reduz o que
excede o texto, logo a figura entra a `1:1` e um rótulo de 8 pt imprime-se a 8 pt. Na
composição da revista, a figura de página inteira mede `174 mm` (`6,85 in`): amplia `5 %`.

Família: Helvetica, depois Arial (que não tem o `⁻`), e só por último
DejaVu Sans, com aviso — a figura sai, mas fora da regra, e diz-o.
"""
from __future__ import annotations

LARGURA_IN = 6.5
MIN_PT = 8.0


def estilo() -> list[str]:
    """Põe o estilo e devolve as famílias usadas. Chamar ANTES de criar a figura."""
    import matplotlib.pyplot as plt
    from matplotlib import font_manager as fm

    nomes = {f.name for f in fm.fontManager.ttflist}
    # Helvetica primeiro: uma família só no texto e na matemática (a Arial não tem o `⁻`)
    familia = [n for n in ("Helvetica", "Arial") if n in nomes]
    if not familia:
        print("⚠️  nem Arial nem Helvetica instaladas — a figura sai em DejaVu Sans, FORA da "
              "regra do Journal of Geodesy.")
    familia.append("DejaVu Sans")
    # o mathtext não tem recuo por glifo: um rótulo com `$…$` compõe-se TODO na fonte matemática
    mat = familia[0]
    plt.rcParams.update({
        "font.family": "sans-serif", "font.sans-serif": familia,
        "mathtext.fontset": "custom", "mathtext.rm": mat,
        "mathtext.it": f"{mat}:italic", "mathtext.bf": f"{mat}:bold",
        "mathtext.sf": mat,
        # TrueType embutida (42) em vez de Type 3: texto editável e pesquisável no EPS/PDF
        "pdf.fonttype": 42, "ps.fonttype": 42,
    })
    return familia


def confere(fig) -> None:
    """Reprova texto abaixo de `MIN_PT` ou figura fora da largura impressa."""
    from matplotlib.text import Text
    larg = fig.get_size_inches()[0]
    assert abs(larg - LARGURA_IN) < 1e-9, f"figura com {larg} in, devia ter {LARGURA_IN}"
    pequenos = [(t.get_text()[:30], t.get_fontsize()) for t in fig.findobj(Text)
                if t.get_text().strip() and t.get_visible() and t.get_fontsize() < MIN_PT]
    assert not pequenos, f"texto abaixo de {MIN_PT} pt: {pequenos}"
