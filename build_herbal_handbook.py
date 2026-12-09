import os
import math
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.utils import simpleSplit

from recipes_part1 import WELLNESS_AREAS_PART1
from recipes_part2 import WELLNESS_AREAS_PART2

WELLNESS_AREAS = WELLNESS_AREAS_PART1 + WELLNESS_AREAS_PART2
os.makedirs("output", exist_ok=True)

# Vintage Botanical & Sage Apothecary Palette
PLUM_BG = colors.Color(54/255, 34/255, 48/255)
PLUM_DARK = colors.Color(38/255, 22/255, 34/255)
GOLD_BRIGHT = colors.Color(218/255, 186/255, 118/255)
GOLD_MUTED = colors.Color(186/255, 158/255, 102/255)
CREAM_PAPER = colors.Color(251/255, 249/255, 244/255)
SAGE_DARK = colors.Color(52/255, 86/255, 62/255)
SAGE_BG = colors.Color(225/255, 236/255, 226/255)
SAGE_CARD = colors.Color(242/255, 247/255, 242/255)
SAGE_BORDER = colors.Color(168/255, 192/255, 172/255)
INK = colors.Color(30/255, 34/255, 32/255)
MUTED_INK = colors.Color(92/255, 102/255, 96/255)

def draw_herb_icon(c, kind, cx, cy, scale=1.0):
    c.saveState()
    stem_col = colors.Color(68/255, 108/255, 76/255)
    petal_col = colors.Color(212/255, 152/255, 72/255)
    berry_col = colors.Color(128/255, 48/255, 68/255)
    leaf_fill = colors.Color(178/255, 206/255, 182/255)

    c.setStrokeColor(stem_col)
    c.setLineWidth(1.1 * scale)
    c.line(cx, cy - 18 * scale, cx, cy + 14 * scale)

    if kind in ("chamomile", "calendula", "arnica", "echinacea", "yarrow", "goldenrod"):
        c.setFillColor(petal_col)
        for ang in range(0, 360, 30):
            rad = math.radians(ang)
            c.circle(cx + math.cos(rad) * 9 * scale, cy + 12 * scale + math.sin(rad) * 9 * scale, 2.5 * scale, fill=1, stroke=0)
        c.setFillColor(stem_col)
        c.circle(cx, cy + 12 * scale, 4.2 * scale, fill=1, stroke=0)
        c.setFillColor(leaf_fill)
        c.ellipse(cx - 13 * scale, cy - 8 * scale, cx - 1 * scale, cy - 2 * scale, fill=1, stroke=1)
        c.ellipse(cx + 1 * scale, cy - 12 * scale, cx + 13 * scale, cy - 6 * scale, fill=1, stroke=1)
    elif kind in ("elderberry", "hawthorn", "vitex", "schisandra", "rosehip", "saw_palmetto"):
        c.setFillColor(berry_col)
        for ox, oy in [(-7, 10), (7, 10), (-10, 2), (0, 4), (10, 2), (-5, -5), (5, -5), (0, -11)]:
            c.circle(cx + ox * scale, cy + oy * scale, 3.3 * scale, fill=1, stroke=0)
        c.setFillColor(leaf_fill)
        c.ellipse(cx - 15 * scale, cy + 11 * scale, cx - 3 * scale, cy + 16 * scale, fill=1, stroke=1)
        c.ellipse(cx + 3 * scale, cy + 11 * scale, cx + 15 * scale, cy + 16 * scale, fill=1, stroke=1)
    elif kind in ("ginger", "turmeric", "valerian", "ashwagandha", "dandelion", "burdock", "marshmallow", "eleuthero", "astragalus"):
        c.setFillColor(colors.Color(206/255, 174/255, 124/255))
        c.roundRect(cx - 12 * scale, cy - 6 * scale, 24 * scale, 10 * scale, 4 * scale, fill=1, stroke=1)
        c.roundRect(cx - 6 * scale, cy - 14 * scale, 9 * scale, 12 * scale, 3 * scale, fill=1, stroke=1)
        c.roundRect(cx + 3 * scale, cy - 12 * scale, 9 * scale, 10 * scale, 3 * scale, fill=1, stroke=1)
        c.setFillColor(leaf_fill)
        c.ellipse(cx - 10 * scale, cy + 6 * scale, cx - 1 * scale, cy + 16 * scale, fill=1, stroke=1)
        c.ellipse(cx + 1 * scale, cy + 6 * scale, cx + 10 * scale, cy + 16 * scale, fill=1, stroke=1)
    else:
        c.setFillColor(leaf_fill)
        for dy in (-10, -1, 8):
            c.ellipse(cx - 14 * scale, cy + (dy - 3) * scale, cx - 1 * scale, cy + (dy + 3) * scale, fill=1, stroke=1)
            c.ellipse(cx + 1 * scale, cy + (dy - 3) * scale, cx + 14 * scale, cy + (dy + 3) * scale, fill=1, stroke=1)
        c.setFillColor(petal_col)
        c.circle(cx, cy + 15 * scale, 3.2 * scale, fill=1, stroke=0)
    c.restoreState()

