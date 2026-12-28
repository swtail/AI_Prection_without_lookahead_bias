#!/usr/bin/env python3
"""Build one JHCS article: papers/<id>/{config.json,body.md} -> output/<id>/JHCS_<issue>_<Author>.docx + .pdf

usage: build.py papers/<id> [--end-page N]
pandoc parses body.md; this script writes every Word element itself, so all papers share one format.
"""
import argparse, copy, io, json, re, subprocess, sys, tempfile, zipfile
from pathlib import Path
from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH as AL, WD_TAB_ALIGNMENT as TA, WD_LINE_SPACING as LS
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls
from docx.shared import Inches, Pt, RGBColor, Emu
from docx.text.paragraph import Paragraph
from docx.text.run import Run
from lxml import etree
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
BLUE, GOLD, GREY, LIGHT, CREAM, CODEBG = "16284A", "B08D3E", "404040", "EEF1F6", "F4F1E8", "F5F6F8"
SERIF, MONO = "Cambria", "JetBrains Mono"
TEXT_W = 6.5  # inches
MNS = "http://schemas.openxmlformats.org/officeDocument/2006/math"
rgb = RGBColor.from_string


# ---------- small XML helpers ----------
def el(tag, **attrs):
    e = OxmlElement(tag)
    for k, v in attrs.items():
        e.set(qn("w:" + k), str(v))
    return e

PPR_ORDER = "pStyle keepNext keepLines pageBreakBefore framePr widowControl numPr suppressLineNumbers pBdr shd tabs suppressAutoHyphens kinsoku wordWrap overflowPunct topLinePunct autoSpaceDE autoSpaceDN bidi adjustRightInd snapToGrid spacing ind contextualSpacing mirrorIndents suppressOverlap jc textDirection textAlignment textboxTightWrap outlineLvl divId cnfStyle rPr sectPr pPrChange".split()
def ppr_add(ppr, child):
    """Insert child into pPr at its schema position (Word is strict about order)."""
    old = ppr.find(child.tag)
    if old is not None: ppr.remove(old)
    order = {qn("w:" + n): i for i, n in enumerate(PPR_ORDER)}
    for i, c in enumerate(ppr):
        if order.get(c.tag, 99) > order[child.tag]:
            ppr.insert(i, child); return
    ppr.append(child)

def borders(ppr, **sides):  # side=(style, eighths of a pt, space, colour)
    b = el("w:pBdr")
    for s in ("top", "left", "bottom", "right"):
        if s in sides:
            v, sz, sp, c = sides[s]
            b.append(el("w:" + s, val=v, sz=sz, space=sp, color=c))
    ppr_add(ppr, b)

def shade(ppr, fill): ppr_add(ppr, el("w:shd", val="clear", color="auto", fill=fill))

def set_font(rpr_owner, name):
    rpr = rpr_owner.element.get_or_add_rPr() if hasattr(rpr_owner, "element") else rpr_owner
    f = rpr.find(qn("w:rFonts"))
    if f is None:
        f = el("w:rFonts"); rpr.insert(1 if rpr.find(qn("w:rStyle")) is not None else 0, f)
    for k in list(f.attrib): del f.attrib[k]
    for a in ("ascii", "hAnsi", "eastAsia", "cs"): f.set(qn("w:" + a), name)

def cell_fmt(cell, fill=None, margins=None, borders_=None, valign=None, width=None):
    pr = cell._tc.get_or_add_tcPr()
    if width: cell.width = Emu(int(width * 914400))
    if borders_:
        b = el("w:tcBorders")
        for s in ("top", "left", "bottom", "right"):
            if s in borders_:
                sz, c = borders_[s]; b.append(el("w:" + s, val="single" if sz else "nil", sz=sz, space=0, color=c))
        pr.append(b)
    if fill: pr.append(el("w:shd", val="clear", color="auto", fill=fill))
    if margins:
        m = el("w:tcMar")
        for s, v in zip(("top", "left", "bottom", "right"), margins): m.append(el("w:" + s, w=v, type="dxa"))
        pr.append(m)
    if valign: pr.append(el("w:vAlign", val=valign))

def new_table(container, rows, widths):
    """Fixed-layout table; widths in inches."""
    t = container.add_table(rows, len(widths)) if not hasattr(container, "is_linked_to_previous") else container.add_table(rows, len(widths), Inches(sum(widths)))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER; t.autofit = False
    pr = t._tbl.tblPr
    st = pr.find(qn("w:tblStyle"))
    if st is not None: pr.remove(st)
    w = pr.find(qn("w:tblW"))
    if w is None: w = el("w:tblW"); pr.insert(0, w)
    w.set(qn("w:type"), "dxa"); w.set(qn("w:w"), str(sum(round(x*1440) for x in widths)))
    for g, x in zip(t._tbl.tblGrid.findall(qn("w:gridCol")), widths): g.set(qn("w:w"), str(round(x*1440)))
    for r in t.rows:
        for c, x in zip(r.cells, widths): c.width = Emu(round(x*1440)*635)
    return t

def field(par, instr, shown="1", **fmt):
    for kind in ("begin", None, "separate", "txt", "end"):
        r = par.add_run(shown if kind == "txt" else "")
        for k, v in fmt.items():
            if k == "color": r.font.color.rgb = rgb(v)
            else: setattr(r.font, k, v)
        if kind in ("begin", "separate", "end"): r._r.append(el("w:fldChar", fldCharType=kind))
        elif kind is None:
            i = el("w:instrText"); i.set(qn("xml:space"), "preserve"); i.text = f" {instr} "; r._r.append(i)

def styled(par, text, **fmt):
    r = par.add_run(text)
    for k, v in fmt.items():
        if k == "color": r.font.color.rgb = rgb(v)
        elif k == "spacing": r._r.get_or_add_rPr().append(el("w:spacing", val=int(v*20)))
        elif k == "size": r.font.size = Pt(v)
        else: setattr(r.font, k, v)
    return r

def hyperlink(par, url, text, size=None):
    h = el("w:hyperlink"); h.set(qn("r:id"), par.part.relate_to(url, RT.HYPERLINK, is_external=True))
    r = par.add_run(text); r.font.color.rgb = rgb(BLUE)
    if size: r.font.size = Pt(size)
    par._p.append(h); h.append(r._r)
    return r

PLACE = re.compile(r"(\[(?:Month DD, YYYY|DOI|DOI PREFIX|YEAR|X|Y|AUTHOR[^\]]*|SCHOOL[^\]]*|EMAIL|TO CONFIRM[^\]]*)\])")
def text_run(par, text, **fmt):
    """Text, with any unresolved placeholder highlighted so it cannot be missed."""
    for i, s in enumerate(PLACE.split(text)):
        if s:
            r = styled(par, s, **fmt)
            if i % 2: r._r.get_or_add_rPr().append(el("w:highlight", val="yellow"))


