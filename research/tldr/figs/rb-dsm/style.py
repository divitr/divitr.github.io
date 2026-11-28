from __future__ import annotations

import figgleton as fig
from figgleton.style.candidates import OKABE_2026

style = fig.stylesheet("rbdsm-web", base="2026.2")
style.palette(OKABE_2026)

style.tokens(teal="#3a8a8a", navy="#1f3b4d", slate="#6b7f8a", rust="#b5651d",
             ink="#2b2b2e", theory="#2b2b2e", refline="#888888",
             projection="#888888", manifold="#1f3b4d", tangent_guide="#6b7f8a", rb="#3a8a8a", raw="#b5651d")

EDGE = dict(mec="#000000", mew=0.6)

style.role("noisy", color="navy", ls="-", marker="o", z=3.0, ms=6.0, elw=1.0, capsize=0.0, alpha=1.0, **EDGE)
style.role("smooth", color="teal", ls="-", marker="o", z=3.0, ms=6.0, elw=1.0, capsize=0.0, alpha=1.0, **EDGE)
style.role("noisy_theory", color="navy", ls=":", marker=None, z=1.0, lw=1.2, alpha=0.85)
style.role("smooth_theory", color="teal", ls=":", marker=None, z=1.0, lw=1.2, alpha=0.85)
style.role("raw", color="rust", ls="-", marker="o", z=4.0, lw=1.4, ms=5.0, mec="#000000", mew=0.5, alpha=1.0,
           band=0.16)
style.role("rb", color="teal", ls="-", marker="o", z=5.0, lw=1.4, ms=5.0, mec="#000000", mew=0.5, alpha=1.0,
           band=0.16)
style.role("truth", color="ink", ls="-", marker=None, z=6.0, lw=1.5, alpha=1.0)
