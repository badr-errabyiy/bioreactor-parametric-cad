# bioreactor-parametric-cad

Parametric 3D bioreactor sizing and CAD automation toolkit for **Two-Stage Anaerobic Digestion (TSAD)** pilot reactors (1:3 volumetric ratio R1/R2), ASME BPVC VIII-1 wall thickness estimation, CadQuery vessel generation, and BOM export.

## Scope

- Cylindrical vessel geometry sizing from working volume, headspace fraction, and aspect ratio ($H/D$).
- ASME BPVC Section VIII Division 1 thin-wall cylindrical shell minimum thickness ($t = \frac{P R}{S E - 0.6 P} + C_A$).
- Parametric CadQuery script (`cad/tsad_vessel_cq.py`) ready for STEP/STL export.
- Strict SI units (`m`, `mm`, `m³`, `Pa`, `kg`).

## Quick Start

```bash
python src/bioreactor_sizing.py
python -m unittest discover -s tests -v
```

## License

MIT License — see [LICENSE](LICENSE).