# ---------- styles ----------
def make_styles(doc):
    st = doc.styles
    n = st["Normal"]; set_font(n, SERIF); n.font.size = Pt(10.5)
    n.paragraph_format.line_spacing = 1.18; n.paragraph_format.space_after = Pt(0); n.paragraph_format.widow_control = True

    def mk(name, size=None, bold=None, italic=None, color=None, align=None, before=0, after=0, line=None,
           first=None, left=None, right=None, keep=False, together=False, font=None, base="Normal", outline=None):
        s = st[name] if name in [x.name for x in st] else st.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
        if name != "Normal": s.base_style = st[base]
        s.hidden = False; s.quick_style = True
        set_font(s, font or SERIF)
        f, p = s.font, s.paragraph_format
        if size: f.size = Pt(size)
        f.bold, f.italic = bold, italic
        if color: f.color.rgb = rgb(color)
        if align is not None: p.alignment = align
        p.space_before, p.space_after = Pt(before), Pt(after)
        if line: p.line_spacing = line
        if first is not None: p.first_line_indent = Inches(first)
        if left is not None: p.left_indent = Inches(left)
        if right is not None: p.right_indent = Inches(right)
        p.keep_with_next, p.keep_together = keep, together
        return s
    J, L, C = AL.JUSTIFY, AL.LEFT, AL.CENTER
    mk("Body First", align=J, after=4)
    mk("Body Indent", align=J, first=.25, after=4)
    mk("Kicker", 8.5, True, color=GOLD, align=L, before=8, after=5)
    mk("Article Title", 19, True, color=BLUE, align=L, after=7, line=1.05, together=True)
    mk("Authors", 11.5, align=L, after=3)
    mk("Affiliation", 9, italic=True, color=GREY, align=L, line=1.08)
    mk("Correspondence", 9, color=GREY, align=L, before=3, after=8, line=1.08)
    mk("Info Head", 9, True, color=BLUE, align=L, before=6, after=1.5, line=1.05, keep=True)
    mk("Info Text", 8.3, align=L, after=1, line=1.08)
    mk("Abstract Head", 11, True, color=BLUE, align=L, after=3)
    mk("Abstract Text", 9.5, align=J, after=3, line=1.12)
    mk("Cite", 8.8, align=L, before=8, after=6, line=1.1, together=True)
    h1 = mk("Heading 1", 12.5, True, color=BLUE, align=L, before=13, after=5, line=1.05, keep=True, together=True)
    borders(h1.element.get_or_add_pPr(), bottom=("single", 6, 2, GOLD))
    mk("Heading 2", 11, True, True, BLUE, L, 9, 3, 1.08, keep=True, together=True)
    mk("Heading 3", 10.5, False, True, BLUE, L, 7, 2, 1.08, keep=True, together=True)
    mk("Table Caption", 9.5, True, True, BLUE, L, 10, 4, 1.08, keep=True, together=True)
    mk("Table Text", 8.5, line=1.05, before=1.5, after=1.5)
    mk("Table Note", 8, color=GREY, align=L, before=3, after=10, line=1.08, together=True)
    mk("Figure", align=C, before=8, after=3, line=1.0, keep=True)
    mk("Figure Caption", 8.8, color=GREY, align=C, after=10, line=1.1, together=True)
    mk("Listing Caption", 8.8, color=GREY, align=L, before=2, after=10, line=1.1, together=True)
    mk("Equation", align=L, before=6, after=6, line=1.0, together=True)
    q = mk("Quote Block", 10, italic=True, align=J, before=2, after=5, left=.4, right=.3)
    borders(q.element.get_or_add_pPr(), left=("single", 8, 9, GOLD))
    c = mk("Code Block", 8.5, align=L, left=.14, right=.06, line=1.0, font=MONO)
    borders(c.element.get_or_add_pPr(), left=("single", 12, 6, GOLD)); shade(c.element.get_or_add_pPr(), CODEBG)
    mk("List Item", align=J, after=2.5)
    mk("Survey Item", 10, align=L, after=3, left=.35, first=-.35)
    mk("Transcript", 9.5, align=J, after=3, line=1.08, left=.25, first=-.25)
    mk("Reference", 8.8, align=L, after=3, line=1.1, left=.3, first=-.3, together=True)
    mk("Running", 8, color=GREY, align=L, line=1.0)


def schema_order(om):
    """pandoc writes some equation properties out of schema order; Word is strict about it."""
    for tag, order in (("dPr", "begChr sepChr endChr grow shp ctrlPr"), ("mcPr", "count mcJc"), ("rPr", "lit nor scr sty brk aln")):
        o = {f"{{{MNS}}}{n}": i for i, n in enumerate(order.split())}
        for e in om.iter(f"{{{MNS}}}{tag}"): e[:] = sorted(e, key=lambda c: o.get(c.tag, 99))
    for e in om.iter(f"{{{MNS}}}rPr"):      # plain text (\\text{}) may not also carry a maths style
        if e.find(f"{{{MNS}}}nor") is not None:
            for n in ("sty", "scr"):
                for x in e.findall(f"{{{MNS}}}{n}"): e.remove(x)
    return om