def draw_apothecary_tools_art(c, cx, cy):
    c.saveState()
    c.setFillColor(colors.Color(225/255, 228/255, 226/255))
    c.setStrokeColor(SAGE_DARK)
    c.setLineWidth(1.2)
    c.roundRect(cx - 2.6 * inch, cy - 0.1 * inch, 1.15 * inch, 0.85 * inch, 6, fill=1, stroke=1)
    c.setFillColor(SAGE_BG)
    c.rect(cx - 2.35 * inch, cy + 0.02 * inch, 0.65 * inch, 0.22 * inch, fill=1, stroke=1)
    c.setFillColor(SAGE_DARK)
    c.setFont("Helvetica-Bold", 7)
    c.drawCentredString(cx - 2.02 * inch, cy + 0.09 * inch, "0.00 g")
    c.setFont("Helvetica-Bold", 7.5)
    c.drawCentredString(cx - 2.02 * inch, cy - 0.28 * inch, "DIGITAL SCALE")

    c.setFillColor(colors.Color(214/255, 210/255, 200/255))
    c.wedge(cx - 1.1 * inch, cy - 0.15 * inch, cx + 0.1 * inch, cy + 0.85 * inch, 180, 180, fill=1, stroke=1)
    c.setLineWidth(3.5)
    c.line(cx - 0.35 * inch, cy + 0.32 * inch, cx + 0.05 * inch, cy + 0.78 * inch)
    c.setLineWidth(1.2)
    c.setFillColor(SAGE_DARK)
    c.drawCentredString(cx - 0.50 * inch, cy - 0.28 * inch, "MORTAR & PESTLE")

    for idx, bx in enumerate([cx + 0.55 * inch, cx + 1.00 * inch, cx + 1.45 * inch]):
        bh = 0.65 * inch if idx != 1 else 0.78 * inch
        c.setFillColor(colors.Color(156/255, 92/255, 42/255))
        c.roundRect(bx, cy - 0.1 * inch, 0.32 * inch, bh, 3, fill=1, stroke=1)
        c.setFillColor(INK)
        c.rect(bx + 0.08 * inch, cy - 0.1 * inch + bh, 0.16 * inch, 0.16 * inch, fill=1, stroke=0)
    c.setFillColor(SAGE_DARK)
    c.drawCentredString(cx + 1.15 * inch, cy - 0.28 * inch, "AMBER GLASS BOTTLES")

    jx = cx + 2.05 * inch
    c.setFillColor(SAGE_BG)
    c.roundRect(jx, cy - 0.1 * inch, 0.65 * inch, 0.82 * inch, 5, fill=1, stroke=1)
    c.setFillColor(GOLD_MUTED)
    c.rect(jx + 0.05 * inch, cy + 0.72 * inch, 0.55 * inch, 0.14 * inch, fill=1, stroke=1)
    c.setFillColor(SAGE_DARK)
    c.drawCentredString(jx + 0.32 * inch, cy - 0.28 * inch, "AIRTIGHT JARS")
    c.restoreState()

def draw_page_chrome(c, W, H, page_num, header_label):
    c.saveState()
    c.setFillColor(CREAM_PAPER)
    c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setStrokeColor(SAGE_BORDER)
    c.setLineWidth(0.7)
    c.line(0.55 * inch, H - 0.55 * inch, W - 0.55 * inch, H - 0.55 * inch)
    c.setFillColor(SAGE_DARK)
    c.setFont("Helvetica-Bold", 7.5)
    c.drawString(0.55 * inch, H - 0.46 * inch, "THE HOME APOTHECARY & HERBAL REMEDIES HANDBOOK")
    c.drawRightString(W - 0.55 * inch, H - 0.46 * inch, header_label)
    c.line(0.55 * inch, 0.52 * inch, W - 0.55 * inch, 0.52 * inch)
    c.setFont("Times-Roman", 8.5)
    c.setFillColor(MUTED_INK)
    c.drawCentredString(W / 2, 0.35 * inch, f"— {page_num} —")
    c.restoreState()

def draw_wrapped_block(c, text, x, y, max_w, font="Times-Roman", size=8.0, leading=10.2, color=INK, max_lines=8):
    c.saveState()
    c.setFillColor(color)
    c.setFont(font, size)
    lines = []
    for para in text.split("\n"):
        lines.extend(simpleSplit(para, font, size, max_w))
    for ln in lines[:max_lines]:
        c.drawString(x, y, ln)
        y -= leading
    c.restoreState()
    return y

