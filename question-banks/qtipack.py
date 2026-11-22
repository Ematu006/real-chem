#!/usr/bin/env python3
"""
Reusable QTI 1.2 packaging engine for the CHEM 8C question banks.

Chapter data files (build_qti.py = Ch. 20, build_ch21.py = Ch. 21) define a
BANKS structure and call build_all(); everything below is shared.

Structures and reaction schemes are rendered with RDKit + Pillow (see
chemdraw.py) into web_resources/, declared in the manifest as webcontent, and
referenced from the question HTML with %24IMS-CC-FILEBASE%24 -- the same
convention Canvas itself emits when exporting a quiz with images.

One bank per zip: Canvas New Quizzes imports a single item bank per QTI
package, so several objectbanks sharing a zip would silently lose all but the
first.

Each bank is also written as Torus activities (toruspack.py) to
<bank dir>/torus/bank.json, reusing the same rendered images; torus_push.py
sends those to the Torus course.

Bank fields:
    id, zip_name, title, description, questions

Question fields:
    title, source, stem, choices, correct, feedback
    scheme      optional reaction scheme for the stem, as a chemdraw spec
    scheme_alt  alt text for that image (required if scheme is set)
    choice_mols optional list, parallel to choices, of (spec, alt) pairs;
                when present the rendered structure replaces the choice text
                and `choices` is used only as the alt/fallback label
"""

import os
import shutil
import zipfile
from xml.sax.saxutils import escape

import chemdraw
import toruspack

IMG_SUBDIR = "web_resources"

# Canvas rewrites this token to the course-files location on import.
FILEBASE = "%24IMS-CC-FILEBASE%24"


# --------------------------------------------------------------------------
# Scheme-spec helpers, re-exported for chapter files
# --------------------------------------------------------------------------

def mol(smiles):
    return ("mol", smiles)


def txt(s, size=15):
    return ("text", s, size)


def arrow(above=(), below=()):
    return ("arrow", list(above), list(below))


def img(path, width=None):
    """A pre-made PNG panel (plot, schematic) instead of a rendered molecule."""
    return ("img", path, width)


QMARK = ("text", "?", 24)
PLUS = ("text", "+", 20)


# --------------------------------------------------------------------------
# Image generation
# --------------------------------------------------------------------------

def generate_images(bank, img_dir):
    """Render one bank's schemes and structures. Records filenames on each question."""
    os.makedirs(img_dir, exist_ok=True)
    made = []

    for qi, q in enumerate(bank["questions"], 1):
        prefix = f"{bank['id']}_q{qi:02d}"

        # Bigger structures (fused rings, triaryl carbinols) need a roomier
        # canvas: bond length is pinned globally, so RDKit clips rather than
        # shrinking when a molecule outgrows its box.
        sw, sh = q.get("scheme_mol_size", (230, 180))
        cw, ch = q.get("choice_mol_size", (200, 165))

        if q.get("scheme"):
            name = f"{prefix}_scheme.png"
            _, size = chemdraw.render_scheme(q["scheme"], os.path.join(img_dir, name),
                                             mol_width=sw, mol_height=sh)
            q["_scheme_img"] = (name, size)
            made.append((name, size))

        if q.get("choice_mols"):
            q["_choice_imgs"] = []
            for ci, (spec, alt) in enumerate(q["choice_mols"]):
                name = f"{prefix}_c{ci + 1}.png"
                _, size = chemdraw.render_scheme(
                    spec, os.path.join(img_dir, name),
                    mol_width=cw, mol_height=ch)
                q["_choice_imgs"].append((name, alt, size))
                made.append((name, size))

    return made