# ---------- PDF-only copy ----------
def pdf_variant(src, dst, placed, warn):
    """Copy of the .docx used only for PDF conversion. The Word file keeps native, editable equations;
    LibreOffice misreads many of them (wrong brackets, lost bars), so here each one is swapped for the same
    LaTeX typeset by MathJax as vector art. Also switches off code ligatures, which would redraw == and <-."""
    svgs, drops = [], {}
    if placed:
        req = [dict(tex=re.sub(r"\\tag\{[^}]*\}", "", m["tex"]), display=m["display"]) for m in placed]
        r = subprocess.run(["node", str(ROOT / "tools/tex2svg.js")], input=json.dumps(req), text=True, capture_output=True)
        if r.returncode: sys.exit("ERROR: MathJax failed (run 'npm install' in the toolkit folder): " + r.stderr[-400:])
        svgs = json.loads(r.stdout)
    W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
    with zipfile.ZipFile(src) as zi, zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as zo:
        for i in zi.infolist():
            d = zi.read(i)
            if i.filename == "word/document.xml":
                root = etree.fromstring(d); oms = list(root.iter(f"{{{MNS}}}oMath"))
                if len(oms) != len(placed): sys.exit("ERROR: formula count mismatch between Word file and PDF")
                for k, (om, m, g) in enumerate(zip(oms, placed, svgs)):
                    if g["err"]: warn(f"LaTeX error in formula {m['tex'][:50]!r}: {g['err']}")
                    sc = m["size"]*1.03; w, h, dep = g["w"]*sc, g["h"]*sc, g["d"]*sc
                    if w > m.get("max", TEXT_W)*72:
                        warn(f"equation too wide, shrunk to fit: {m['tex'][:50]!r}"); q = m["max"]*72/w; w, h, dep = w*q, h*q, dep*q
                    svg = re.sub(r'(<svg [^>]*?)width="[^"]*" height="[^"]*"', rf'\1width="{w:.3f}pt" height="{h:.3f}pt"', g["svg"], count=1).replace("currentColor", "#" + m["color"])
                    svg = re.sub(r' style="[^"]*"', "", svg, count=1)
                    zo.writestr(f"word/media/eq{k}.svg", svg)
                    cx, cy = round(w*12700), round(h*12700)
                    if not m["display"]: drops[f"eq{k}"] = (h, dep)
                    run = etree.fromstring(f'''<w:r xmlns:w="{W}" xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><w:drawing><wp:inline distT="0" distB="0" distL="0" distR="0"><wp:extent cx="{cx}" cy="{cy}"/><wp:docPr id="{9000+k}" name="eq{k}"/><a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture"><pic:pic><pic:nvPicPr><pic:cNvPr id="{9000+k}" name="eq{k}"/><pic:cNvPicPr/></pic:nvPicPr><pic:blipFill><a:blip r:embed="rIdEq{k}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill><pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing></w:r>''')
                    run.find(".//{*}docPr").set("descr", m["tex"])
                    old = om.getparent() if om.getparent().tag == f"{{{MNS}}}oMathPara" else om
                    old.getparent().replace(old, run)
                d = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)
            if i.filename == "word/_rels/document.xml.rels":
                d = d.replace(b"</Relationships>", "".join(f'<Relationship Id="rIdEq{k}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/eq{k}.svg"/>' for k in range(len(placed))).encode() + b"</Relationships>")
            if i.filename == "[Content_Types].xml":
                d = d.replace(b"<Default ", b'<Default Extension="svg" ContentType="image/svg+xml"/><Default ', 1)
            if i.filename in ("word/document.xml", "word/styles.xml"):
                d = d.replace(f'"{MONO}"'.encode(), f'"{MONO}:-calt&amp;-liga"'.encode())
            zo.writestr(i, d)
    return drops


def lower_inline_math(odt, drops):
    """Set each inline formula on the text baseline: LibreOffice ignores that offset in .docx but honours it in .odt."""
    S, D, V = ("urn:oasis:names:tc:opendocument:xmlns:" + x for x in ("style:1.0", "drawing:1.0", "svg-compatible:1.0"))
    with zipfile.ZipFile(odt) as z: files = [(i, z.read(i)) for i in z.infolist()]
    done = set()
    with zipfile.ZipFile(odt, "w", zipfile.ZIP_DEFLATED) as z:
        for i, d in files:
            if i.filename == "content.xml":
                root = etree.fromstring(d); auto = root.find("{*}automatic-styles")
                styles = {e.get(f"{{{S}}}name"): e for e in auto}
                for f in root.iter(f"{{{D}}}frame"):
                    n = f.get(f"{{{D}}}name")
                    if n not in drops: continue
                    h, dep = drops[n]; st = copy.deepcopy(styles[f.get(f"{{{D}}}style-name")]); st.set(f"{{{S}}}name", "M" + n); auto.append(st)
                    g = st.find(f"{{{S}}}graphic-properties"); g.set(f"{{{S}}}vertical-pos", "from-top"); g.set(f"{{{S}}}vertical-rel", "baseline")
                    f.set(f"{{{D}}}style-name", "M" + n); f.set(f"{{{V}}}y", f"{-(h-dep):.3f}pt"); done.add(n)
                d = etree.tostring(root, xml_declaration=True, encoding="UTF-8")
            z.writestr(i, d)
    if done != set(drops): sys.exit(f"ERROR: inline formulas lost on the way to PDF: {set(drops) - done}")


