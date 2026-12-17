# LunaTwin

A lunar wireless digital twin for the lunar south pole: LOLA terrain, Sionna RT
ray tracing, lunar orbital dynamics and time-varying channel replay for
open-source 5G and positioning, navigation and timing (PNT) experiments, with
Colosseum 2.0 as the long-term emulation target.

This repository holds the MSc thesis project described in
[`docs/proposal/LunaTwin_MSc_Proposal.tex`](docs/proposal/LunaTwin_MSc_Proposal.tex)
(PDF next to it). The work plan follows milestones M0–M6 of the proposal; each
milestone is a GitHub milestone, and its acceptance gate is stated in the
corresponding issue.

## Starting point

The `lunatwin` package is copied from LunaCov
([NUWiNS/lunacov](https://github.com/NUWiNS/lunacov), `lunarcomms/twin`,
release `v1.1.0-aero2027`, commit `9a898dd`):

| Module | Content |
|---|---|
| `lunatwin/mesh.py` | DEM tile to triangle mesh, lowered by the lunar curvature (spherical cap), PLY writer |
| `lunatwin/materials.py` | Regolith radio material (permittivity, conductivity) for Sionna RT |
| `lunatwin/dielectric.py` | Regolith dielectric model (Olhoeft permittivity, Siegler loss tangent, Fresnel coefficients) |
| `lunatwin/rt.py` | Sionna scene assembly, ray tracing, CIR to taps |
| `lunatwin/taps.py` | `LinkTaps` container in the LunaCov tap convention, JSON writer |

From here on the package evolves independently of LunaCov. The analytic
LunaCov planner (two-ray, Deygout) is not copied; use the LunaCov release above
as the cross-check reference (proposal, M3).

## Setup

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

The tests cover the stages that run without Sionna (mesh, material, scene XML,
CIR conversion). Ray tracing needs a pinned Sionna RT install and a GPU; pin the
exact versions in M0.

## Working practice

- One branch and pull request per task; reference the milestone issue.
- Record software versions, data sources and checksums for every result
  (`docs/provenance.md`).
- Separate computational reproducibility, cross-validation between models, and
  validation against measurements: they are not equivalent.

## License

MIT (see `LICENSE`), including the code inherited from LunaCov.
