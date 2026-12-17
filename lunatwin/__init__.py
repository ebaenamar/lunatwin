"""
lunatwin
========
LunaTwin: a Sionna RT digital twin of lunar terrain. A LOLA DEM tile becomes a
spherical-cap mesh with a regolith radio material, and each traced link is
returned as a :class:`~lunatwin.taps.LinkTaps` object in the LunaCov tap
convention (gains relative to the free-space direct ray, excess delays).

Origin: copied from LunaCov (NUWiNS/lunacov, ``lunarcomms/twin``, release
v1.1.0-aero2027, commit 9a898dd). The structure follows BostonTwin
(wineslab/boston_twin), with terrain in place of buildings. The Sionna ray trace
is isolated in ``rt.LunarTwin.load`` / ``link_cir`` (lazy import); mesh,
material, scene XML and CIR-to-taps conversion run without Sionna.

Usage
-----
>>> from lunatwin import LunarTwin
>>> tw = LunarTwin(dem, pixel_size_m=5.0)
>>> tw.build("scene_out", stride=2)      # DEM -> mesh + scene (no Sionna)
>>> tw.load(freq_hz=2.5e9)               # needs Sionna RT
>>> lk = tw.link_taps(tx_xyz, rx_xyz, 2.5e9)
"""

from .materials import regolith_material_params
from .mesh import dem_to_mesh, write_ply
from .rt import LunarTwin, sionna_cir_to_linktaps, write_mitsuba_scene
from .taps import LinkTaps, save_json

__all__ = [
    "LunarTwin",
    "LinkTaps",
    "save_json",
    "dem_to_mesh",
    "write_ply",
    "regolith_material_params",
    "sionna_cir_to_linktaps",
    "write_mitsuba_scene",
]