# ---------- body: pandoc AST -> Word ----------
class Body:
    def __init__(self, doc, folder, cfg, warn):
        self.doc, self.folder, self.warn = doc, folder, warn
        md = (folder / "body.md").read_text(encoding="utf-8")
        fmt = "markdown-auto_identifiers-implicit_figures-smart+pipe_tables+tex_math_dollars+fenced_divs+bracketed_spans-citations-example_lists"
        self.ast = json.loads(subprocess.run(["pandoc", "-f", fmt, "-t", "json"], input=md, text=True, capture_output=True, check=True).stdout)
        ab = cfg["abstract"]; ab = [{"label": None, "text": ab}] if isinstance(ab, str) else ab
        self.abstract = [(x["label"], json.loads(subprocess.run(["pandoc", "-f", fmt, "-t", "json"], input=x["text"], text=True, capture_output=True, check=True).stdout)["blocks"][0]["c"]) for x in ab]
        self.math = self._math(); self.placed = []   # placed: every formula in document order, for the PDF
        self.after_heading, self.refs, self.appendix, self.nums = True, False, 0, {}
        self.nmath = 0
        self.counts = dict(Table=0, Figure=0, Listing=0, Equation=0)

    def _math(self):
        """Every formula is converted LaTeX -> native Word OMML in a single pandoc call."""
        found = []
        def walk(x):
            if isinstance(x, dict):
                if x.get("t") == "Math": found.append(x)
                else:
                    for v in x.values(): walk(v)
            elif isinstance(x, list):
                for v in x: walk(v)
        walk([x for _, x in self.abstract]); walk(self.ast["blocks"])
        if not found: return {}
        src, keys = {**self.ast, "meta": {}, "blocks": []}, []
        for m in found:
            tex = re.sub(r"\\tag\{[^}]*\}", "", m["c"][1])
            key = (m["c"][0]["t"], m["c"][1])
            if key in keys: continue
            keys.append(key)
            src["blocks"].append({"t": "Para", "c": [{"t": "Math", "c": [m["c"][0], tex]}]})
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "m.docx"
            r = subprocess.run(["pandoc", "-f", "json", "-o", str(p)], input=json.dumps(src), text=True, capture_output=True, check=True)
            if r.stderr.strip(): self.warn("equation not converted: " + r.stderr.strip())
            root = etree.fromstring(zipfile.ZipFile(p).read("word/document.xml"))
        out = {}
        for key, par in zip(keys, root.iter(qn("w:p"))):
            om = par.find(f".//{{{MNS}}}oMath")
            if om is None: self.warn("equation not converted: " + key[1]); continue
            out[key] = schema_order(om)
        return out

    # inline content
    def inl(self, par, items, **f):
        for x in items:
            t, c = x["t"], x.get("c")
            if t == "Str": text_run(par, c, **f)
            elif t in ("Space", "SoftBreak"): styled(par, " ", **f)
            elif t == "LineBreak": par.add_run().add_break()
            elif t == "Strong": self.inl(par, c, **{**f, "bold": True})
            elif t == "Emph": self.inl(par, c, **{**f, "italic": not f.get("italic", False)})
            elif t == "Superscript": self.inl(par, c, **{**f, "superscript": True})
            elif t == "Subscript": self.inl(par, c, **{**f, "subscript": True})
            elif t == "Strikeout": self.inl(par, c, **{**f, "strike": True})
            elif t == "Underline": self.inl(par, c, **{**f, "underline": True})
            elif t == "SmallCaps": self.inl(par, c, **{**f, "small_caps": True})
            elif t == "Quoted":
                a, b = ("“", "”") if c[0]["t"] == "DoubleQuote" else ("‘", "’")
                styled(par, a, **f); self.inl(par, c[1], **f); styled(par, b, **f)
            elif t == "Code":
                base = f.get("size") or par.style.font.size and par.style.font.size.pt or 10.5
                r = styled(par, c[1], **{**f, "size": round(base*.88*2)/2}); set_font(r._r.get_or_add_rPr(), MONO)
            elif t == "Link": hyperlink(par, c[2][0], plain(c[1]), f.get("size"))
            elif t == "Span": self.inl(par, c[1], **f)
            elif t == "Math":
                om = self.math.get((c[0]["t"], c[1]))
                if om is not None:
                    par._p.append(copy.deepcopy(om)); self.nmath += 1
                    size = f.get("size") or (par.style.font.size.pt if par.style.font.size else 10.5)
                    self.placed.append(dict(tex=c[1], display=False, size=size, color=f.get("color", "000000")))
            elif t == "Note": self.warn("footnote found: move it into the text or a Notes section"); [self.inl(par, b["c"], **f) for b in c]
            elif t == "RawInline": self.warn(f"raw markup ignored: {c}")
            else: self.warn(f"inline type not handled: {t}")

    def p(self, style): return self.doc.add_paragraph(style=style)

    def blocks(self, bl):
        i = 0
        while i < len(bl):
            i += self.block(bl[i], bl[i+1:]) or 1

    def block(self, b, rest):
        t, c = b["t"], b.get("c")
        self.after_eq, self.was_eq = getattr(self, "was_eq", False), t == "Para" and len(c) == 1 and c[0]["t"] == "Math"
        if t == "Header":
            lvl, txt = c[0], plain(c[2])
            p = self.p(f"Heading {min(lvl, 3)}"); self.inl(p, c[2])
            if lvl == 1:
                self.refs = bool(re.match(r"(\d+\.?\s*)?(references|bibliography|works cited)\b", txt, re.I))
                if re.match(r"appendi(x|ces)\b", txt, re.I):
                    self.appendix += 1
                    if self.appendix == 1: p.paragraph_format.page_break_before = True
            self.after_heading = True; return
        if t in ("Para", "Plain"):
            if len(c) == 1 and c[0]["t"] == "Math" and c[0]["c"][0]["t"] == "DisplayMath": self.equation(c[0])
            elif len(c) == 1 and c[0]["t"] == "Image": self.figure(c[0])
            elif self.refs: self.inl(self.p("Reference"), c)
            else:
                if self.after_eq and c[0]["t"] in ("Str", "Emph") and plain(c[:1])[:1].islower(): self.after_heading = True   # "where x is ..." continues the sentence
                # display math inside a paragraph gets its own line
                part = []
                for x in c + [None]:
                    if x is None or (x["t"] == "Math" and x["c"][0]["t"] == "DisplayMath"):
                        while part and part[0]["t"] in ("Space", "SoftBreak"): part.pop(0)
                        if part:
                            self.inl(self.p("Body First" if self.after_heading else "Body Indent"), part)
                        part = []
                        if x: self.equation(x)
                    else: part.append(x)
            self.after_heading = False; return
        self_after, self.after_heading = self.after_heading, False
        if t == "Table": self.table(c)
        elif t == "CodeBlock": self.code(c)
        elif t == "BlockQuote":
            for q in c: self.inl(self.p("Quote Block"), q["c"])
        elif t in ("BulletList", "OrderedList"): self.list_(b)
        elif t == "Div":
            cls = c[0][1]
            style = {"survey": "Survey Item", "transcript": "Transcript", "quote": "Quote Block", "references": "Reference"}.get(cls[0] if cls else "")
            if "note" in cls: self.inl(self.p("Table Note"), c[1][0]["c"])
            elif "table" in cls: self.table_div(c)
            elif "pagebreak" in cls: self.doc.add_page_break()
            elif style:
                for q in c[1]:
                    if q["t"] in ("Para", "Plain"): self.inl(self.p(style), q["c"])
                    elif q["t"] == "OrderedList":
                        for k, it in enumerate(q["c"][1]):
                            p = self.p(style); styled(p, f"{q['c'][0][0]+k}.\t"); self.inl(p, it[0]["c"])
                            p.paragraph_format.tab_stops.add_tab_stop(p.style.paragraph_format.left_indent)
                    else: self.block(q, [])
            else: self.after_heading = self_after; self.blocks(c[1])
        elif t == "HorizontalRule": pass
        elif t == "RawBlock":
            if not c[1].startswith("<!--"): self.warn(f"raw block ignored: {c[1][:60]}")
        else: self.warn(f"block type not handled: {t}")

    def equation(self, m):
        tex = m["c"][1]; om = self.math.get(("DisplayMath", tex))
        if om is None: return
        tag = re.search(r"\\tag\{([^}]*)\}", tex)
        if tag:   # borderless row: centred display equation, number flush right
            t = new_table(self.doc, 1, [.5, 5.5, .5]); L, mid, R = t.rows[0].cells
            for c in (L, mid, R): cell_fmt(c, margins=(0, 0, 0, 0), valign="center"); c.paragraphs[0].style = "Equation"
            t.rows[0]._tr.get_or_add_trPr().append(el("w:cantSplit"))
            p = mid.paragraphs[0]; R.paragraphs[0].alignment = AL.RIGHT; R.paragraphs[0].add_run(f"({tag.group(1)})")
            # Word needs a paragraph between two tables; keep it invisible
            g = self.doc.add_paragraph(style="Equation"); g.paragraph_format.space_before = g.paragraph_format.space_after = Pt(0)
            g.paragraph_format.line_spacing = Pt(1); g.paragraph_format.line_spacing_rule = LS.EXACTLY
        else: p = self.p("Equation")
        p.alignment = AL.CENTER
        para = etree.SubElement(p._p, f"{{{MNS}}}oMathPara"); para.append(copy.deepcopy(om))
        self.nmath += 1; self.counts["Equation"] += 1
        self.placed.append(dict(tex=tex, display=True, size=10.5, color="000000", max=5.5 if tag else TEXT_W))

    def figure(self, im):
        attr, cap, (src, _) = im["c"]
        path = self.folder / src
        if not path.exists(): sys.exit(f"ERROR: figure not found: {path}")
        w, h = Image.open(path).size; kv = dict(attr[2])
        width = min(float(kv.get("width", "6.3").rstrip("in")), 6.3); width = min(width, 7.6*w/h)
        if w/width < 150: self.warn(f"{src}: only {w/width:.0f} dpi at {width:.1f} in wide")
        p = self.p("Figure"); p.add_run().add_picture(str(path), width=Inches(width))
        dp = p._p.find(".//" + qn("wp:docPr")); dp.set("descr", kv.get("alt", plain(cap)))
        self.counts["Figure"] += 1
        self.caption("Figure", cap, "Figure Caption")

    def caption(self, kind, cap, style):
        p = self.p(style); txt = plain(cap)
        m = re.match(rf"({kind}\s+[A-Z]?\.?\d+[a-z]?)\.?\s*", txt)
        if not m: self.warn(f"{kind} caption has no '{kind} N.' label: {txt[:50]}")
        else:
            styled(p, m.group(1) + ". ", bold=True, color=BLUE)
            cap = strip_prefix(cap, len(m.group(0)))
        self.inl(p, cap); return p

    def code(self, c):
        (_, cls, kv), src = c; kv = dict(kv)
        lines = src.split("\n"); long = max(map(len, lines))
        # 8.5 pt JetBrains Mono = 5.1 pt/char. Shrink long lines rather than letting Word reflow the author's code.
        size = min(8.5, (TEXT_W - .22)*72/(long*.6)); size = int(size*4)/4
        if size < 6: self.warn(f"code line of {long} characters will wrap even at 6 pt"); size = 6
        for i, ln in enumerate(lines):
            p = self.p("Code Block"); r = p.add_run()
            for k, part in enumerate(ln.split("\t")):
                if k: r.add_text("    ")   # tabs shown at 4 columns
                r.add_text(part)
            if size < 8.5: r.font.size = Pt(size)
            if i == 0: p.paragraph_format.space_before = Pt(7)
            if len(lines) <= 40 or i >= len(lines)-2 or i < 2:
                p.paragraph_format.keep_with_next = i < len(lines)-1 or "caption" in kv
        if "caption" in kv:
            self.counts["Listing"] += 1
            cap = json.loads(subprocess.run(["pandoc", "-f", "markdown-smart", "-t", "json"], input=kv["caption"], text=True, capture_output=True).stdout)["blocks"][0]["c"]
            self.caption("Listing", cap, "Listing Caption").paragraph_format.space_before = Pt(5)
        else: p.paragraph_format.space_after = Pt(7)

    def list_(self, b, depth=0):
        ordered = b["t"] == "OrderedList"; items = b["c"][1] if ordered else b["c"]
        start = b["c"][0][0] if ordered else 1
        fmt = b["c"][0][1]["t"] if ordered else ""; delim = b["c"][0][2]["t"] if ordered else ""
        nid = self.num(ordered, start, fmt, delim)
        for it in items:
            first = True
            for q in it:
                if q["t"] in ("Para", "Plain"):
                    p = self.p("List Item"); ppr = p._p.get_or_add_pPr()
                    if first:
                        n = el("w:numPr"); n.append(el("w:ilvl", val=depth)); n.append(el("w:numId", val=nid)); ppr_add(ppr, n)
                    else: p.paragraph_format.left_indent = Inches(.3*(depth+1))
                    self.inl(p, q["c"]); first = False
                elif q["t"] in ("BulletList", "OrderedList"): self.list_(q, depth+1)
                else: self.block(q, [])

    def num(self, ordered, start, fmt, delim):
        root = self.doc.part.numbering_part.element
        aid = 100 + len(self.nums); self.nums[aid] = 1
        nf = {"LowerAlpha": "lowerLetter", "UpperAlpha": "upperLetter", "LowerRoman": "lowerRoman", "UpperRoman": "upperRoman"}.get(fmt, "decimal")
        lv = ""
        for d in range(4):
            txt = {"TwoParens": f"(%{d+1})", "OneParen": f"%{d+1})"}.get(delim, f"%{d+1}.") if ordered else "•–•–"[d]
            lv += f'<w:lvl w:ilvl="{d}"><w:start w:val="{start}"/><w:numFmt w:val="{nf if ordered else "bullet"}"/><w:lvlText w:val="{txt}"/><w:lvlJc w:val="left"/><w:pPr><w:ind w:left="{432*(d+1)}" w:hanging="{360 if ordered else 230}"/></w:pPr><w:rPr><w:rFonts w:ascii="{SERIF}" w:hAnsi="{SERIF}" w:cs="{SERIF}"/></w:rPr></w:lvl>'
        a = parse_xml(f'<w:abstractNum {nsdecls("w")} w:abstractNumId="{aid}"><w:multiLevelType w:val="hybridMultilevel"/>{lv}</w:abstractNum>')
        fn = root.find(qn("w:num"))
        fn.addprevious(a) if fn is not None else root.append(a)
        root.append(parse_xml(f'<w:num {nsdecls("w")} w:numId="{aid}"><w:abstractNumId w:val="{aid}"/></w:num>'))
        return aid

    # tables
    def table_div(self, c):
        kv = dict(c[0][2]); inner = c[1]
        tb = next(b for b in inner if b["t"] == "Table")["c"]
        note = [b["c"] for b in inner if b["t"] == "Para"]
        self.table(tb, kv, note)

    def table(self, c, kv={}, note=None):
        _, (_, cap), specs, (_, head), bodies, (_, foot) = c
        rows = [r for r in head] + [r for bd in bodies for r in bd[2] + bd[3]] + foot
        nh = len(head); nc = len(specs)
        if any(len(r[1]) != nc or any(x[2] != 1 or x[3] != 1 for x in r[1]) for r in rows):
            sys.exit("ERROR: merged cells: rebuild this table as plain pipe-table rows")
        cells = [[x[4] for x in r[1]] for r in rows]
        txt = [[" ".join(plain(b.get("c", [])) if b["t"] in ("Para", "Plain") else "\0" for b in cell) for cell in r] for r in cells]
        for r in txt:
            for s in r:
                if "\0" in s: self.warn("a table cell was parsed as a list or block: escape it, e.g. '1\\. Awareness'")
        if cap: self.caption("Table", cap[0]["c"], "Table Caption"); self.counts["Table"] += 1
        else: self.warn("table without a caption: " + " | ".join(txt[0])[:60])
        # column widths from content: longest word sets the floor, total text the share
        import math
        floor, want, isnum = [], [], []
        for j in range(nc):
            col = [r[j] for r in txt]; bodyc = [s for s in col[nh:] if s.strip()]
            word = max((len(w) for s in col for w in re.split(r'[ \n]+', s)), default=1)
            isnum.append(bool(bodyc) and sum(bool(re.match(r"^[\s(<>=≤≥±~$–—−+-]*[\d.]", s) and not re.search(r"[A-Za-z]{3}", s)) or s.strip() in "—–-✓✗" for s in bodyc)/len(bodyc) > .6 and max(map(len, bodyc)) < 24)
            floor.append(min(word*.074 + .17, 2.2)); longest = max(map(len, col))
            want.append(max(floor[-1], min(longest, 26)*.066+.16 + math.sqrt(max(0, longest-26))*.22))
        if "widths" in kv: w = [float(x) for x in kv["widths"].split(",")]; W = [x*TEXT_W/sum(w) for x in w]
        else:
            if sum(floor) > TEXT_W: self.warn(f"{plain(cap[0]['c'])[:12] if cap else 'table'}: {nc} columns are tight, check for broken words")
            slack = TEXT_W - sum(floor); extra = [a-b for a, b in zip(want, floor)]
            W = [b + slack*(e/sum(extra) if sum(extra) > .05 and slack > 0 else 1/nc) for b, e in zip(floor, extra)]
            W = [x*TEXT_W/sum(W) for x in W]
        size = float(kv.get("size", 8.5))
        t = new_table(self.doc, len(rows), W)
        long = len(rows) - nh >= 20
        for i, r in enumerate(cells):
            tr = t.rows[i]._tr.get_or_add_trPr(); tr.append(el("w:cantSplit"))
            if i < nh: tr.append(el("w:tblHeader"))
            section = i >= nh and nc > 1 and txt[i][0].strip() and not any(s.strip() for s in txt[i][1:])
            for j, cell in enumerate(r):
                tc = t.cell(i, j); bd = {}
                if i == 0: bd["top"] = (14, BLUE)
                if i == nh-1: bd["bottom"] = (6, BLUE)
                if str(i-nh+1) in kv.get("rules", "").split(","): bd["bottom"] = (4, "9AA5B8")   # thin rule after body row N
                if i == len(rows)-1: bd["bottom"] = (14, BLUE)
                cell_fmt(tc, LIGHT if i < nh else None, (25, 70, 25, 70), bd, "center" if i < nh or isnum[j] else "top")
                p = tc.paragraphs[0]; first = True
                al = specs[j][0]["t"]
                centre = al == "AlignCenter" or (al == "AlignDefault" and (isnum[j] or False))
                for q in cell:
                    if not first: p = tc.add_paragraph()
                    first = False; p.style = "Table Text"
                    p.alignment = AL.CENTER if centre and not section else AL.LEFT
                    f = {} if size == 8.5 else {"size": size}
                    if i < nh: f.update(bold=True, color=BLUE)
                    if section: f.update(italic=True, bold=True)
                    if q["t"] in ("Para", "Plain"): self.inl(p, q["c"], **f)
                if first: p.style = "Table Text"
                last = i == len(rows)-1
                # short tables stay whole; long ones keep the header with 2 rows and the last 2 rows with the note
                keep = (not last or note) and (not long or i < nh+2 or i >= len(rows)-3)
                for q in tc.paragraphs: q.paragraph_format.keep_with_next = bool(keep)
            if section:
                a = t.cell(i, 0).merge(t.cell(i, nc-1))
                for q in a.paragraphs[1:]:
                    if not q.text: q._p.getparent().remove(q._p)
        if note:
            for k, n in enumerate(note):
                p = self.p("Table Note"); s = plain(n)
                if k == 0 and not re.match(r"Notes?\b", s): styled(p, "Note. ", italic=True)
                self.inl(p, n)
                if k < len(note)-1: p.paragraph_format.keep_with_next = True; p.paragraph_format.space_after = Pt(0)
        else:
            sp = self.p("Table Note"); sp.paragraph_format.space_after = Pt(2)

