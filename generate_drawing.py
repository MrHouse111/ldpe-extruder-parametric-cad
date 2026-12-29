#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Spajanje tri tehnička crteža u jedan A0 PDF
Postrojenje za ekstruziju i granulaciju LDPE termoplastičnih masa

Dimenzije ulaznih slika:
  Linija:    2752 x 1536 px (RGBA)
  Silos:     1527 x  704 px (RGB)
  Ekstruder: 1524 x  704 px (RGB)
"""

import os
import io
import sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
from PIL import Image, ImageDraw
from reportlab.pdfgen import canvas as rl_canvas
from reportlab.lib.pagesizes import landscape, A0
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader

# ──────────────────────────────────────────────────────────────────────────────
# Paths
# ──────────────────────────────────────────────────────────────────────────────
BASE = os.environ.get("LDPE_CAD_ASSETS_DIR", os.path.dirname(os.path.abspath(__file__)))
IMG_LINIJA    = os.path.join(BASE, "Gemini_Generated_Image_33f6zv33f6zv33f6 (1).jpeg")
IMG_SILOS     = os.path.join(BASE, "1790986763205.jpg")
IMG_EKSTRUDER = os.path.join(BASE, "image.png")
OUTPUT        = os.path.join(BASE, "Ekstruzijska_linija_LDPE_A0.pdf")

# ──────────────────────────────────────────────────────────────────────────────
# Font registration (Arial - Windows TrueType, podržava dijakritike)
# ──────────────────────────────────────────────────────────────────────────────
FONT_DIR = r"C:\Windows\Fonts"
pdfmetrics.registerFont(TTFont("Arial",      os.path.join(FONT_DIR, "arial.ttf")))
pdfmetrics.registerFont(TTFont("Arial-Bold", os.path.join(FONT_DIR, "arialbd.ttf")))

# ──────────────────────────────────────────────────────────────────────────────
# Layout konstante
# ──────────────────────────────────────────────────────────────────────────────
PW_MM, PH_MM = 1189, 841     # A0 Landscape u mm
MARGIN_MM    = 10            # spoljašnja margina
TB_H_MM      = 42            # visina zajedničkog title bloka
TOP_FRAC     = 0.57          # udeo gornje zone u dostupnoj visini
BOT_SPLIT    = 0.52          # udeo leve donje zone (ekstruder) u širini


# ──────────────────────────────────────────────────────────────────────────────
# Pomocne funkcije
# ──────────────────────────────────────────────────────────────────────────────

def mask(img, x0f, y0f, x1f, y1f):
    """Popuni frakcijsku oblast [x0f:x1f] x [y0f:y1f] belom bojom."""
    W, H = img.size
    d = ImageDraw.Draw(img)
    d.rectangle(
        [int(x0f * W), int(y0f * H), int(x1f * W), int(y1f * H)],
        fill=(255, 255, 255)
    )
    return img


def place_image(c, img, zx, zy, zw, zh, pad=2 * mm):
    """Skalira sliku da stane u zonu, centrira i crta na PDF canvas."""
    iw, ih = img.size
    avail_w = zw - 2 * pad
    avail_h = zh - 2 * pad
    scale   = min(avail_w / iw, avail_h / ih)
    rw      = iw * scale
    rh      = ih * scale
    rx      = zx + pad + (avail_w - rw) / 2
    ry      = zy + pad + (avail_h - rh) / 2
    # Beli pravougaonik iza slike (neutralise ostatke pozadine)
    c.setFillColor(colors.white)
    c.rect(rx, ry, rw, rh, fill=1, stroke=0)
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)
    c.drawImage(ImageReader(buf), rx, ry, rw, rh)
    print(f"  nacrtano: {rw:.0f}x{rh:.0f} pt @ ({rx:.0f}, {ry:.0f})")


def hline(c, x1, y, x2):
    c.line(x1, y, x2, y)


def vline(c, x, y1, y2):
    c.line(x, y1, x, y2)


# ──────────────────────────────────────────────────────────────────────────────
# Učitavanje i čišćenje slika
# ──────────────────────────────────────────────────────────────────────────────

def load_linija():
    """
    Slika 2752×1536 px.
    Briše se title block u donjem desnom uglu.
    'RASPON 10 METARA' tekst je deo crteža i ostaje.
    """
    img = Image.open(IMG_LINIJA).convert("RGB")
    # Title block tablica (donji desni ugao)
    img = mask(img, 0.57, 0.84, 1.00, 1.00)
    # "LINIJA ZA PRERADU MATERIJALA" natpis iznad tablice
    img = mask(img, 0.57, 0.76, 1.00, 0.84)
    return img


def load_silos():
    """
    Slika 1527×704 px.
    Briše se:
      - Specifikacijska tabela desno: x 62%-100%, y 45%-100%
      - Naslov "TEHNIČKI CRTEŽ SILOSA..." dole centar: x 0%-62%, y 82%-100%
    """
    img = Image.open(IMG_SILOS).convert("RGB")
    img = mask(img, 0.62, 0.44, 1.00, 1.00)   # spec tabela + title block
    img = mask(img, 0.00, 0.82, 0.62, 1.00)   # naslov dole
    return img


def load_ekstruder():
    """
    Slika 1524x704 px.
    Pozadina boja: RGB(212, 226, 234) - tačno izmerena iz ugla slike.
    Sve se zamenjuje belom sa tolerancijom 22.
    """
    import numpy as np
    img = Image.open(IMG_EKSTRUDER).convert("RGB")
    arr = np.array(img, dtype=np.int32)
    # Tačna boja pozadine izmerena iz ugla
    bg = np.array([212, 226, 234], dtype=np.int32)
    # Rastojanje svakog piksela od boje pozadine (po svakom kanalu)
    dist = np.max(np.abs(arr - bg), axis=2)
    # Sve unutar tolerancije -> belo
    arr[dist <= 22] = [255, 255, 255]
    img = Image.fromarray(arr.astype(np.uint8))
    # Gornji naslov
    img = mask(img, 0.00, 0.00, 1.00, 0.092)
    # Title block
    img = mask(img, 0.72, 0.83, 1.00, 1.00)
    return img


# ──────────────────────────────────────────────────────────────────────────────
# Title block (ISO tabela u donjem desnom uglu)
# ──────────────────────────────────────────────────────────────────────────────

def draw_title_block(c, x, y, w, h):
    """
    Crta zajednički ISO title block.
    Struktura:
      ┌──────────────────────────────────┬──────────────┬──────────────┬──────────────┐
      │                                  │ CRTAO:       │ KONTROLISAO: │ DATUM:       │
      │  POSTROJENJE ZA EKSTRUZIJU I     │ D. Balešević │ M. Ravilić   │ 2026.        │
      │  GRANULACIJU LDPE                ├──────────────┼──────────────┼──────────────┤
      │  TERMOPLASTIČNIH MASA            │ MATERIJAL:                  │ CRTEŽ BR.:   │
      │                                  │ PVC cevi, Konstr. čelik     │ PT-001/002/003│
      └──────────────────────────────────┴─────────────────────────────┴──────────────┘
    """
    lw_thick = 0.7
    lw_thin  = 0.4
    BLACK    = colors.black
    GRAY     = colors.Color(0.92, 0.92, 0.92)   # svetlo siva pozadina zaglavlja

    c.setStrokeColor(BLACK)
    c.setFillColor(colors.white)
    c.setLineWidth(lw_thick)
    # Spoljašnji okvir title bloka
    c.rect(x, y, w, h, fill=1, stroke=1)

    # ── Levi deo: naziv projekta (52% širine) ──────────────────────────────
    proj_w = w * 0.52
    right_w = w - proj_w

    c.setLineWidth(lw_thick)
    vline(c, x + proj_w, y, y + h)

    # Naslov projekta
    c.setFillColor(GRAY)
    c.rect(x, y + h * 0.55, proj_w, h * 0.12, fill=1, stroke=0)
    c.setFillColor(BLACK)
    c.setFont("Arial", 6.5)
    c.drawCentredString(x + proj_w / 2, y + h * 0.60, "NAZIV PROJEKTA:")

    c.setFont("Arial-Bold", 9.5)
    c.drawCentredString(x + proj_w / 2, y + h * 0.75, "POSTROJENJE ZA EKSTRUZIJU I GRANULACIJU")
    c.drawCentredString(x + proj_w / 2, y + h * 0.55, "LDPE TERMOPLASTIČNIH MASA")

    c.setFont("Arial", 7.5)
    c.drawCentredString(x + proj_w / 2, y + h * 0.32,
                        "Ekstruder za preradu polietilena niske gustine (LDPE)")
    c.setFont("Arial", 6.5)
    c.drawCentredString(x + proj_w / 2, y + h * 0.16,
                        "Linija: ekstruder + transport + silos za granulat")

    # ── Desni deo: grid polja ──────────────────────────────────────────────
    rx   = x + proj_w
    row_h = h / 2                    # 2 reda

    # Srednja horizontalna linija
    c.setLineWidth(lw_thin)
    hline(c, rx, y + row_h, x + w)

    # Vertikalne linije između kolona desnog dela (3 kolone jednake širine)
    col_w = right_w / 3
    for i in (1, 2):
        c.setLineWidth(lw_thin)
        vline(c, rx + i * col_w, y, y + h)

    # Sadržaj ćelija
    cells = [
        # (col, row, label, value, bold_value)
        (0, 1, "CRTAO:",        "D. Balešević",        True),
        (1, 1, "KONTROLISAO:",  "M. Ravilić",          True),
        (2, 1, "DATUM:",        "2026.",                True),
        (0, 0, "MATERIJAL:",    "PVC cevi, Konstr. čelik", False),
        (1, 0, "RAZMERA:",      "1:100 / 1:10 / 1:5",  False),
        (2, 0, "CRTEŽ BR.:",    "PT-001 / 002 / 003",  True),
    ]

    for col, row, label, value, bold in cells:
        cx   = rx + col * col_w
        cy   = y + row * row_h
        pad  = 2.5

        # Siva pozadina labele
        c.setFillColor(GRAY)
        c.rect(cx, cy + row_h * 0.55, col_w, row_h * 0.38, fill=1, stroke=0)
        c.setFillColor(BLACK)

        c.setFont("Arial", 6)
        c.drawString(cx + pad, cy + row_h * 0.62, label)

        c.setFont("Arial-Bold" if bold else "Arial", 7.5)
        c.drawString(cx + pad, cy + row_h * 0.22, value)

    c.setStrokeColor(BLACK)


# ──────────────────────────────────────────────────────────────────────────────
# Zona etikete (mali tekst u uglu svake zone)
# ──────────────────────────────────────────────────────────────────────────────

def zone_label(c, x, y, text):
    c.setFont("Arial", 5.5)
    c.setFillColor(colors.Color(0.45, 0.45, 0.45))
    c.drawString(x + 3, y + 3, text)
    c.setFillColor(colors.black)


# ──────────────────────────────────────────────────────────────────────────────
# Main
# ──────────────────────────────────────────────────────────────────────────────

def main():
    print("=" * 60)
    print("Generisanje A0 PDF tehnickog crteza")
    print("=" * 60)

    # Učitaj i očisti slike
    print("\n[1/4] Ucitavam i cistim slike...")
    img_lin = load_linija()
    img_sil = load_silos()
    img_eks = load_ekstruder()
    print(f"  Linija:    {img_lin.size}")
    print(f"  Silos:     {img_sil.size}")
    print(f"  Ekstruder: {img_eks.size}")

    # Kreiraj PDF canvas
    print("\n[2/4] Kreiram A0 PDF canvas...")
    c = rl_canvas.Canvas(OUTPUT, pagesize=landscape(A0))

    pw = PW_MM * mm
    ph = PH_MM * mm
    mg = MARGIN_MM * mm
    tb = TB_H_MM * mm

    # Bela pozadina
    c.setFillColor(colors.white)
    c.rect(0, 0, pw, ph, fill=1, stroke=0)

    # Spoljašnji okvir (deblja linija)
    c.setStrokeColor(colors.black)
    c.setLineWidth(1.2)
    c.rect(mg, mg, pw - 2 * mg, ph - 2 * mg, fill=0, stroke=1)

    # Unutrašnji okvir (tanja linija, 2mm unutra)
    ib = 2 * mm
    c.setLineWidth(0.35)
    c.rect(mg + ib, mg + ib, pw - 2 * (mg + ib), ph - 2 * (mg + ib), fill=0, stroke=1)

    # ── Zone koordinate ───────────────────────────────────────────────────
    # Oblast crtanja (iznad title bloka)
    da_x = mg
    da_y = mg + tb
    da_w = pw - 2 * mg
    da_h = ph - 2 * mg - tb

    top_h = da_h * TOP_FRAC        # visina gornje zone
    bot_h = da_h - top_h          # visina donje zone
    top_y = da_y + bot_h          # Y koordinata dna gornje zone
    bot_y = da_y                  # Y koordinata dna donje zone

    bot_lw = da_w * BOT_SPLIT     # širina donje leve zone (ekstruder)
    bot_rw = da_w - bot_lw        # širina donje desne zone (silos)

    # Separator linije između zona
    print("\n[3/4] Postavljam crteze u zone...")
    c.setStrokeColor(colors.black)
    c.setLineWidth(0.6)
    hline(c, da_x, top_y, da_x + da_w)           # horizontalni separator
    vline(c, da_x + bot_lw, bot_y, top_y)        # vertikalni separator

    # Zone labele
    zone_label(c, da_x, top_y, "CRTEŽ 1 - GENERALNA LINIJA ZA PRERADU MATERIJALA  |  Razmera 1:100")
    zone_label(c, da_x, bot_y, "CRTEŽ 3 - EKSTRUDER ZA PLASTIKU (DETALJ)  |  Razmera 1:5")
    zone_label(c, da_x + bot_lw, bot_y, "CRTEŽ 2 - SILOS ZA GRANULE SA NOSAČEM (DETALJ)  |  Razmera 1:10")

    # Postavi slike
    print("  Postavljam Liniju (gornja zona)...")
    place_image(c, img_lin, da_x, top_y, da_w, top_h, pad=2 * mm)

    print("  Postavljam Ekstruder (donja leva zona)...")
    place_image(c, img_eks, da_x, bot_y, bot_lw, bot_h, pad=2 * mm)

    print("  Postavljam Silos (donja desna zona)...")
    place_image(c, img_sil, da_x + bot_lw, bot_y, bot_rw, bot_h, pad=2 * mm)

    # Zajednički title block
    print("\n[4/4] Crtam zajednicki title block...")
    draw_title_block(c, da_x, mg, da_w, tb)

    # Sačuvaj
    c.save()
    print(f"\n{'=' * 60}")
    print(f"PDF uspesno generisan!")
    print(f"   {OUTPUT}")
    print(f"{'=' * 60}")


if __name__ == "__main__":
    main()