def build_interior(pdf_path):
    W, H = 8.5 * inch, 11.0 * inch
    c = canvas.Canvas(pdf_path, pagesize=(W, H))
    c.setTitle("The Home Apothecary & Herbal Remedies Handbook")
    c.setAuthor("Md Moinul Islam")

    # Page 1: Title Page
    c.setFillColor(CREAM_PAPER)
    c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setStrokeColor(SAGE_DARK)
    c.setLineWidth(1.8)
    c.rect(0.65 * inch, 0.65 * inch, W - 1.30 * inch, H - 1.30 * inch)
    c.setLineWidth(0.6)
    c.rect(0.75 * inch, 0.75 * inch, W - 1.50 * inch, H - 1.50 * inch)
    c.setFillColor(SAGE_DARK)
    c.setFont("Helvetica-Bold", 10)
    c.drawCentredString(W / 2, 9.25 * inch, "ILLUSTRATED BOTANICAL MATERIA MEDICA & FORMULARY")
    c.setFont("Times-Bold", 30)
    c.drawCentredString(W / 2, 8.45 * inch, "THE HOME APOTHECARY")
    c.drawCentredString(W / 2, 7.98 * inch, "& HERBAL REMEDIES HANDBOOK")
    c.setFont("Times-Italic", 12.5)
    c.setFillColor(MUTED_INK)
    c.drawCentredString(W / 2, 7.45 * inch, "A Practical Guide to Preparing Teas, Tinctures, Syrups, Salves & Botanical Formulations at Home")
    draw_herb_icon(c, "chamomile", W / 2 - 1.4 * inch, 5.45 * inch, scale=2.2)
    draw_herb_icon(c, "elderberry", W / 2, 5.45 * inch, scale=2.2)
    draw_herb_icon(c, "rosemary", W / 2 + 1.4 * inch, 5.45 * inch, scale=2.2)
    c.setFillColor(SAGE_DARK)
    c.setFont("Times-Bold", 14)
    c.drawCentredString(W / 2, 2.35 * inch, "Md Moinul Islam")
    c.setFont("Helvetica-Bold", 9)
    c.setFillColor(MUTED_INK)
    c.drawCentredString(W / 2, 2.05 * inch, "B O T A N I C A L   W E L L N E S S   E D I T I O N")
    c.showPage()

    # Page 2: Copyright & Educational Disclaimer
    c.setFillColor(CREAM_PAPER)
    c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setFillColor(INK)
    c.setFont("Times-Bold", 11)
    c.drawString(0.85 * inch, 5.20 * inch, "THE HOME APOTHECARY & HERBAL REMEDIES HANDBOOK")
    c.setFont("Times-Roman", 9.5)
    copy_lines = [
        "Copyright © 2026 Md Moinul Islam. All Rights Reserved.",
        "No part of this publication may be reproduced, stored in a retrieval system, or transmitted in any form",
        "without prior written permission of the author.",
        "",
        "EDUCATIONAL & SAFETY DISCLAIMER:",
        "The herbal preparations, historical traditions, and botanical profiles presented in this handbook are provided",
        "strictly for educational and informational purposes. They are not intended to diagnose, treat, cure, or prevent",
        "any medical condition, nor should they replace professional medical advice. Always consult a qualified",
        "healthcare practitioner before using herbs, especially if pregnant, nursing, taking medications, or managing",
        "a medical condition.",
        "",
        "First Illustrated Edition • Printed in the United States of America"
    ]
    cy = 4.90 * inch
    for line in copy_lines:
        c.drawString(0.85 * inch, cy, line)
        cy -= 0.22 * inch
    c.showPage()

    # Page 3: Welcome & Important Health Notice
    draw_page_chrome(c, W, H, 3, "WELCOME & SAFETY")
    c.setFillColor(SAGE_DARK)
    c.setFont("Times-Bold", 18)
    c.drawCentredString(W / 2, 9.85 * inch, "WELCOME TO THE HOME APOTHECARY")
    c.setLineWidth(1.0)
    c.setStrokeColor(SAGE_DARK)
    c.line(2.2 * inch, 9.68 * inch, W - 2.2 * inch, 9.68 * inch)
    welcome_paras = [
        "For generations, households around the world relied on kitchen herbs, garden blossoms, roots, and berries to craft simple, comforting remedies. Teas, infused honeys, tinctures, syrups, and botanical salves formed the heart of everyday self-care.",
        "This handbook brings traditional herbal wisdom together in a clear, structured, and easy-to-navigate format. Across 14 core areas of wellness, you will find 112 practical formulations—each organized with exact measurements, step-by-step preparation methods, storage timelines, and dedicated safety guidance.",
        "Explore these pages at your own pace. Begin with familiar culinary herbs like chamomile, peppermint, ginger, and thyme, and build confidence in the timeless craft of home herbal preparation."
    ]
    wy = 9.32 * inch
    for wp in welcome_paras:
        wy = draw_wrapped_block(c, wp, 0.75 * inch, wy, W - 1.50 * inch, font="Times-Roman", size=10.5, leading=15, max_lines=6) - 0.14 * inch

    box_top = wy - 0.15 * inch
    box_h = 4.35 * inch
    c.setFillColor(SAGE_BG)
    c.setStrokeColor(SAGE_DARK)
    c.setLineWidth(1.2)
    c.roundRect(0.75 * inch, box_top - box_h, W - 1.50 * inch, box_h, 8, fill=1, stroke=1)
    c.setFillColor(SAGE_DARK)
    c.setFont("Helvetica-Bold", 11)
    c.drawCentredString(W / 2, box_top - 0.35 * inch, "•  IMPORTANT HEALTH & PREPARATION NOTICE  •")
    notices = [
        "• Individual Sensitivity: Every body responds uniquely to plants. Read every recipe and safety note completely before preparing or using any herbal formulation.",
        "• Medical Consultation: Consult a qualified healthcare provider before using herbs if you are pregnant, nursing, taking prescription medications, preparing for surgery, or caring for children or older adults.",
        "• Honey Precaution: Never give raw honey or honey-containing syrups to infants under 12 months of age.",
        "• Food-Grade Ingredients Only: For internal tinctures, oxymels, and glycerites, use strictly food-grade alcohol, raw apple cider vinegar, and vegetable glycerin. Never ingest external salves or essential oils.",
        "• Start Gently: Introduce one single herb or mild tea at a time to observe how your body responds. Discontinue immediately if any sensitivity occurs."
    ]
    ny = box_top - 0.72 * inch
    for nt in notices:
        ny = draw_wrapped_block(c, nt, 0.98 * inch, ny, W - 1.96 * inch, font="Times-Roman", size=10, leading=14.5, max_lines=4) - 0.16 * inch
    c.showPage()

    # Page 4: How to Use This Book
    draw_page_chrome(c, W, H, 4, "HOW TO USE THIS HANDBOOK")
    c.setFillColor(SAGE_DARK)
    c.setFont("Times-Bold", 18)
    c.drawCentredString(W / 2, 9.85 * inch, "HOW TO USE THIS HANDBOOK")
    c.line(2.4 * inch, 9.68 * inch, W - 2.4 * inch, 9.68 * inch)
    c.setFont("Helvetica-Bold", 10)
    c.drawString(0.75 * inch, 9.25 * inch, "FINDING THE RIGHT FORMULATION")
    steps_intro = [
        "1. Select the wellness category from the Master Index that aligns with your goal.",
        "2. Review the 8 structured recipe cards within that section to compare herbs and preparation styles.",
        "3. Check the Ingredients and Storage column to confirm shelf life and batch yield.",
        "4. Always read the green Safety & Practical Note bar at the bottom of the card before beginning."
    ]
    sy = 9.00 * inch
    for st in steps_intro:
        c.setFillColor(INK)
        c.setFont("Times-Roman", 10)
        c.drawString(0.85 * inch, sy, st)
        sy -= 0.24 * inch

    c.setFillColor(SAGE_DARK)
    c.setFont("Helvetica-Bold", 10)
    c.drawString(0.75 * inch, sy - 0.18 * inch, "ANATOMY OF EVERY RECIPE CARD")
    ty = sy - 0.35 * inch
    rows_info = [
        ("Botanical Profile", "Traditional herbal context, plant energetics, and historical preparation purpose."),
        ("Ingredients", "Exact dried or fresh herb weights, liquid volumes, and menstruum ratios."),
        ("Instructions", "Clear 3-step method for steeping, simmering, macerating, straining, and bottling."),
        ("Recommended Use", "Practical serving size, frequency, and optimal storage vessel & shelf life."),
        ("Safety & Notes", "Dedicated contraindications, allergy alerts, and practical apothecary tips.")
    ]
    for label, desc in rows_info:
        c.setFillColor(SAGE_BG)
        c.setStrokeColor(SAGE_BORDER)
        c.rect(0.75 * inch, ty - 0.56 * inch, 1.85 * inch, 0.56 * inch, fill=1, stroke=1)
        c.setFillColor(CREAM_PAPER)
        c.rect(2.60 * inch, ty - 0.56 * inch, W - 3.35 * inch, 0.56 * inch, fill=1, stroke=1)
        c.setFillColor(SAGE_DARK)
        c.setFont("Helvetica-Bold", 9.5)
        c.drawString(0.88 * inch, ty - 0.33 * inch, label)
        draw_wrapped_block(c, desc, 2.75 * inch, ty - 0.24 * inch, W - 3.65 * inch, font="Times-Roman", size=9.8, leading=13, max_lines=2)
        ty -= 0.56 * inch

    by_box = ty - 0.35 * inch
    c.setFillColor(SAGE_BG)
    c.setStrokeColor(SAGE_DARK)
    c.roundRect(0.75 * inch, by_box - 1.45 * inch, W - 1.50 * inch, 1.45 * inch, 6, fill=1, stroke=1)
    c.setFillColor(SAGE_DARK)
    c.setFont("Helvetica-Bold", 10)
    c.drawString(0.95 * inch, by_box - 0.30 * inch, "BEFORE YOU BEGIN: GOLDEN APOTHECARY HABITS")
    draw_wrapped_block(
        c,
        "Sanitize glass jars and utensils thoroughly before making syrups, oils, or tinctures. Always label every bottle with the herb name, menstruum used, and preparation date so your home apothecary stays safe and organized.",
        0.95 * inch, by_box - 0.58 * inch, W - 1.90 * inch, font="Times-Roman", size=10, leading=14.5, max_lines=4
    )
    c.showPage()

    # Page 5: Getting Started & Essential Apothecary Tools
    draw_page_chrome(c, W, H, 5, "APOTHECARY ESSENTIALS")
    c.setFillColor(SAGE_DARK)
    c.setFont("Times-Bold", 18)
    c.drawCentredString(W / 2, 9.85 * inch, "GETTING STARTED WITH HOME HERBALISM")
    c.line(1.9 * inch, 9.68 * inch, W - 1.9 * inch, 9.68 * inch)
    c.setFont("Helvetica-Bold", 10.5)
    c.drawString(0.75 * inch, 9.25 * inch, "ESSENTIAL HOME APOTHECARY TOOLS")
    draw_wrapped_block(
        c,
        "You do not need an elaborate laboratory to craft potent herbal preparations. A few dedicated kitchen and apothecary tools ensure accurate ratios, clean extraction, and long shelf stability.",
        0.75 * inch, 9.00 * inch, W - 1.50 * inch, font="Times-Roman", size=10, leading=14, max_lines=3
    )
    draw_apothecary_tools_art(c, W / 2, 7.65 * inch)

    c.setFillColor(SAGE_DARK)
    c.setFont("Helvetica-Bold", 10.5)
    c.drawString(0.75 * inch, 6.95 * inch, "CORE HERBAL PREPARATION METHODS AT A GLANCE")
    methods = [
        ("Infusion (Herbal Tea)", "Steeping delicate leaves and blossoms in covered hot water for 7–15 minutes to capture volatile aromatics."),
        ("Decoction", "Simmering tough roots, barks, seeds, and berries gently in covered water for 15–30 minutes."),
        ("Tincture", "Macerating herbs in 40%–50% food-grade alcohol for 3–6 weeks for a concentrated, 3-year shelf-stable extract."),
        ("Oxymel & Syrup", "Combining herbal decoctions or vinegars with raw honey for soothing, palatable seasonal tonics."),
        ("Infused Oil & Salve", "Extracting fat-soluble plant compounds into olive or jojoba oil, then thickening with beeswax into balms.")
    ]
    my = 6.68 * inch
    for m_title, m_desc in methods:
        c.setFillColor(SAGE_CARD)
        c.setStrokeColor(SAGE_BORDER)
        c.roundRect(0.75 * inch, my - 0.52 * inch, W - 1.50 * inch, 0.52 * inch, 4, fill=1, stroke=1)
        c.setFillColor(SAGE_DARK)
        c.setFont("Helvetica-Bold", 9.5)
        c.drawString(0.90 * inch, my - 0.22 * inch, m_title + ":")
        draw_wrapped_block(c, m_desc, 2.35 * inch, my - 0.22 * inch, W - 3.25 * inch, font="Times-Roman", size=9.3, leading=12.5, max_lines=2)
        my -= 0.62 * inch

    c.setFillColor(SAGE_DARK)
    c.setFont("Helvetica-Bold", 10.5)
    c.drawString(0.75 * inch, my - 0.15 * inch, "SOURCING & STORING QUALITY HERBS")
    draw_wrapped_block(
        c,
        "• Choose vibrant, aromatic dried herbs—faded color or dusty aroma indicates lost potency.\n• Store dried botanicals in airtight amber or clear glass jars inside a cool, dark pantry away from stove heat.\n• Whole roots, seeds, and berries stay potent up to 18 months; delicate leaves and flowers keep best for 12 months.",
        0.75 * inch, my - 0.40 * inch, W - 1.50 * inch, font="Times-Roman", size=9.8, leading=14, max_lines=6
    )
    c.showPage()

    # Pages 6-7: Master Index
    for idx_page in range(2):
        draw_page_chrome(c, W, H, 6 + idx_page, "MASTER RECIPE INDEX")
        c.setFillColor(SAGE_DARK)
        c.setFont("Times-Bold", 16)
        c.drawCentredString(W / 2, 9.95 * inch, "INSIDE THE HANDBOOK — MASTER INDEX")
        c.line(2.0 * inch, 9.80 * inch, W - 2.0 * inch, 9.80 * inch)
        slice_areas = WELLNESS_AREAS[idx_page * 7 : (idx_page + 1) * 7]
        iy = 9.48 * inch
        col_w = (W - 1.35 * inch) / 2
        for a_idx, (num_str, area_name, page1_recs, page2_recs) in enumerate(slice_areas):
            col = a_idx % 2
            if col == 0 and a_idx > 0:
                iy -= 2.35 * inch
            ix = 0.55 * inch + col * (col_w + 0.25 * inch)
            base_pg = 8 + (int(num_str) - 1) * 2
            c.setFillColor(SAGE_DARK)
            c.rect(ix, iy - 0.22 * inch, col_w, 0.22 * inch, fill=1, stroke=0)
            c.setFillColor(colors.white)
            c.setFont("Helvetica-Bold", 7.8)
            c.drawString(ix + 0.08 * inch, iy - 0.15 * inch, f"AREA {num_str}: {area_name}")
            ry = iy - 0.38 * inch
            all_8 = [(r[0], base_pg) for r in page1_recs] + [(r[0], base_pg + 1) for r in page2_recs]
            for r_title, r_pg in all_8:
                c.setFillColor(INK)
                c.setFont("Times-Roman", 8.2)
                short_t = r_title if len(r_title) <= 38 else r_title[:36] + "…"
                c.drawString(ix + 0.06 * inch, ry, short_t)
                c.setFillColor(MUTED_INK)
                c.drawRightString(ix + col_w - 0.06 * inch, ry, f"p. {r_pg}")
                ry -= 0.22 * inch
        c.showPage()

    # Pages 8-35: 112 Structured Recipe Cards
    page_num = 8
    margin_x = 0.52 * inch
    card_w = W - 2 * margin_x
    card_h = 2.24 * inch
    gap_y = 0.12 * inch
    for num_str, area_name, p1_recs, p2_recs in WELLNESS_AREAS:
        for sub_idx, recs_four in enumerate([p1_recs, p2_recs]):
            draw_page_chrome(c, W, H, page_num, f"AREA {num_str} • {area_name}")
            c.setFillColor(SAGE_DARK)
            c.roundRect(margin_x, H - 0.94 * inch, card_w, 0.28 * inch, 4, fill=1, stroke=0)
            c.setFillColor(colors.white)
            c.setFont("Helvetica-Bold", 9)
            c.drawString(margin_x + 0.14 * inch, H - 0.84 * inch, f"WELLNESS AREA {num_str}: {area_name}")
            c.setFont("Times-Italic", 8.5)
            c.drawRightString(W - margin_x - 0.14 * inch, H - 0.84 * inch, f"Formulations {sub_idx*4 + 1}–{sub_idx*4 + 4} of 8")
            top_y = H - 1.04 * inch
            for r_i, (r_title, r_icon, r_intro, r_ing, r_use, r_inst, r_safe) in enumerate(recs_four):
                cy_top = top_y - r_i * (card_h + gap_y)
                cy_bot = cy_top - card_h
                c.setFillColor(colors.white)
                c.setStrokeColor(SAGE_BORDER)
                c.setLineWidth(0.9)
                c.roundRect(margin_x, cy_bot, card_w, card_h, 5, fill=1, stroke=1)
                safe_h = 0.34 * inch
                c.setFillColor(SAGE_BG)
                c.rect(margin_x + 1, cy_bot + 1, card_w - 2, safe_h, fill=1, stroke=0)
                c.setStrokeColor(SAGE_BORDER)
                c.line(margin_x, cy_bot + safe_h, margin_x + card_w, cy_bot + safe_h)
                c.setFillColor(SAGE_DARK)
                c.setFont("Helvetica-Bold", 6.8)
                c.drawString(margin_x + 0.10 * inch, cy_bot + safe_h - 0.12 * inch, "SAFETY & NOTE:")
                draw_wrapped_block(c, r_safe, margin_x + 0.96 * inch, cy_bot + safe_h - 0.12 * inch,
                                   card_w - 1.08 * inch, font="Times-Italic", size=7.2, leading=9.0, color=INK, max_lines=2)
                body_top = cy_top
                body_bot = cy_bot + safe_h
                c1_w, c2_w = 2.25 * inch, 2.45 * inch
                c3_w = card_w - c1_w - c2_w
                c.line(margin_x + c1_w, body_bot, margin_x + c1_w, body_top)
                c.line(margin_x + c1_w + c2_w, body_bot, margin_x + c1_w + c2_w, body_top)
                rec_num = (int(num_str) - 1) * 8 + sub_idx * 4 + r_i + 1
                c.setFillColor(SAGE_DARK)
                c.circle(margin_x + 0.20 * inch, body_top - 0.20 * inch, 0.11 * inch, fill=1, stroke=0)
                c.setFillColor(colors.white)
                c.setFont("Helvetica-Bold", 6.5)
                c.drawCentredString(margin_x + 0.20 * inch, body_top - 0.23 * inch, f"{rec_num:03d}")
                draw_wrapped_block(c, r_title, margin_x + 0.36 * inch, body_top - 0.16 * inch,
                                   c1_w - 0.44 * inch, font="Times-Bold", size=8.4, leading=9.8, color=SAGE_DARK, max_lines=2)
                draw_herb_icon(c, r_icon, margin_x + 0.42 * inch, body_bot + 0.62 * inch, scale=0.95)
                draw_wrapped_block(c, r_intro, margin_x + 0.84 * inch, body_top - 0.46 * inch,
                                   c1_w - 0.92 * inch, font="Times-Roman", size=7.3, leading=9.3, color=INK, max_lines=9)
                x2 = margin_x + c1_w + 0.10 * inch
                c.setFillColor(SAGE_DARK)
                c.setFont("Helvetica-Bold", 7.0)
                c.drawString(x2, body_top - 0.15 * inch, "INGREDIENTS:")
                y_after_ing = draw_wrapped_block(c, r_ing, x2, body_top - 0.27 * inch,
                                                 c2_w - 0.18 * inch, font="Times-Roman", size=7.3, leading=9.2, color=INK, max_lines=5)
                c.setFillColor(SAGE_DARK)
                c.setFont("Helvetica-Bold", 7.0)
                c.drawString(x2, y_after_ing - 0.04 * inch, "USE & SHELF LIFE:")
                draw_wrapped_block(c, r_use, x2, y_after_ing - 0.16 * inch,
                                   c2_w - 0.18 * inch, font="Times-Roman", size=7.2, leading=9.1, color=INK, max_lines=4)
                x3 = margin_x + c1_w + c2_w + 0.10 * inch
                c.setFillColor(SAGE_DARK)
                c.setFont("Helvetica-Bold", 7.0)
                c.drawString(x3, body_top - 0.15 * inch, "PREPARATION INSTRUCTIONS:")
                draw_wrapped_block(c, r_inst, x3, body_top - 0.28 * inch,
                                   c3_w - 0.18 * inch, font="Times-Roman", size=7.3, leading=9.5, color=INK, max_lines=10)
            c.showPage()
            page_num += 1

    # Pages 36-37: Quick-Reference Herbal Materia Medica Chart
    herbs_ref = [
        ("Chamomile", "Matricaria chamomilla", "Flowers", "Calming, digestive, soothing", "Tea, compress, salve", "Avoid if allergic to ragweed family"),
        ("Peppermint", "Mentha × piperita", "Leaves", "Cooling, carminative, clarifying", "Infusion, steam, roll-on", "May worsen severe acid reflux"),
        ("Ginger", "Zingiber officinale", "Rhizome", "Warming, circulatory, digestive", "Decoction, syrup, tonic", "Consult doctor if on blood thinners"),
        ("Elderberry", "Sambucus nigra", "Cooked Berries", "Seasonal immune & antioxidant", "Cooked syrup, oxymel", "Never eat raw berries or leaves"),
        ("Ashwagandha", "Withania somnifera", "Root", "Adaptogenic, grounding, restorative", "Warm milk tonic, tincture", "Avoid during pregnancy; check thyroid"),
        ("Lavender", "Lavandula angustifolia", "Flowering Buds", "Relaxing, aromatic, skin-soothing", "Tea, bath soak, skin gel", "Use essential oil externally diluted"),
        ("Echinacea", "Echinacea purpurea", "Root & Herb", "Short-term seasonal immune support", "Tincture, decoction", "Best for short 7–10 day cycles"),
        ("Nettle", "Urtica dioica", "Leaf & Root", "Mineral-rich nutritive, seasonal ease", "Long infusion, root tea", "Consult doctor if on diuretics"),
        ("Dandelion", "Taraxacum officinale", "Root & Leaf", "Bitter liver & gentle fluid balance", "Roasted root brew, leaf tea", "Avoid if bile ducts are blocked"),
        ("Calendula", "Calendula officinalis", "Blossoms", "Skin-comforting, gentle soothing", "Infused oil, salve, rinse", "Avoid if sensitive to Asteraceae"),
        ("Holy Basil (Tulsi)", "Ocimum tenuiflorum", "Leaves", "Adaptogenic clarity & mood balance", "Daily tea, tincture", "May mildly lower blood sugar"),
        ("Hawthorn", "Crataegus monogyna", "Berry, Leaf, Flower", "Traditional cardiovascular tonic", "Decoction, tincture", "Check with cardiologist if medicated"),
        ("Marshmallow", "Althaea officinalis", "Root & Leaf", "Demulcent, moistening, soothing", "Cold infusion, throat tea", "Space 1 hour from medications"),
        ("Lemon Balm", "Melissa officinalis", "Leaves", "Uplifting nervine, gentle calm", "Tea, glycerite, tincture", "Check with doctor if hypothyroid"),
        ("Turmeric", "Curcuma longa", "Rhizome", "Warming antioxidant & joint ease", "Golden paste, decoction", "Consult doctor if on anticoagulants"),
        ("Thyme", "Thymus vulgaris", "Aerial Herb", "Aromatic respiratory & throat care", "Steam inhalation, oxymel", "Use culinary doses during pregnancy"),
        ("Rosemary", "Salvia rosmarinus", "Needles", "Invigorating focus & scalp care", "Tea, hair rinse, steam", "Avoid high doses during pregnancy"),
        ("Valerian", "Valeriana officinalis", "Root", "Deep evening rest & relaxation", "Night elixir, tincture", "Avoid combining with sedatives")
    ]
    for q_idx in range(2):
        draw_page_chrome(c, W, H, page_num, "HERBAL QUICK-REFERENCE CHART")
        c.setFillColor(SAGE_DARK)
        c.setFont("Times-Bold", 16)
        c.drawCentredString(W / 2, 9.92 * inch, "QUICK-REFERENCE MATERIA MEDICA CHART")
        c.line(1.8 * inch, 9.76 * inch, W - 1.8 * inch, 9.76 * inch)
        headers = ["Common Name", "Botanical Name", "Part Used", "Primary Actions", "Preparations", "Safety Note"]
        col_xs = [0.55 * inch, 1.65 * inch, 3.05 * inch, 3.95 * inch, 5.45 * inch, 6.65 * inch]
        col_ws = [1.10 * inch, 1.40 * inch, 0.90 * inch, 1.50 * inch, 1.20 * inch, 1.30 * inch]
        y_tbl = 9.48 * inch
        c.setFillColor(SAGE_DARK)
        c.rect(0.55 * inch, y_tbl - 0.28 * inch, W - 1.10 * inch, 0.28 * inch, fill=1, stroke=0)
        c.setFillColor(colors.white)
        c.setFont("Helvetica-Bold", 7.5)
        for hx, hw, htxt in zip(col_xs, col_ws, headers):
            c.drawString(hx + 0.05 * inch, y_tbl - 0.18 * inch, htxt)
        y_tbl -= 0.28 * inch
        subset = herbs_ref[q_idx * 9 : (q_idx + 1) * 9]
        row_h = 0.88 * inch
        for r_idx, row_vals in enumerate(subset):
            c.setFillColor(SAGE_CARD if r_idx % 2 == 0 else colors.white)
            c.setStrokeColor(SAGE_BORDER)
            c.rect(0.55 * inch, y_tbl - row_h, W - 1.10 * inch, row_h, fill=1, stroke=1)
            for cx_i, cw_i, val in zip(col_xs, col_ws, row_vals):
                fnt = "Times-Bold" if cx_i == col_xs[0] else ("Times-Italic" if cx_i == col_xs[1] else "Times-Roman")
                draw_wrapped_block(c, val, cx_i + 0.05 * inch, y_tbl - 0.18 * inch, cw_i - 0.10 * inch,
                                   font=fnt, size=7.8, leading=10.2, color=INK, max_lines=5)
            y_tbl -= row_h
        c.showPage()
        page_num += 1

    # Page 38: Personal Apothecary Formulation Journal
    draw_page_chrome(c, W, H, page_num, "APOTHECARY JOURNAL")
    c.setFillColor(SAGE_DARK)
    c.setFont("Times-Bold", 17)
    c.drawCentredString(W / 2, 9.90 * inch, "PERSONAL APOTHECARY BATCH & NOTES LOG")
    c.line(2.0 * inch, 9.74 * inch, W - 2.0 * inch, 9.74 * inch)
    jy = 9.40 * inch
    for entry_i in range(4):
        bh = 2.05 * inch
        c.setFillColor(colors.white)
        c.setStrokeColor(SAGE_BORDER)
        c.roundRect(0.65 * inch, jy - bh, W - 1.30 * inch, bh, 5, fill=1, stroke=1)
        c.setFillColor(SAGE_BG)
        c.rect(0.65 * inch, jy - 0.30 * inch, W - 1.30 * inch, 0.30 * inch, fill=1, stroke=1)
        c.setFillColor(SAGE_DARK)
        c.setFont("Helvetica-Bold", 8.5)
        c.drawString(0.80 * inch, jy - 0.20 * inch, f"BATCH #{entry_i + 1}   |   RECIPE / HERB NAME: ____________________________________   DATE: ______________")
        for ln_i in range(4):
            ly = jy - 0.62 * inch - ln_i * 0.35 * inch
            c.setStrokeColor(SAGE_BORDER)
            c.line(0.80 * inch, ly, W - 0.80 * inch, ly)
        jy -= bh + 0.16 * inch
    c.showPage()
    page_num += 1

    # Pages 39-40: Alphabetical Herb Index & Apothecary Conversion Chart
    draw_page_chrome(c, W, H, page_num, "MEASUREMENTS & CONVERSIONS")
    c.setFillColor(SAGE_DARK)
    c.setFont("Times-Bold", 17)
    c.drawCentredString(W / 2, 9.90 * inch, "APOTHECARY MEASUREMENTS & RATIO GUIDE")
    c.line(2.0 * inch, 9.74 * inch, W - 2.0 * inch, 9.74 * inch)
    conv_rows = [
        ("1 Teaspoon (tsp)", "5 ml", "Approx. 1–2 g dried leaf / 3–4 g root"),
        ("1 Tablespoon (tbsp)", "15 ml (3 tsp)", "Approx. 3–5 g dried leaf / 8–10 g root"),
        ("1 Fluid Ounce (fl oz)", "30 ml (2 tbsp)", "Standard dropper bottle size"),
        ("1 Cup", "240 ml (8 fl oz)", "Standard single herbal tea serving"),
        ("1 Pint Jar", "475 ml (16 fl oz)", "Ideal vessel for small-batch tinctures"),
        ("1 Quart Jar", "950 ml (32 fl oz)", "Standard nourishing infusion jar"),
        ("Standard Folk Tincture", "1:5 Herb-to-Liquid", "1 part dried herb by weight to 5 parts menstruum"),
        ("Standard Salve Ratio", "1 oz Beeswax : 1 cup Oil", "Yields firm, smooth topical botanical balm")
    ]
    cy_t = 9.35 * inch
    for col1, col2, col3 in conv_rows:
        c.setFillColor(SAGE_CARD)
        c.setStrokeColor(SAGE_BORDER)
        c.rect(0.75 * inch, cy_t - 0.50 * inch, W - 1.50 * inch, 0.50 * inch, fill=1, stroke=1)
        c.setFillColor(SAGE_DARK)
        c.setFont("Helvetica-Bold", 9.5)
        c.drawString(0.90 * inch, cy_t - 0.30 * inch, col1)
        c.setFillColor(INK)
        c.setFont("Times-Bold", 9.5)
        c.drawString(2.85 * inch, cy_t - 0.30 * inch, col2)
        c.setFont("Times-Roman", 9.5)
        c.drawString(4.35 * inch, cy_t - 0.30 * inch, col3)
        cy_t -= 0.55 * inch
    c.showPage()
    page_num += 1

    # Page 40: Closing Apothecary Blessing & Notes
    draw_page_chrome(c, W, H, page_num, "CLOSING NOTES")
    c.setFillColor(SAGE_DARK)
    c.setFont("Times-Bold", 20)
    c.drawCentredString(W / 2, 7.60 * inch, "MAY YOUR HOME APOTHECARY FLOURISH")
    c.line(2.2 * inch, 7.42 * inch, W - 2.2 * inch, 7.42 * inch)
    draw_herb_icon(c, "chamomile", W / 2 - 1.2 * inch, 6.20 * inch, scale=1.8)
    draw_herb_icon(c, "tulsi", W / 2, 6.20 * inch, scale=1.8)
    draw_herb_icon(c, "lavender", W / 2 + 1.2 * inch, 6.20 * inch, scale=1.8)
    draw_wrapped_block(
        c,
        "Every cup of steeped chamomile, every jar of golden calendula oil, and every simmered pot of spiced elderberry syrup connects your kitchen to centuries of gentle botanical stewardship. Keep learning, label your jars with care, and honor the timeless wisdom of plants.",
        1.25 * inch, 4.95 * inch, W - 2.50 * inch, font="Times-Italic", size=11.5, leading=17, color=INK, max_lines=6
    )
    c.setFillColor(SAGE_DARK)
    c.setFont("Times-Bold", 12)
    c.drawCentredString(W / 2, 3.35 * inch, "— Md Moinul Islam —")
    c.save()

