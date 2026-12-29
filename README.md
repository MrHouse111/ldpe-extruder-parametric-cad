# LDPE Extruder Plant - Python Parametric ISO A0 Technical Schematic Generator

Deterministic Python engineering tool (`ReportLab` + `Pillow`) that programmatically composes, scales, dimensions, and outputs plotter-ready **ISO A0 Landscape (`1189 x 841 mm`) vector-framed PDF technical schematics** for industrial Low-Density Polyethylene (`LDPE`) extrusion, pelletizing, and regranulate homogenization lines.

Developed out of direct industrial experience managing polymer extrusion machinery, hydraulic presses, and thermoplastic regranulation lines as Head of Production.

![ISO A0 Technical Schematic Preview - LDPE Extrusion and Regranulation Plant](preview.png)

---

## 1. Industrial & Engineering Context

In small and mid-sized polymer processing facilities, plant floor modifications (such as pairing a primary screw extruder with an inline water-cooling trough, strand pelletizer, cyclone dryer, and vertical homogenization silo) frequently require clean **A0 shop-floor assembly drawings (`1189 x 841 mm`)** with accurate Central European / Serbian technical nomenclature, standardized ISO title blocks, and zone callouts.

Manual CAD re-layout whenever machine sub-assemblies or process images are updated is repetitive and error-prone. `generate_drawing.py` automates sheet composition in pure Python by combining:

1. **Vector ISO Sheet Geometry (`ReportLab` PDF Canvas):** Draws crisp, resolution-independent outer sheet borders, coordinate grid zones, partition dividers, dimension callouts, technical parameter tables, and a standardized `42 mm` engineering title block (` Zaglavlje`).
2. **Aspect-Locked High-Resolution Raster Viewport Fitting (`Pillow` + `ImageReader`):** Computes exact bounding boxes in millimeters/points for three synchronized equipment views so high-resolution mechanical elevations never stretch, clip, or downsample prematurely prior to A0 plotting.
3. **Embedded TrueType Unicode Typography:** Subsets and embeds TrueType font outlines (`Arial` / `DejaVuSans`) directly into the PDF stream, guaranteeing exact rendering of Serbian and Central European technical characters (`č, ć, š, ž, đ`) across Windows, Linux, and industrial print RIPs.

---

## 2. ISO A0 Sheet Partitioning & Coordinate Geometry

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
|  |   Barrel Heating Zones & Drive Unit  |   Silo with Pneumatic Feed Line      |  |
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

## 3. Repository Contents

```text
ldpe-extruder-parametric-cad/
|-- README.md                         # Engineering specification & usage guide
|-- generate_drawing.py               # 347-line parametric A0 PDF sheet generator
|-- Ekstruzijska_linija_LDPE_A0.pdf   # Compiled plotter-ready ISO A0 PDF schematic
|-- preview.png                       # Full-sheet rasterized inspection preview
`-- requirements.txt                  # Python package dependencies (ReportLab, Pillow)
```

---

## 4. Installation & Reproduction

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

Place your three sub-assembly elevation images inside the working directory (or point `LDPE_CAD_ASSETS_DIR` to an external asset folder) and run:

```bash
# Optional custom asset directory override
export LDPE_CAD_ASSETS_DIR=/path/to/elevation_assets

# Generate A0 PDF output
python generate_drawing.py
```

### Headless Linux / CI Plotter Notes

By default on Windows workstations, `generate_drawing.py` registers `arial.ttf` and `arialbd.ttf` from `C:\Windows\Fonts`. When running inside headless Linux containers or CI workers:

1. Install `fonts-dejavu-core` (for example, `apt-get install -y fonts-dejavu-core`).
2. Point `FONT_DIR` to `/usr/share/fonts/truetype/dejavu` (`DejaVuSans.ttf` and `DejaVuSans-Bold.ttf`).
3. Because `ReportLab` embeds subsetted TrueType vector outlines directly into the PDF stream, all title-block borders, callout labels, and Central European diacritics remain sharp at `300+ DPI` large-format plotter output.

---

## Author

**Dusan Balesevic**  
AI & Security Systems Engineer | Former Head of Polymer Extrusion Production  
Developer & Security Handle: `Mark House` / `@MrHouse111`  
- Portfolio: [https://dusan-balesevic.vercel.app](https://dusan-balesevic.vercel.app)  
- Contact: [dusanbalesevic7@gmail.com](mailto:dusanbalesevic7@gmail.com)
