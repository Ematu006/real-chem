#!/usr/bin/env python3
"""
Structure and reaction-scheme rendering for CHEM 8C question banks.

Two public helpers:

    render_molecule(smiles, path, ...)   -> single 2D structure, transparent PNG
    render_scheme(spec, path, ...)       -> reactants / arrow+reagents / products

Molecules come from RDKit (Cairo backend); schemes are composited with Pillow so
that reagent text can sit above the arrow, which RDKit's reaction drawing cannot
do. Everything is rendered at SCALE x and the PNG carries no background, so the
images read correctly against Canvas light and dark themes.
"""

import os

from PIL import Image, ImageDraw, ImageFont
from rdkit import Chem
from rdkit.Chem import rdDepictor
from rdkit.Chem.Draw import rdMolDraw2D

rdDepictor.SetPreferCoordGen(True)

# Supersampling factor. Every geometry constant below is multiplied by this and
# the HTML then requests the image at 1/SCALE of its pixel width, so the browser
# always downscales. 3x keeps the thin reagent-caption strokes crisp; 2x left
# them visibly soft.
SCALE = 3


def _dejavu(name):
    # The system copy on Linux; elsewhere (macOS) the same font from fonts/.
    for folder in ("/usr/share/fonts/truetype/dejavu",
                   os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")):
        path = os.path.join(folder, name)
        if os.path.exists(path):
            return path
    raise FileNotFoundError(f"{name}: install fonts-dejavu-core or restore fonts/")


FONT_PATH = _dejavu("DejaVuSans.ttf")
FONT_PATH_BOLD = _dejavu("DejaVuSans-Bold.ttf")

# Near-black, but not pure black: stays legible if Canvas ever renders it on a
# dark card, and matches the body text weight better than #000.
INK = (26, 26, 26, 255)


# --------------------------------------------------------------------------
# molecules
# --------------------------------------------------------------------------

def _mol_from_smiles(smiles):
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        raise ValueError(f"RDKit could not parse SMILES: {smiles!r}")
    rdDepictor.Compute2DCoords(mol)
    return mol


BOND_LENGTH = 26          # px (pre-SCALE); fixed so every structure shares a scale


def render_molecule(smiles, path, width=260, height=200, font_scale=0.85):
    """Draw one molecule to a transparent PNG. Returns (path, size)."""
    mol = _mol_from_smiles(smiles)
    w, h = width * SCALE, height * SCALE

    drawer = rdMolDraw2D.MolDraw2DCairo(w, h)
    opts = drawer.drawOptions()
    opts.clearBackground = False          # transparent
    opts.bondLineWidth = 2 * SCALE
    opts.multipleBondOffset = 0.18
    opts.additionalAtomLabelPadding = 0.08
    # Without a fixed bond length RDKit zooms each molecule to fill its canvas,
    # so a four-carbon answer choice would be drawn noticeably larger than an
    # aromatic one sitting next to it in the same question.
    opts.fixedBondLength = BOND_LENGTH * SCALE
    opts.atomLabelDeuteriumTritium = True   # render [2H] as D, not "2H"
    opts.minFontSize = int(12 * SCALE * font_scale)
    opts.maxFontSize = int(16 * SCALE * font_scale)
    opts.setBackgroundColour((1, 1, 1, 0))
    opts.setSymbolColour(tuple(c / 255 for c in INK[:3]) + (1.0,))

    rdMolDraw2D.PrepareAndDrawMolecule(drawer, mol)
    drawer.FinishDrawing()

    with open(path, "wb") as fh:
        fh.write(drawer.GetDrawingText())

    return path, _trim(path)


def _trim(path, pad=6):
    """Crop transparent margin so panels pack tightly. Returns final size."""
    img = Image.open(path).convert("RGBA")
    bbox = img.split()[-1].getbbox()       # alpha channel bounds
    if bbox:
        pad = pad * SCALE
        left = max(bbox[0] - pad, 0)
        top = max(bbox[1] - pad, 0)
        right = min(bbox[2] + pad, img.width)
        bottom = min(bbox[3] + pad, img.height)
        img = img.crop((left, top, right, bottom))
    img.save(path)
    return img.size


# --------------------------------------------------------------------------
# scheme composition
# --------------------------------------------------------------------------

def _parse_runs(text):
    """
    Split markup into (substring, mode) runs, mode in {"base","sub","sup"}.

    Markup is deliberately minimal:  H_3O^+   CO_2   H_2SO_4   CH_3C{\\u2261}N
    Use braces for multi-character scripts:  ^{2-}  _{n+1}
    """
    runs, buf, i = [], "", 0
    while i < len(text):
        ch = text[i]
        if ch in "_^" and i + 1 < len(text):
            if buf:
                runs.append((buf, "base"))
                buf = ""
            mode = "sub" if ch == "_" else "sup"
            if text[i + 1] == "{":
                end = text.index("}", i + 2)
                runs.append((text[i + 2:end], mode))
                i = end + 1
            else:
                runs.append((text[i + 1], mode))
                i += 2
        else:
            buf += ch
            i += 1
    if buf:
        runs.append((buf, "base"))
    return runs


def _measure_runs(runs, base_font, small_font, probe):
    return sum(probe.textlength(t, font=base_font if m == "base" else small_font)
               for t, m in runs)


def _text_block(lines, size, bold=False, leading=1.30, color=INK):
    """
    Render stacked lines of chemical text to a tight transparent image.

    Sub/superscripts are drawn as offset runs at ~70% size rather than with the
    Unicode subscript/superscript code points. Those glyphs are so small at
    caption sizes that they anti-alias to near-zero alpha and effectively vanish
    once the PNG is composited over a page background.
    """
    if not lines:
        return Image.new("RGBA", (1, 1), (0, 0, 0, 0))

    path = FONT_PATH_BOLD if bold else FONT_PATH
    base_font = ImageFont.truetype(path, size * SCALE)
    small_font = ImageFont.truetype(path, max(1, int(size * SCALE * 0.70)))
    ascent, descent = base_font.getmetrics()
    line_h = int((ascent + descent) * leading)

    sub_dy = int(size * SCALE * 0.20)
    sup_dy = -int(size * SCALE * 0.30)

    probe = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    parsed = [_parse_runs(line) for line in lines]
    width = max(_measure_runs(r, base_font, small_font, probe) for r in parsed)

    pad = 3 * SCALE
    img = Image.new("RGBA", (int(width) + pad * 2, line_h * len(lines) + pad * 2),
                    (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    for i, runs in enumerate(parsed):
        run_w = _measure_runs(runs, base_font, small_font, probe)
        x = (img.width - run_w) / 2
        baseline = pad + i * line_h + (line_h + ascent) / 2 - descent / 2
        for text, mode in runs:
            font = base_font if mode == "base" else small_font
            dy = 0 if mode == "base" else (sub_dy if mode == "sub" else sup_dy)
            draw.text((x, baseline + dy), text, font=font, fill=color, anchor="ls")
            x += probe.textlength(text, font=font)

    return img


def _arrow(above=(), below=(), text_size=12, min_len=90):
    """
    Reaction arrow with reagent lines above and conditions below.

    The panel is padded symmetrically so the shaft lands on the panel's vertical
    centre; otherwise _hstack centres the whole block and the arrow drifts below
    the centreline of the structures beside it.
    """
    above, below = list(above), list(below)
    # A bare "?" standing in for unknown reagents is a glyph, not a caption --
    # at caption size it reads as a stray speck above the arrow.
    top_size = 19 if above == ["?"] else text_size
    top = _text_block(above, top_size)
    bottom = _text_block(below, text_size)

    shaft = max(min_len * SCALE, top.width + 16 * SCALE, bottom.width + 16 * SCALE)
    head = 9 * SCALE
    lw = max(2, int(1.6 * SCALE))
    gap = 6 * SCALE

    band = max(top.height if above else 0, bottom.height if below else 0) + gap
    height = band * 2 + head * 2
    img = Image.new("RGBA", (shaft, height), (0, 0, 0, 0))
    y = height // 2

    if above:
        img.paste(top, ((shaft - top.width) // 2, y - head - gap - top.height), top)
    if below:
        img.paste(bottom, ((shaft - bottom.width) // 2, y + head + gap), bottom)

    draw = ImageDraw.Draw(img)
    draw.line([(0, y), (shaft - head, y)], fill=INK, width=lw)
    draw.polygon([(shaft, y), (shaft - head, y - head * 0.55),
                  (shaft - head, y + head * 0.55)], fill=INK)

    return img


def _hstack(panels, spacing=10):
    """Center panels on a shared baseline, left to right."""
    panels = [p for p in panels if p is not None]
    spacing = spacing * SCALE
    width = sum(p.width for p in panels) + spacing * (len(panels) - 1)
    height = max(p.height for p in panels)
    out = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    x = 0
    for p in panels:
        out.paste(p, (x, (height - p.height) // 2), p)
        x += p.width + spacing
    return out


def render_scheme(spec, path, mol_width=230, mol_height=180):
    """
    Compose a reaction scheme.

    spec is a list of parts, each one of:
        ("mol",   smiles)          a structure
        ("text",  "＋" or "?")      literal text panel
        ("arrow", [above...], [below...])
    """
    tmp = path + ".part.png"
    panels = []

    for part in spec:
        kind = part[0]
        if kind == "mol":
            render_molecule(part[1], tmp, width=mol_width, height=mol_height)
            panels.append(Image.open(tmp).convert("RGBA").copy())
        elif kind == "text":
            size = part[2] if len(part) > 2 else 15
            panels.append(_text_block([part[1]], size))
        elif kind == "arrow":
            above = part[1] if len(part) > 1 else ()
            below = part[2] if len(part) > 2 else ()
            panels.append(_arrow(above, below))
        elif kind == "img":
            # A pre-made PNG (a plot, a schematic) rather than a rendered
            # molecule. Supplied at final pixel size; scaled if a width is given.
            im = Image.open(part[1]).convert("RGBA")
            if len(part) > 2 and part[2]:
                w = int(part[2]) * SCALE
                im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
            panels.append(im)
        else:
            raise ValueError(f"unknown scheme part: {kind!r}")

    if os.path.exists(tmp):
        os.remove(tmp)

    out = _hstack(panels)

    # Pad to an exact multiple of SCALE. The HTML serves these at width/SCALE;
    # if the pixel width is not divisible the browser lands on a fractional
    # ratio (e.g. 511px shown at 255 = 2.004x) and resamples every stroke, which
    # is what made the reagent captions look blurry.
    pad = 4 * SCALE
    w = _round_up(out.width + pad * 2, SCALE)
    h = _round_up(out.height + pad * 2, SCALE)
    canvas = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    canvas.paste(out, ((w - out.width) // 2, (h - out.height) // 2), out)
    canvas.save(path)
    return path, canvas.size


def _round_up(value, multiple):
    return -(-value // multiple) * multiple