def draw_vintage_floral_corner(c, cx, cy, flip_x=1, flip_y=1):
    c.saveState()
    c.translate(cx, cy)
    c.scale(flip_x, flip_y)
    # Golden botanical vine & rose-chamomile corner cluster matching vintage apothecary cover
    c.setStrokeColor(GOLD_MUTED)
    c.setLineWidth(1.5)
    p = c.beginPath()
    p.moveTo(0, 0)
    p.curveTo(0.45 * inch, 0.12 * inch, 0.85 * inch, 0.45 * inch, 1.25 * inch, 1.05 * inch)
    p.moveTo(0.15 * inch, 0.05 * inch)
    p.curveTo(0.65 * inch, 0.05 * inch, 1.15 * inch, 0.18 * inch, 1.65 * inch, 0.42 * inch)
    p.moveTo(0.05 * inch, 0.15 * inch)
    p.curveTo(0.08 * inch, 0.65 * inch, 0.22 * inch, 1.15 * inch, 0.48 * inch, 1.62 * inch)
    c.drawPath(p, stroke=1, fill=0)

    c.setFillColor(colors.Color(86/255, 118/255, 88/255))
    for lx, ly, ang in [(0.55, 0.22, 25), (0.95, 0.55, 45), (1.35, 0.30, 15), (0.28, 0.85, 65), (0.42, 1.32, 75)]:
        c.saveState()
        c.translate(lx * inch, ly * inch)
        c.rotate(ang)
        c.ellipse(-0.18 * inch, -0.06 * inch, 0.18 * inch, 0.06 * inch, fill=1, stroke=1)
        c.restoreState()

    for fx, fy, rad_sz, col in [
        (0.38, 0.36, 0.22, colors.Color(196/255, 112/255, 118/255)),
        (0.88, 0.82, 0.16, GOLD_BRIGHT),
        (1.42, 0.38, 0.14, colors.Color(218/255, 172/255, 112/255)),
        (0.36, 1.38, 0.14, colors.Color(178/255, 132/255, 176/255))
    ]:
        c.setFillColor(col)
        for a in range(0, 360, 45):
            r = math.radians(a)
            c.circle(fx * inch + math.cos(r) * rad_sz * 0.55 * inch,
                     fy * inch + math.sin(r) * rad_sz * 0.55 * inch,
                     rad_sz * 0.42 * inch, fill=1, stroke=0)
        c.setFillColor(PLUM_DARK)
        c.circle(fx * inch, fy * inch, rad_sz * 0.28 * inch, fill=1, stroke=0)
    c.restoreState()

