"""Sparse tap-delay-line representation of one link (LinkTaps).

Copied from LunaCov (lunarcomms/export/taps.py, release v1.1.0-aero2027,
commit 9a898dd) so that LunaTwin channels keep the LunaCov tap convention:
gains relative to the free-space direct ray, excess delays from the first
arrival, absolute scale in ``fspl_direct_db``. Only the container and the
JSON writer are copied; the analytic LunaCov link model stays in LunaCov.
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field

import numpy as np

# Colosseum MCHEM delay grid, used as the default tap-merging resolution.
MCHEM_TAP_RESOLUTION_S = 10e-9




@dataclass
class LinkTaps:
    """Sparse tap-delay-line description of one Tx->Rx surface link.

    delays_s / gains : excess delay (s, direct ray = 0) and complex amplitude
        RELATIVE to the free-space direct ray at the same 3-D distance.
    los : True if the straight ray clears the terrain profile.
    fspl_direct_db : free-space loss of the direct 3-D distance (absolute
        scale; total PL of tap i = fspl_direct_db - 20*log10|gains[i]|).
    meta : geometry and model bookkeeping.
    """

    delays_s: np.ndarray
    gains: np.ndarray
    los: bool
    fspl_direct_db: float
    meta: dict = field(default_factory=dict)

    @property
    def gains_db(self) -> np.ndarray:
        """Tap magnitudes in dB (relative to the free-space direct ray)."""
        mag = np.maximum(np.abs(self.gains), 1e-12)
        return 20.0 * np.log10(mag)

    def collapsed(self, resolution_s: float = MCHEM_TAP_RESOLUTION_S) -> "LinkTaps":
        """Merge taps closer than ``resolution_s`` by complex summation.

        This is where the two-ray pair (excess delay ~ns) becomes one complex
        tap whose magnitude carries the interference null structure.
        """
        order = np.argsort(self.delays_s)
        d_sorted = np.asarray(self.delays_s, dtype=float)[order]
        g_sorted = np.asarray(self.gains, dtype=complex)[order]
        out_d: list[float] = []
        out_g: list[complex] = []
        for d, g in zip(d_sorted, g_sorted):
            if out_d and (d - out_d[-1]) < resolution_s:
                # merge into the current bin; keep power-weighted delay
                w0, w1 = abs(out_g[-1]) ** 2, abs(g) ** 2
                tot = w0 + w1
                if tot > 0:
                    out_d[-1] = (out_d[-1] * w0 + d * w1) / tot
                out_g[-1] = out_g[-1] + g
            else:
                out_d.append(float(d))
                out_g.append(complex(g))
        return LinkTaps(
            delays_s=np.asarray(out_d),
            gains=np.asarray(out_g),
            los=self.los,
            fspl_direct_db=self.fspl_direct_db,
            meta={**self.meta, "collapsed_resolution_s": resolution_s},
        )



def save_json(links: LinkTaps | list[LinkTaps], path: str) -> None:
    """Plain-JSON dump (delays, complex gains as [re, im], meta)."""
    def one(lk: LinkTaps) -> dict:
        return {
            "delays_s": np.asarray(lk.delays_s, dtype=float).tolist(),
            "gains_re_im": [[float(g.real), float(g.imag)] for g in lk.gains],
            "los": bool(lk.los),
            "fspl_direct_db": float(lk.fspl_direct_db),
            "meta": {mk: (list(mv) if isinstance(mv, tuple) else mv)
                     for mk, mv in lk.meta.items()},
        }

    payload = one(links) if isinstance(links, LinkTaps) else [one(x) for x in links]
    with open(path, "w") as f:
        json.dump(payload, f, indent=2)



__all__ = ["LinkTaps", "save_json", "MCHEM_TAP_RESOLUTION_S"]
