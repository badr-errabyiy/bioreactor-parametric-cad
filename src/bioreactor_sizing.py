"""Parametric bioreactor vessel sizing & ASME BPVC VIII-1 wall thickness calculator.

Strict SI units:
- Volume: m^3
- Dimensions: m (with mm helpers for CAD)
- Pressure / stress: Pa
"""

from __future__ import annotations

import math
from dataclasses import dataclass


@dataclass(frozen=True)
class VesselSpec:
    """Computed cylindrical bioreactor vessel dimensions."""

    name: str
    working_volume_m3: float
    total_volume_m3: float
    inner_diameter_m: float
    height_m: float
    min_wall_thickness_m: float


def size_cylindrical_vessel(
    name: str,
    working_volume_m3: float,
    *,
    headspace_fraction: float = 0.20,
    aspect_ratio_h_over_d: float = 2.0,
    design_pressure_pa: float = 2.0e5,  # 2 bar gauge
    allowable_stress_pa: float = 137.9e6,  # SS316L ~20,000 psi
    joint_efficiency: float = 0.85,
    corrosion_allowance_m: float = 0.001,
    min_fab_thickness_m: float = 0.003,
) -> VesselSpec:
    """Size a cylindrical reactor vessel and compute ASME VIII-1 shell thickness."""
    if working_volume_m3 <= 0.0 or not (0.0 <= headspace_fraction < 1.0):
        raise ValueError("Invalid working volume or headspace fraction.")

    total_vol = working_volume_m3 / (1.0 - headspace_fraction)
    # V = (pi/4) * D^2 * H = (pi/4) * aspect_ratio * D^3
    diameter_m = ((4.0 * total_vol) / (math.pi * aspect_ratio_h_over_d)) ** (1.0 / 3.0)
    height_m = aspect_ratio_h_over_d * diameter_m
    radius_m = 0.5 * diameter_m

    denom = allowable_stress_pa * joint_efficiency - 0.6 * design_pressure_pa
    t_asme = (design_pressure_pa * radius_m) / denom + corrosion_allowance_m
    t_final = max(t_asme, min_fab_thickness_m)

    return VesselSpec(
        name=name,
        working_volume_m3=working_volume_m3,
        total_volume_m3=total_vol,
        inner_diameter_m=diameter_m,
        height_m=height_m,
        min_wall_thickness_m=t_final,
    )


def size_tsad_pilot(total_working_volume_m3: float = 0.050, r1_to_r2_ratio: float = 1.0 / 3.0) -> tuple[VesselSpec, VesselSpec]:
    """Size a two-stage TSAD pilot (R1 acidogenic + R2 methanogenic)."""
    v_r1 = total_working_volume_m3 * (r1_to_r2_ratio / (1.0 + r1_to_r2_ratio))
    v_r2 = total_working_volume_m3 - v_r1
    return (
        size_cylindrical_vessel("R1_Hydrogenogenic", v_r1),
        size_cylindrical_vessel("R2_Methanogenic", v_r2),
    )


if __name__ == "__main__":
    r1, r2 = size_tsad_pilot(0.050)
    for v in (r1, r2):
        print(
            f"{v.name}: V_work={v.working_volume_m3*1e3:.2f} L | "
            f"V_tot={v.total_volume_m3*1e3:.2f} L | "
            f"ID={v.inner_diameter_m*1e3:.1f} mm | H={v.height_m*1e3:.1f} mm | "
            f"t_wall={v.min_wall_thickness_m*1e3:.2f} mm"
        )