def build_cover(pdf_path, pages=40):
    # Exact KDP 8.5 x 11 Wraparound Cover Dimensions (Standard Color / White Paper: 0.002252 in/page)
    trim_w, trim_h = 8.5 * inch, 11.0 * inch
    bleed = 0.125 * inch
    spine_w = max(0.09 * inch, pages * 0.002252 * inch)
    total_w = bleed + trim_w + spine_w + trim_w + bleed
    total_h = bleed + trim_h + bleed

    c = canvas.Canvas(pdf_path, pagesize=(total_w, total_h))
    c.setTitle("The Home Apothecary & Herbal Remedies Handbook — Cover")

    # Deep Vintage Plum Background
    c.setFillColor(PLUM_BG)
    c.rect(0, 0, total_w, total_h, fill=1, stroke=0)

    back_x0 = bleed
    spine_x0 = bleed + trim_w
    front_x0 = spine_x0 + spine_w

    # Spine Subtle Accent
    c.setFillColor(PLUM_DARK)
    c.rect(spine_x0, 0, spine_w, total_h, fill=1, stroke=0)

    # Front Cover Double Ornate Gold Frame + Botanical Corners
    fx_center = front_x0 + trim_w / 2
    pad = 0.52 * inch
    c.setStrokeColor(GOLD_BRIGHT)
    c.setLineWidth(2.0)
    c.rect(front_x0 + pad, bleed + pad, trim_w - 2 * pad, trim_h - 2 * pad)
    c.setLineWidth(0.7)
    c.rect(front_x0 + pad + 0.10 * inch, bleed + pad + 0.10 * inch,
           trim_w - 2 * pad - 0.20 * inch, trim_h - 2 * pad - 0.20 * inch)

    draw_vintage_floral_corner(c, front_x0 + pad + 0.08 * inch, bleed + pad + 0.08 * inch, 1, 1)
    draw_vintage_floral_corner(c, front_x0 + trim_w - pad - 0.08 * inch, bleed + pad + 0.08 * inch, -1, 1)
    draw_vintage_floral_corner(c, front_x0 + pad + 0.08 * inch, bleed + trim_h - pad - 0.08 * inch, 1, -1)
    draw_vintage_floral_corner(c, front_x0 + trim_w - pad - 0.08 * inch, bleed + trim_h - pad - 0.08 * inch, -1, -1)

    # Front Cover Typography (Gold Foil Look)
    c.setFillColor(GOLD_BRIGHT)
    c.setFont("Helvetica-Bold", 10.5)
    c.drawCentredString(fx_center, bleed + 9.25 * inch, "ILLUSTRATED BOTANICAL FORMULARY • 112 REMEDIES")

    c.setFont("Times-Bold", 36)
    c.drawCentredString(fx_center, bleed + 8.35 * inch, "THE HOME")
    c.drawCentredString(fx_center, bleed + 7.75 * inch, "APOTHECARY")
    c.setFont("Times-Bold", 24)
    c.drawCentredString(fx_center, bleed + 7.20 * inch, "& HERBAL REMEDIES")
    c.drawCentredString(fx_center, bleed + 6.78 * inch, "HANDBOOK")

    # Central Botanical Medallion
    med_y = bleed + 4.75 * inch
    c.setFillColor(PLUM_DARK)
    c.setStrokeColor(GOLD_BRIGHT)
    c.setLineWidth(1.8)
    c.circle(fx_center, med_y, 1.35 * inch, fill=1, stroke=1)
    c.setLineWidth(0.6)
    c.circle(fx_center, med_y, 1.24 * inch, fill=0, stroke=1)
    draw_herb_icon(c, "chamomile", fx_center - 0.55 * inch, med_y, scale=1.7)
    draw_herb_icon(c, "elderberry", fx_center, med_y + 0.08 * inch, scale=1.9)
    draw_herb_icon(c, "rosemary", fx_center + 0.55 * inch, med_y, scale=1.7)

    c.setFillColor(CREAM_PAPER)
    c.setFont("Times-Italic", 13)
    c.drawCentredString(fx_center, bleed + 2.85 * inch, "Step-by-Step Teas, Tinctures, Syrups, Salves &")
    c.drawCentredString(fx_center, bleed + 2.60 * inch, "Traditional Remedies Across 14 Wellness Areas")

    c.setStrokeColor(GOLD_MUTED)
    c.line(fx_center - 1.8 * inch, bleed + 2.25 * inch, fx_center + 1.8 * inch, bleed + 2.25 * inch)
    c.setFillColor(GOLD_BRIGHT)
    c.setFont("Times-Bold", 16)
    c.drawCentredString(fx_center, bleed + 1.75 * inch, "Md Moinul Islam")

    # Back Cover Design & Blurb
    bx_center = back_x0 + trim_w / 2
    c.setStrokeColor(GOLD_MUTED)
    c.setLineWidth(1.2)
    c.rect(back_x0 + pad, bleed + pad, trim_w - 2 * pad, trim_h - 2 * pad)
    c.setFillColor(GOLD_BRIGHT)
    c.setFont("Times-Bold", 20)
    c.drawCentredString(bx_center, bleed + 9.20 * inch, "CRAFT TIME-HONORED HERBAL REMEDIES AT HOME")
    c.line(bx_center - 2.4 * inch, bleed + 9.00 * inch, bx_center + 2.4 * inch, bleed + 9.00 * inch)

    back_blurb = (
        "Discover the comforting art of traditional home herbalism with 112 clear, well-organized formulations "
        "covering 14 essential areas of daily wellness—from restful sleep, seasonal immune care, and respiratory "
        "comfort to digestive harmony, skin nourishment, and outdoor herbal first aid."
    )
    draw_wrapped_block(c, back_blurb, back_x0 + 1.05 * inch, bleed + 8.55 * inch, trim_w - 2.10 * inch,
                       font="Times-Roman", size=11.5, leading=16.5, color=CREAM_PAPER, max_lines=6)

    bullets = [
        "• 112 Illustrated Recipe Cards with exact weights, step-by-step instructions, and shelf-life guidance",
        "• Dedicated Safety & Contraindication Notes on every single remedy card",
        "• Quick-Reference Materia Medica Chart, Conversion Tables & Personal Batch Journal"
    ]
    by = bleed + 6.90 * inch
    for b_txt in bullets:
        by = draw_wrapped_block(c, b_txt, back_x0 + 1.15 * inch, by, trim_w - 2.30 * inch,
                                font="Times-Italic", size=11, leading=15.5, color=GOLD_BRIGHT, max_lines=3) - 0.14 * inch

    # KDP Barcode Safe Box (Bottom Right of Back Cover)
    c.setFillColor(colors.white)
    c.rect(back_x0 + trim_w - 2.65 * inch, bleed + 0.85 * inch, 2.0 * inch, 1.2 * inch, fill=1, stroke=0)
    c.save()

if __name__ == "__main__":
    build_interior("output/Interior_Color_40p.pdf")
    build_cover("output/Cover_Wrap_40p.pdf", pages=40)
    print("Successfully built 40-page Interior and Cover PDFs!")