def plain(items):
    out = []
    for x in items or []:
        t, c = x["t"], x.get("c")
        if t in ("Str",): out.append(c)
        elif t in ("Space", "SoftBreak", "LineBreak"): out.append(" ")
        elif t in ("Code", "Math"): out.append(c[1])
        elif t in ("Link", "Span", "Image", "Quoted"): out.append(plain(c[1]))
        elif isinstance(c, list): out.append(plain(c))
    return "".join(out)

def strip_prefix(items, n):
    """Drop the first n plain-text characters from an inline list."""
    out = copy.deepcopy(items)
    while n > 0 and out:
        x = out[0]
        if x["t"] == "Str":
            if len(x["c"]) <= n: n -= len(x["c"]); out.pop(0)
            else: x["c"] = x["c"][n:]; n = 0
        elif x["t"] in ("Space", "SoftBreak"): n -= 1; out.pop(0)
        elif x["t"] in ("Strong", "Emph"):
            k = len(plain(x["c"]))
            if k <= n: n -= k; out.pop(0)
            else: x["c"] = strip_prefix(x["c"], n); n = 0
        else: break
    return out


# ---------- page furniture and front matter ----------
def header_footer(doc, iss, cfg, volline, warn):
    s = doc.sections[0]; s.different_first_page_header_footer = True
    s.page_width, s.page_height = Inches(8.5), Inches(11)
    s.left_margin = s.right_margin = s.top_margin = Inches(1); s.bottom_margin = Inches(.9)
    s.header_distance, s.footer_distance = Inches(.5), Inches(.45)
    pg = s._sectPr.find(qn("w:pgNumType"))
    if pg is None:
        pg = el("w:pgNumType")
        cols = s._sectPr.find(qn("w:cols")); cols.addprevious(pg) if cols is not None else s._sectPr.append(pg)
    pg.set(qn("w:start"), str(cfg["start_page"]))

    # masthead (page 1)
    h = s.first_page_header; h.is_linked_to_previous = False
    t = new_table(h, 1, [.98, 5.52]); a, b = t.rows[0].cells
    for c in (a, b): cell_fmt(c, margins=(0, 0, 40, 0), valign="center")
    p = a.paragraphs[0]; p.style = "Running"
    if iss.get("logo_approved"): p.add_run().add_picture(str(ROOT / iss["logo"]), width=Inches(.8)); p._p.find(".//" + qn("wp:docPr")).set("descr", f"{iss['abbreviation']} seal")
    else:
        warn("logo not approved yet: masthead shows a [LOGO] placeholder (set logo_approved in issue.json)")
        p.paragraph_format.line_spacing = Pt(58); p.paragraph_format.line_spacing_rule = LS.EXACTLY; styled(p, "[LOGO]", bold=True, color=GOLD, size=11)
    p = b.paragraphs[0]; p.style = "Running"
    styled(p, iss["journal"], size=17, bold=True, color=BLUE, small_caps=True)
    if iss.get("tagline"): p = b.add_paragraph(style="Running"); p.paragraph_format.space_before = Pt(2); styled(p, iss["tagline"], size=9, italic=True, color=GREY)
    p = b.add_paragraph(style="Running"); p.paragraph_format.space_before = Pt(3)
    line = volline + "".join(f"  ·  {x}" for x in (f"ISSN {iss['issn']}" if iss.get("issn") else None, iss.get("website")) if x)
    text_run(p, line, size=9, bold=True, color=GOLD)
    first = h.paragraphs[0]
    if first._p.getnext() is not None: h._element.remove(first._p); h._element.append(first._p)
    first.style = "Running"; first.paragraph_format.line_spacing = Pt(5); first.paragraph_format.line_spacing_rule = LS.EXACTLY
    borders(first._p.get_or_add_pPr(), top=("double", 6, 1, BLUE))

    # running header (pages 2+)
    p = s.header.paragraphs[0]; s.header.is_linked_to_previous = False; p.style = "Running"
    p.paragraph_format.tab_stops.add_tab_stop(Inches(TEXT_W), TA.RIGHT)
    left = f"{iss['journal'].upper()} · {volline}"
    text_run(p, left, size=7.2, color=BLUE); styled(p, "\t"); text_run(p, cfg["short_title"], size=7.8, italic=True, color=GREY)
    if len(left)*.0585 + len(cfg["short_title"])*.052 > TEXT_W: warn("running title may be too long for one header line")
    borders(p._p.get_or_add_pPr(), bottom=("single", 4, 3, GOLD))

    for f in (s.footer, s.first_page_footer):
        f.is_linked_to_previous = False; p = f.paragraphs[0]; p.style = "Running"
        p.paragraph_format.tab_stops.add_tab_stop(Inches(TEXT_W), TA.RIGHT)
        text_run(p, f"© {iss['year']} The Author(s). Published by the {iss['journal']}.", size=7.8, color=GREY)
        styled(p, "\t"); field(p, "PAGE", str(cfg["start_page"]), size=Pt(9), bold=True, color=BLUE)

