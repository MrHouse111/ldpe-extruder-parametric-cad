# LDPE Extruder Line - Python Parametric A0 Technical Schematic Generator

Inženjerski Python alat za automatsko slaganje, vektorizovano kotiranje, iscrtavanje zaglavlja (ISO tehnički pečat) i generisanje **A0 Landscape (`1189 x 841 mm`) PDF tehničkih crteža** za industrijsko postrojenje ekstruzije i regranulacije LDPE termoplastičnih masa.

Projekat je nastao iz direktne inženjerske prakse rukovođenja fabričkom proizvodnjom polimera i ekstruzionim linijama u industriji plastike.

![Pregled A0 tehničkog nacrta LDPE linije](preview.png)

---

## Tehničke Funkcionalnosti (`generate_drawing.py`)

- **A0 ISO Inženjerski Raspored (`1189 x 841 mm`):** Precizna vektorska podela lista u tri tehničke zone sa spoljnim okvirom, koordinatnom mrežom i standardizovanim mašinskim zaglavljem (`Title Block`).
- **Tri Sinhronizovana Prikaza Postrojenja:**
  1. Gornja zona: Kompletna tehnološka linija za ekstruziju, hlađenje i granulaciju LDPE mase.
  2. Donja leva zona: Glavni pužni ekstruder sa termodinamičkim zonama grejanja i pogonskim sklopom.
  3. Donja desna zona: Silos za homogenizaciju, doziranje i skladištenje regranulata.
- **Vektorska Tipografija sa Punom Podrškom za Srpsku Latinicu:** Automatska registracija TrueType fontova u `ReportLab` PDF motoru i skaliranje rezolucije rasterskih i vektorskih slojeva bez gubitka oštrine pri štampi velikog formata.

## Sadržaj Repozitorijuma

- [`generate_drawing.py`](generate_drawing.py) - Glavni Python generator A0 tehničke dokumentacije (`ReportLab` + `Pillow`).
- [`Ekstruzijska_linija_LDPE_A0.pdf`](Ekstruzijska_linija_LDPE_A0.pdf) - Generisani A0 tehnički nacrt spreman za plotovanje.
- [`preview.png`](preview.png) - Rasterski pregled kompletnog A0 lista.
- [`requirements.txt`](requirements.txt) - Python zavisnosti.

## Pokretanje

```bash
pip install -r requirements.txt
python generate_drawing.py
```

## Autor
**Dušan Balešević** (GitHub handle: `Mark House` / `@MrHouse111`)
- Portfolio: https://dusan-balesevic.vercel.app
### ISO A0 Plotter Notes
Vector output verified at 1189 x 841 mm landscape dimensions with embedded subsetted TrueType outlines.

