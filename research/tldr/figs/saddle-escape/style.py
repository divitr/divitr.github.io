from __future__ import annotations

import figgleton as fig
from figgleton.style.candidates import OKABE_2026

style = fig.stylesheet("saddle-web", base="2026.2")
style.palette(OKABE_2026)

NAVY = "#1b4f72"
BLUE = "#2e86c1"
TEAL = "#148f77"
GREEN = "#45b39d"
MINT = "#a9dfbf"
PURPLE = "#7d3c98"
DEEP_PURPLE = "#4a235a"
CHARCOAL = "#2c3e50"
MID_GRAY = "#66717e"

DEPTH_COLORS = (MINT, GREEN, TEAL, BLUE, NAVY, DEEP_PURPLE)

THEORY = {"lw": 1.5, "alpha": 0.82, "z": 3.0}
OBSERVATION = {"ms": 4.5, "mew": 0.0, "alpha": 0.88, "elw": 0.8, "capsize": 0.0, "z": 6.0}

style.tokens(navy=NAVY, blue=BLUE, teal=TEAL, green=GREEN, mint=MINT, purple=PURPLE,
             deep_purple=DEEP_PURPLE, charcoal=CHARCOAL, mid_gray=MID_GRAY,
             theory=CHARCOAL, refline=CHARCOAL)

style.role("observed", color="ink", ls="-", marker="o", z=6.0,
           forms={"point": OBSERVATION, "errorbar": OBSERVATION, "line": THEORY})
style.role("theory", color="charcoal", ls="-", marker=None, z=3.0, forms={"line": THEORY})

style.series("theory", "theory", "theory")
style.series("exact agreement", "theory", "exact agreement")
style.series("prediction", "theory", "prediction")
for r, c in enumerate(DEPTH_COLORS, start=1):
    style.series(f"$r={r}$", "observed", color=c)
style.series("MNIST", "observed", "MNIST", color=NAVY)
style.series("CIFAR-10", "observed", "CIFAR-10", color=TEAL)