def make_doi(iss, cfg, folder, warn):
    """prefix/jhcs.<year>.<issue code>.<paper order>. The prefix must be the one issued to the journal: never invent it.
    No page numbers in the DOI, because pages can move and a DOI must not."""
    zen = iss.get("doi_source") == "zenodo"
    if cfg.get("doi"):
        d = cfg["doi"].strip().removeprefix("https://doi.org/")
        if zen and not re.fullmatch(r"10\.5281/zenodo\.\d+", d): sys.exit(f"ERROR: not a Zenodo DOI (10.5281/zenodo.<number>): {d}")
        for c in folder.parent.glob("*/config.json"):
            if c.parent != folder and d in (json.loads(c.read_text()).get("doi") or "").split("doi.org/"): sys.exit(f"ERROR: {d} is also used by {c.parent.name}")
        return d
    if zen: warn("no DOI yet: reserve one in the paper's Zenodo draft and put it in config.json"); return "[DOI]"
    m = re.search(r"_(\d+)_", folder.name); n = cfg.get("order") or (int(m[1]) if m else None)
    if not n: sys.exit("ERROR: no paper order for the DOI: name the folder <issue>_<NN>_<Surname> or set 'order'")
    code = iss.get("issue_code") or f"{iss['volume']}.{iss['number']}"
    pre = iss.get("doi_prefix")
    if pre and not re.fullmatch(r"10\.\d{4,9}", pre): sys.exit(f"ERROR: not a DOI prefix: {pre}")
    if not pre: warn("no doi_prefix in issue.json: the DOI is incomplete and must not be published")
    return f"{pre or '[DOI PREFIX]'}/{iss['abbreviation'].lower()}.{iss['year']}.{code}.{n:02d}"

