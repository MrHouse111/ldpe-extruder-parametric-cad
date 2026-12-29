# LDPE Extruder Plant - Python Parametric ISO A0 Technical Schematic Generator & Field Commissioning Case Study

Deterministic Python engineering tool (`ReportLab` + `Pillow`) that programmatically composes, scales, dimensions, and outputs plotter-ready **ISO A0 Landscape (`1189 x 841 mm`) vector-framed PDF technical schematics** for industrial Low-Density Polyethylene (`LDPE`) extrusion, hot die-face pelletizing, and regranulate homogenization lines.

This repository pairs software-based schematic automation with a **real-world mechanical reconstruction, machining, thermal calibration, and live commissioning project** executed on an operational LDPE regranulation line in Nova Pazova, Serbia.

![ISO A0 Technical Schematic Preview - LDPE Extrusion and Regranulation Plant](preview.png)

---

## 1. Field Reconstruction & Commissioning Case Study

| Field | Project Record |
| :--- | :--- |
| **Engineering Collaboration** | Independent engineering partner (individual contractor) collaborating with **[Mikra Plus](https://mikica-ravilic.vercel.app/)** (engineer Mikica) on ISO A0 technical drawings, mechanical execution, and joint commissioning |
| **Client Facility** | **BRACA VUKOVIC DOO NOVA PAZOVA** |
| **Legal Representative** | Vladimir Vukovic |
| **Plant Address** | Karadjordjeva 103, 22330 Nova Pazova, Serbia |
| **Company Registry Info** | MB: `20325046` · PIB: `105261510` |
| **Execution Window** | October 28 to November 4 (plus 2 additional commissioning stabilization days) |
| **Process Target** | Reconstruction, thermal tuning, and live startup of an LDPE polyethylene regranulation line |

### Executed Mechanical, Workshop & Thermal Engineering Scope

1. **Hot Die-Face Pelletizer Head Modification:** Complete disassembly, precision machining, and structural rework of the hot cutter head housing (`glava tople seckalice`), including fabrication and alignment of new external mounting brackets for rigid vibration-free operation.
2. **Conical Reducer & Lower Blower Serviceability Rework:** Custom fabrication of a metallic conical transition reducer (`r160 / r190 mm`), paired with structural modification of the lower cooling/conveying blower housing and support legs to allow rapid screen replacement (`zamena sita`) without tearing down the upstream assembly.
3. **Silo Support Frame & Pneumatic Pipeline Layout:** Fabrication of the load-bearing steel support stand for the vertical homogenization/storage silo and mechanical routing preparation for the `Ø 110 mm` pneumatic pellet-conveying pipeline (`fi 110`).
4. **5-Zone Thermal Calibration & Live Production Startup:** Calibration of all **5 barrel heating zones across the `110 °C to 135 °C` operating envelope** for LDPE melt stability, followed by live line commissioning producing uniform, **non-agglomerating (zero-sticking) LDPE granules**, verified across two additional stabilization shifts.

*(Project records include complete technical documentation, field photo/video logs of the running line, and the plotter-ready ISO A0 schematic contained in this repository.)*

---

## 2. Software Engineering Context (`generate_drawing.py`)

In small and mid-sized polymer processing facilities, plant floor modifications (pairing a primary screw extruder with an inline hot die-face cutter, blower reducer, pneumatic line, and homogenization silo) frequently require clean **A0 shop-floor assembly drawings (`1189 x 841 mm`)** with accurate Central European / Serbian technical nomenclature, standardized ISO title blocks, and zone callouts.

`generate_drawing.py` automates sheet composition in pure Python by combining:

1. **Vector ISO Sheet Geometry (`ReportLab` PDF Canvas):** Draws crisp, resolution-independent outer sheet borders, coordinate grid zones, partition dividers, dimension callouts, technical parameter tables, and a standardized `42 mm` engineering title block.
2. **Aspect-Locked High-Resolution Raster Viewport Fitting (`Pillow` + `ImageReader`):** Computes exact bounding boxes in millimeters/points for three synchronized equipment views so mechanical elevations never stretch, clip, or downsample prematurely prior to A0 plotting.
3. **Embedded TrueType Unicode Typography:** Subsets and embeds TrueType font outlines (`Arial` / `DejaVuSans`) directly into the PDF stream, guaranteeing exact rendering of Serbian and Central European technical characters across Windows, Linux, and industrial print RIPs.

---

## 3. ISO A0 Sheet Partitioning & Coordinate Geometry

The script targets standard **ISO 216 A0 Landscape** (`1189 mm x 841 mm`, equivalent to `3370.39 pt x 2383.94 pt` at `72 pt/inch`) with a `10 mm` perimeter margin and a `42 mm` bottom title-block band:

```text
+-----------------------------------------------------------------------------------+
| 10 mm Margin                                                        1189 x 841 mm |
|  +-----------------------------------------------------------------------------+  |
|  |                                                                             |  |
|  |   UPPER VIEWPORT (57% of drawable height)                                   |  |
|  |   Complete LDPE Extrusion, Cooling, Pelletizing & Conveying Line            |  |
|  |   Native Input Resolution: 2752 x 1536 px (RGBA)                            |  |
|  |                                                                             |  |
|  +--------------------------------------+--------------------------------------+  |
|  |                                      |                                      |  |
|  |   LOWER-LEFT VIEWPORT (52% width)    |   LOWER-RIGHT VIEWPORT (48% width)   |  |
|  |   Primary Single-Screw LDPE Extruder |   Vertical Homogenization & Storage  |  |
|  |   5 Heating Zones (110 - 135 C)      |   Silo & fi 110 Pneumatic Feed Line  |  |
|  |   Native Input: 1524 x 704 px (RGB)  |   Native Input: 1527 x 704 px (RGB)  |  |
|  |                                      |                                      |  |
|  +--------------------------------------+--------------------------------------+  |
|  |   ISO ENGINEERING TITLE BLOCK (Height: 42 mm)                               |  |
|  |   Project Name | Scale | Drawing Number | Material (LDPE) | Author & Date   |  |
|  +-----------------------------------------------------------------------------+  |
+-----------------------------------------------------------------------------------+
```

### Key Layout Constants (`generate_drawing.py`)

| Constant | Value | Engineering Purpose |
| :--- | :--- | :--- |
| `PW_MM`, `PH_MM` | `1189`, `841` | Exact ISO A0 landscape width and height in millimeters. |
| `MARGIN_MM` | `10` | Outer plotter clamping margin around the vector frame. |
| `TB_H_MM` | `42` | Reserved vertical height for the unified ISO title block and revision metadata. |
| `TOP_FRAC` | `0.57` | Allocates 57% of available vertical workspace to the full-line longitudinal elevation. |
| `BOT_SPLIT` | `0.52` | Splits the lower detail band 52% / 48% between the screw extruder and the storage silo. |

---

## 4. Repository Contents

```text
ldpe-extruder-parametric-cad/
|-- README.md                         # Field commissioning case study & schematic docs
|-- generate_drawing.py               # 347-line parametric A0 PDF sheet generator
|-- Ekstruzijska_linija_LDPE_A0.pdf   # Compiled plotter-ready ISO A0 PDF schematic
|-- preview.png                       # Full-sheet rasterized inspection preview
`-- requirements.txt                  # Python package dependencies (ReportLab, Pillow)
```

---

## 5. Installation & Reproduction

### Prerequisites
- **Python** `>= 3.9`
- `reportlab >= 4.0.0`
- `Pillow >= 10.0.0`

### Running Locally
```bash
git clone https://github.com/MrHouse111/ldpe-extruder-parametric-cad.git
cd ldpe-extruder-parametric-cad
pip install -r requirements.txt
```

Place your three sub-assembly elevation images inside the working directory (or set `LDPE_CAD_ASSETS_DIR`) and run:

```bash
export LDPE_CAD_ASSETS_DIR=/path/to/elevation_assets
python generate_drawing.py
```

### Headless Linux / CI Plotter Notes
By default on Windows workstations, `generate_drawing.py` registers `arial.ttf` and `arialbd.ttf` from `C:\Windows\Fonts`. Inside headless Linux containers or CI workers, install `fonts-dejavu-core` and point `FONT_DIR` to `/usr/share/fonts/truetype/dejavu` (`DejaVuSans.ttf` and `DejaVuSans-Bold.ttf`). Vector borders, tables, and Central European glyphs remain sharp at `300+ DPI` plotter output.

---

## Author

**Dusan Balesevic**  
AI & Security Systems Engineer | Polymer Extrusion & Industrial Process Specialist  
Developer & Security Handle: `Mark House` / `@MrHouse111`  
- Portfolio: [https://dusan-balesevic.vercel.app](https://dusan-balesevic.vercel.app)  
- Contact: [dusanbalesevic7@gmail.com](mailto:dusanbalesevic7@gmail.com)