def _img_tag(name, alt, size, max_css_width):
    """Half the pixel width, because everything is rendered at 2x."""
    css_w = min(size[0] // chemdraw.SCALE, max_css_width)
    return (f'<img src="{FILEBASE}/{IMG_SUBDIR}/{name}" alt="{escape(alt, {chr(34): "&quot;"})}" '
            f'width="{css_w}" style="max-width:100%;height:auto;">')


# --------------------------------------------------------------------------
# QTI emitters
# --------------------------------------------------------------------------

def item_xml(bank_id, index, q):
    ident = f"{bank_id}_i{index:03d}"
    answer_ids = [str(1000 + index * 10 + n) for n in range(len(q["choices"]))]
    correct_id = answer_ids[q["correct"]]

    stem = q["stem"]
    if q.get("_scheme_img"):
        name, size = q["_scheme_img"]
        stem += '<p>' + _img_tag(name, q["scheme_alt"], size, 620) + '</p>'
    if q.get("source"):
        stem += f'<!-- source: {q["source"]} -->'

    choice_html = []
    for n, text in enumerate(q["choices"]):
        if q.get("_choice_imgs"):
            name, alt, size = q["_choice_imgs"][n]
            choice_html.append(_img_tag(name, alt, size, 300))
        else:
            choice_html.append(text)

    labels = "\n".join(
        f'          <response_label ident="{aid}">\n'
        f'            <material><mattext texttype="text/html">{escape(html)}</mattext></material>\n'
        f'          </response_label>'
        for aid, html in zip(answer_ids, choice_html)
    )

    # Feedback is optional. Items that omit it (a reused exam, say, where the
    # explanation would give away reasoning) emit neither the trigger nor the
    # feedback block, rather than an empty one.
    feedback = q.get("feedback") or ""
    if feedback:
        fb_trigger = ('        <respcondition continue="Yes">\n'
                      '          <conditionvar>\n'
                      '            <other/>\n'
                      '          </conditionvar>\n'
                      '          <displayfeedback feedbacktype="Response" '
                      'linkrefid="general_fb"/>\n'
                      '        </respcondition>\n')
        fb_block = ('      <itemfeedback ident="general_fb">\n'
                    '        <flow_mat>\n'
                    '          <material>\n'
                    f'            <mattext texttype="text/html">{escape(feedback)}'
                    '</mattext>\n'
                    '          </material>\n'
                    '        </flow_mat>\n'
                    '      </itemfeedback>\n')
    else:
        fb_trigger = fb_block = ""

    return f"""    <item ident="{ident}" title="{escape(q['title'])}">
      <itemmetadata>
        <qtimetadata>
          <qtimetadatafield>
            <fieldlabel>question_type</fieldlabel>
            <fieldentry>multiple_choice_question</fieldentry>
          </qtimetadatafield>
          <qtimetadatafield>
            <fieldlabel>points_possible</fieldlabel>
            <fieldentry>1.0</fieldentry>
          </qtimetadatafield>
          <qtimetadatafield>
            <fieldlabel>original_answer_ids</fieldlabel>
            <fieldentry>{','.join(answer_ids)}</fieldentry>
          </qtimetadatafield>
          <qtimetadatafield>
            <fieldlabel>assessment_question_identifierref</fieldlabel>
            <fieldentry>{ident}_aq</fieldentry>
          </qtimetadatafield>
        </qtimetadata>
      </itemmetadata>
      <presentation>
        <material>
          <mattext texttype="text/html">{escape(stem)}</mattext>
        </material>
        <response_lid ident="response1" rcardinality="Single">
          <render_choice>
{labels}
          </render_choice>
        </response_lid>
      </presentation>
      <resprocessing>
        <outcomes>
          <decvar maxvalue="100" minvalue="0" varname="SCORE" vartype="Decimal"/>
        </outcomes>
{fb_trigger}        <respcondition continue="No">
          <conditionvar>
            <varequal respident="response1">{correct_id}</varequal>
          </conditionvar>
          <setvar action="Set" varname="SCORE">100</setvar>
        </respcondition>
      </resprocessing>
{fb_block}    </item>"""


def bank_xml(bank):
    items = "\n".join(
        item_xml(bank["id"], i + 1, q) for i, q in enumerate(bank["questions"])
    )
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<questestinterop xmlns="http://www.imsglobal.org/xsd/ims_qtiasiv1p2"
                 xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
                 xsi:schemaLocation="http://www.imsglobal.org/xsd/ims_qtiasiv1p2 http://www.imsglobal.org/xsd/ims_qtiasiv1p2p1.xsd">
  <objectbank ident="{bank['id']}">
    <qtimetadata>
      <qtimetadatafield>
        <fieldlabel>bank_title</fieldlabel>
        <fieldentry>{escape(bank['title'])}</fieldentry>
      </qtimetadatafield>
    </qtimetadata>
{items}
  </objectbank>
</questestinterop>
"""


def manifest_xml(bank, images):
    bank_res = (
        f'    <resource identifier="res_{bank["id"]}" type="imsqti_xmlv1p2" '
        f'href="{bank["id"]}.xml">\n'
        f'      <file href="{bank["id"]}.xml"/>\n'
        f'    </resource>'
    )
    files = "\n".join(
        f'      <file href="{IMG_SUBDIR}/{name}"/>' for name, _ in images
    )
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<manifest identifier="{bank['id']}_manifest"
          xmlns="http://www.imsglobal.org/xsd/imscp_v1p1"
          xmlns:lom="http://ltsc.ieee.org/xsd/imsccv1p1/LOM/resource"
          xmlns:imsmd="http://www.imsglobal.org/xsd/imsmd_v1p2"
          xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
          xsi:schemaLocation="http://www.imsglobal.org/xsd/imscp_v1p1 http://www.imsglobal.org/xsd/imscp_v1p1.xsd">
  <metadata>
    <schema>IMS Content</schema>
    <schemaversion>1.1.3</schemaversion>
  </metadata>
  <organizations/>
  <resources>
{bank_res}
    <resource identifier="res_web_resources" type="webcontent" href="{IMG_SUBDIR}/">
{files}
    </resource>
  </resources>
</manifest>
"""


def review_markdown(banks):
    """Plain-text proofing copy of every item, answer key included."""
    import re

    def plain(html):
        html = re.sub(r"<!--.*?-->", "", html, flags=re.S)
        html = re.sub(r"</(p|li|ol|ul)>", "\n", html)
        html = re.sub(r"<li>", "  - ", html)
        html = re.sub(r"<[^>]+>", "", html)
        for ent, ch in [("&nbsp;", " "), ("&rarr;", "->"), ("&mdash;", "--"),
                        ("&ndash;", "-"), ("&equiv;", "="), ("&asymp;", "~"),
                        ("&minus;", "-"), ("&prime;", "'"), ("&amp;", "&")]:
            html = html.replace(ent, ch)
        return re.sub(r"\n{3,}", "\n\n", html).strip()

    out = ["# CHEM 8C U26 - Ch. 20 Question Banks (review copy)\n",
           "Generated by `build_qti.py`. Edit the BANKS data there, not this file.\n"]
    for bank in banks:
        out.append(f"\n## {bank['title']}\n\n{bank['description']}\n")
        for i, q in enumerate(bank["questions"], 1):
            out.append(f"\n### Q{i}. {q['title']}\n")
            out.append(f"*Source: {q['source']}*\n")
            out.append(plain(q["stem"]) + "\n")
            if q.get("_scheme_img"):
                out.append(f"![{q['scheme_alt']}]"
                           f"({bank['id']}/{IMG_SUBDIR}/{q['_scheme_img'][0]})\n")
            for n, choice in enumerate(q["choices"]):
                mark = " **<-- correct**" if n == q["correct"] else ""
                if q.get("_choice_imgs"):
                    name, alt, _ = q["_choice_imgs"][n]
                    out.append(f"{chr(65 + n)}. "
                               f"![{alt}]({bank['id']}/{IMG_SUBDIR}/{name}) "
                               f"*({plain(choice)})*{mark}")
                else:
                    out.append(f"{chr(65 + n)}. {plain(choice)}{mark}")
            if q.get("feedback"):
                out.append("\n**Feedback shown to students:**\n")
                out.append(plain(q["feedback"]) + "\n")
    return "\n".join(out) + "\n"


def preview_html(banks, img_dirs, heading):
    """
    Single self-contained page for proofreading: images inlined as data URIs so
    the file can be opened or emailed on its own. Not part of the Canvas import.
    """
    import base64

    def data_uri(bank_id, name):
        with open(os.path.join(img_dirs[bank_id], name), "rb") as fh:
            return "data:image/png;base64," + base64.b64encode(fh.read()).decode()

    parts = ["""<!doctype html><meta charset="utf-8">
<title>__HEADING__ - question bank preview</title>
<style>
 body{font:16px/1.55 system-ui,sans-serif;max-width:820px;margin:2rem auto;padding:0 1rem;color:#1a1a1a}
 h1{font-size:1.5rem} h2{margin-top:2.5rem;border-bottom:2px solid #ddd;padding-bottom:.3rem}
 .q{border:1px solid #ddd;border-radius:8px;padding:1rem 1.25rem;margin:1.5rem 0}
 .src{color:#666;font-size:.85rem}
 ol.choices{list-style:upper-alpha;padding-left:1.5rem}
 ol.choices li{margin:.5rem 0;padding:.35rem .5rem;border-radius:5px}
 li.correct{background:#e7f6e7;outline:1px solid #9c9}
 .fb{background:#f7f7f9;border-left:3px solid #bbb;padding:.6rem .9rem;margin-top:.9rem;font-size:.94rem}
 img{vertical-align:middle}
 @media(prefers-color-scheme:dark){
   body{background:#161616;color:#eee} .q{border-color:#444} h2{border-color:#444}
   .fb{background:#222;border-color:#555} li.correct{background:#1e3a1e;outline-color:#4a7a4a}
   img{filter:invert(1) hue-rotate(180deg)}
 }
</style>
<h1>__HEADING__</h1>
<p class="src">Preview only. Correct answers highlighted; students see the feedback after submitting.</p>""".replace("__HEADING__", heading)]

    for bank in banks:
        parts.append(f"<h2>{bank['title']}</h2><p class='src'>{bank['description']}</p>")
        for i, q in enumerate(bank["questions"], 1):
            parts.append(f"<div class='q'><p class='src'>Q{i} &middot; {q['source']}</p>")
            parts.append(q["stem"])
            if q.get("_scheme_img"):
                name, size = q["_scheme_img"]
                parts.append(f"<p><img src='{data_uri(bank['id'], name)}' alt='{q['scheme_alt']}' "
                             f"width='{size[0] // chemdraw.SCALE}'></p>")
            parts.append("<ol class='choices'>")
            for n, choice in enumerate(q["choices"]):
                cls = " class='correct'" if n == q["correct"] else ""
                if q.get("_choice_imgs"):
                    name, alt, size = q["_choice_imgs"][n]
                    body = (f"<img src='{data_uri(bank['id'], name)}' alt='{alt}' "
                            f"width='{min(size[0] // chemdraw.SCALE, 300)}'>")
                else:
                    body = choice
                parts.append(f"<li{cls}>{body}</li>")
            parts.append("</ol>")
            if q.get("feedback"):
                parts.append(f"<div class='fb'>{q['feedback']}</div>")
            parts.append("</div>")

    return "\n".join(parts)


def build_bank(bank, out_dir, here):
    """
    One bank -> one self-contained zip.

    Canvas New Quizzes imports a single item bank per QTI package: when several
    objectbanks share a zip only the first is picked up, so each bank gets its
    own manifest and carries only the images its own questions reference.
    """
    bank_dir = os.path.join(out_dir, bank["id"])
    if os.path.isdir(bank_dir):
        shutil.rmtree(bank_dir)
    os.makedirs(bank_dir)

    img_dir = os.path.join(bank_dir, IMG_SUBDIR)
    images = generate_images(bank, img_dir)

    xml_path = os.path.join(bank_dir, f"{bank['id']}.xml")
    with open(xml_path, "w", encoding="utf-8") as fh:
        fh.write(bank_xml(bank))

    man_path = os.path.join(bank_dir, "imsmanifest.xml")
    with open(man_path, "w", encoding="utf-8") as fh:
        fh.write(manifest_xml(bank, images))

    zip_path = os.path.join(here, bank["zip_name"])
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.write(xml_path, os.path.basename(xml_path))
        zf.write(man_path, "imsmanifest.xml")
        for name, _ in images:
            zf.write(os.path.join(img_dir, name), f"{IMG_SUBDIR}/{name}")

    # The same questions and images as Torus activities; torus_push.py sends them.
    torus_path, where = toruspack.build_bank(bank, bank_dir, img_dir)
    print(f"  -> {torus_path} ({where['kind']}"
          f"{', ch. ' + str(where['chapter']) if where['chapter'] else ', ' + where['tag']})")

    return zip_path, images, img_dir


def build_all(banks, here, out_dir, review_name, preview_name, heading):
    """Render, package, and emit review + preview artifacts. Returns zip paths."""
    os.makedirs(out_dir, exist_ok=True)

    results, zips = [], []
    for bank in banks:
        zip_path, images, img_dir = build_bank(bank, out_dir, here)
        results.append((bank, img_dir))
        zips.append(zip_path)
        print(f"{bank['title']}: {len(bank['questions'])} questions, "
              f"{len(images)} images")
        print("  ->", zip_path)

    review_path = os.path.join(out_dir, review_name)
    with open(review_path, "w", encoding="utf-8") as fh:
        fh.write(review_markdown(banks))

    preview_path = os.path.join(here, preview_name)
    with open(preview_path, "w", encoding="utf-8") as fh:
        fh.write(preview_html(banks, {b["id"]: d for b, d in results}, heading))

    print("  ->", review_path)
    print("  ->", preview_path)
    return zips