def file_stem(iss, cfg):
    """JHCS_2-1_JaneDoe, or JHCS_SpecialEdition2026_JaneDoe; two authors are both named, three or more become EtAl."""
    w = lambda t: re.sub(r"[^\w-]", "", str(t))
    names = [w(a["name"]) for a in cfg["authors"]]
    who = "-".join(names) if len(names) < 3 else names[0] + "-EtAl"
    if iss.get("special_edition"): issue = w(iss["special_edition"]) + str(iss["year"])
    else: issue = "-".join(w(x) for x in (iss.get("volume"), iss.get("number")) if x) or str(iss["year"])
    return f"{iss['abbreviation']}_{issue}_{who}"


def zenodo_sheet(iss, cfg, pages, body, path):
    """The details to paste into Zenodo's upload form."""
    ab = "\n\n".join((f"{l.rstrip('.:')}. " if l else "") + plain(t) for l, t in body.abstract)
    au = "\n".join(f"  {a['name']} | " + "; ".join(cfg["affiliations"][i-1] for i in a["affiliations"]) for a in cfg["authors"])
    path.write_text(f"""ZENODO UPLOAD DETAILS: {path.parent.name}
Reserve the DOI in the draft first. Upload the final PDF and publish only when nothing is left in [brackets].

DOI: {cfg['doi']}
Resource type: Publication / Journal article
Title: {cfg['title']}
Publication date: {iss['publication_date']}
Creators (name | affiliation):
{au}
Description:
{ab}

Licence: [TO CONFIRM with the authors, e.g. CC BY 4.0]
Keywords: {', '.join(cfg['keywords'])}
Publisher: {iss['journal']}
Journal title: {iss['journal']}
Volume: {iss.get('volume') or '(leave empty)'}
Issue: {iss.get('special_edition') or iss['number']}
Pages: {pages}
""", encoding="utf-8")

def front(doc, body, iss, cfg, pages, warn):
    P = lambda s: doc.add_paragraph(style=s)
    styled(P("Kicker"), cfg.get("article_type", "Original Research Article").upper(), spacing=1.6)
    text_run(P("Article Title"), cfg["title"])
    affs, p = cfg["affiliations"], P("Authors")
    for i, a in enumerate(cfg["authors"]):
        if i: styled(p, " and " if i == len(cfg["authors"])-1 and i == 1 else (", and " if i == len(cfg["authors"])-1 else ", "))
        text_run(p, a["name"], bold=True); styled(p, ",".join(map(str, a["affiliations"])), superscript=True)
    for i, a in enumerate(affs, 1):
        p = P("Affiliation"); styled(p, str(i), superscript=True); text_run(p, " " + a)
    p = P("Correspondence"); styled(p, "Correspondence: ", bold=True); text_run(p, cfg["correspondence"])

    t = new_table(doc, 1, [1.75, 4.75]); a, b = t.rows[0].cells
    rule = {"top": (6, GOLD), "bottom": (6, GOLD)}
    cell_fmt(a, CREAM, (80, 130, 110, 100), rule); cell_fmt(b, None, (80, 190, 110, 40), rule)
    q = a.paragraphs[0]; q.style = "Info Head"; q.paragraph_format.space_before = Pt(0); styled(q, "ARTICLE INFO", spacing=.8, color=GOLD)
    def head(s): styled(a.add_paragraph(style="Info Head"), s)
    def info(k, v):
        p = a.add_paragraph(style="Info Text")
        if k: styled(p, k + ": ", italic=True)
        text_run(p, v)
    head("Article history"); info(cfg.get("received_label", "Submitted"), cfg["received"])
    if cfg.get("revised"): info("Revised", cfg["revised"])
    info("Accepted", cfg["accepted"]); info("Published", iss["publication_date"])
    head("Keywords"); [info(None, k) for k in cfg["keywords"]]
    doi = cfg["doi"]; real = doi.startswith("10.") and "[" not in doi
    head("DOI")
    if real: hyperlink(a.add_paragraph(style="Info Text"), "https://doi.org/" + doi, doi)
    else: info(None, doi)
    if cfg.get("data_availability"): head("Data & code availability"); info(None, cfg["data_availability"])
    q = b.paragraphs[0]; q.style = "Abstract Head"; styled(q, "Abstract")
    for label, text in body.abstract:
        p = b.add_paragraph(style="Abstract Text")
        if label: styled(p, label.rstrip(".:") + ". ", bold=True, color=BLUE)
        body.inl(p, text)
    p = P("Cite"); styled(p, "Cite this article: ", bold=True, color=BLUE)
    title = cfg["title"]; text_run(p, f"{cfg['citation_authors']} ({iss['year']}). {title}{'' if title[-1] in '?!.' else '.'} ")
    styled(p, iss["journal"], italic=True); styled(p, ", ")
    part = iss.get("special_edition") or iss["number"]
    if iss.get("volume"): text_run(p, str(iss["volume"]), italic=True); part = f"({part})"
    text_run(p, f"{part}, {pages}. ")
    hyperlink(p, "https://doi.org/" + doi, "https://doi.org/" + doi) if real else text_run(p, "https://doi.org/" + doi)
    borders(p._p.get_or_add_pPr(), bottom=("single", 4, 5, GOLD))

    # date sanity
    from datetime import datetime
    d = {}
    for k, v in (("received", cfg["received"]), ("revised", cfg.get("revised")), ("accepted", cfg["accepted"]), ("published", iss["publication_date"])):
        try: d[k] = datetime.strptime(v, "%B %d, %Y")
        except (ValueError, TypeError): v and warn(f"{k} date is a placeholder or not 'Month DD, YYYY': {v}")
    ks = list(d)
    for x, y in zip(ks, ks[1:]):
        if d[x] > d[y]: warn(f"DATE CONFLICT: {x} ({d[x]:%Y-%m-%d}) is after {y} ({d[y]:%Y-%m-%d}): ask the editor")

LEFTOVER = re.compile(r"\bper R\d\b|\breviewer(?:s)?\s+(?:\d|requested|asked|suggested)|original submission|replacement file|author note|manuscript id", re.I)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("paper"); ap.add_argument("--end-page", type=int); a = ap.parse_args()
    folder = Path(a.paper).resolve(); iss = json.loads((ROOT / "issue.json").read_text()); cfg = json.loads((folder / "config.json").read_text())
    msgs = []; warn = lambda m: msgs.append(m) if m not in msgs else None
    cfg["doi"] = make_doi(iss, cfg, folder, warn)
    for n, ln in enumerate((folder / "body.md").read_text().splitlines(), 1):
        if LEFTOVER.search(ln): warn(f"possible peer-review leftover, body.md line {n}: {ln.strip()[:70]}")
    s, e = cfg["start_page"], a.end_page or cfg["start_page"]
    pages = f"{s}–{e}" if e != s else str(s)
    doc = Document(); make_styles(doc)
    vol = f"{'Vol. ' + str(iss['volume']) + ', ' if iss.get('volume') else ''}{iss.get('special_edition') or 'No. ' + str(iss['number'])} ({iss['year']}), {'pp.' if e != s else 'p.'} {pages}"
    header_footer(doc, iss, cfg, vol, warn)
    body = Body(doc, folder, cfg, warn); front(doc, body, iss, cfg, pages, warn); body.blocks(body.ast["blocks"])
    z = doc.settings.element.find(qn("w:zoom"))
    if z is not None: z.set(qn("w:percent"), "100")
    for root in (doc.element, doc.sections[0].first_page_header._element):   # else LibreOffice pads pictures by 0.125"
        for x in root.iter(qn("wp:inline")):
            for k in ("distT", "distB", "distL", "distR"): x.set(k, "0")
    cp = doc.core_properties; cp.title, cp.author, cp.subject = cfg["title"], ", ".join(x["name"] for x in cfg["authors"]), f"{iss['journal']}, {vol}"; cp.keywords = ", ".join(cfg["keywords"]); cp.comments = ""
    out = ROOT / "output" / folder.name; out.mkdir(parents=True, exist_ok=True); dx = out / f"{file_stem(iss, cfg)}.docx"
    for f in [*out.glob("*.docx"), *out.glob("*.pdf")]:      # drop this paper's earlier builds under a previous name
        if f.stem != dx.stem and f.stem.startswith((folder.name, iss["abbreviation"] + "_")): f.unlink()
    doc.save(dx)
    if iss.get("doi_source") == "zenodo": zenodo_sheet(iss, cfg, pages, body, out / "zenodo_details.txt")
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / dx.name; drops = pdf_variant(dx, src, body.placed, warn)
        def convert(f, to, where):
            r = subprocess.run(["soffice", f"-env:UserInstallation=file://{tmp}/profile", "--headless", "--convert-to", to, "--outdir", str(where), str(f)], capture_output=True, text=True, timeout=180)
            if r.returncode: sys.exit("ERROR: LibreOffice failed: " + r.stderr)
        if drops:
            convert(src, "odt", tmp); src = src.with_suffix(".odt"); lower_inline_math(src, drops)
        convert(src, "pdf", out)
    pdf = dx.with_suffix(".pdf")
    if not pdf.exists() or pdf.stat().st_mtime < dx.stat().st_mtime: sys.exit("ERROR: PDF conversion failed")
    import pymupdf as fitz
    with fitz.open(pdf) as d: n = len(d)
    if a.end_page:
        for m in msgs: print("  WARNING:", m, file=sys.stderr)
        print("  contents:", ", ".join(f"{v} {k.lower()}(s)" for k, v in body.counts.items()), f"; {body.nmath} formulas", file=sys.stderr)
    print(n)
if __name__ == "__main__": main()
