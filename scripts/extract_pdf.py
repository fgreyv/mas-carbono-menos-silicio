#!/usr/bin/env python3
"""Extracción del manuscrito PDF a Markdown (uso único, reproducible).

Convierte el PDF original de *Más Carbono, Menos Silicio – Cuaderno uno* en
capítulos Markdown bajo docs/. Solo corrige artefactos de extracción
(encabezados/pies de página, números de página, saltos de línea); el texto
del autor se conserva tal cual.

Uso: python scripts/extract_pdf.py RUTA_AL_PDF
"""
import json
import re
import sys
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
IMG = DOCS / "assets" / "img"
FIRST_BODY_PAGE = 8          # página PDF (1-based) donde empieza el contenido
BACKGROUND_XREFS = {15}      # logotipo de fondo repetido en cada página
COVER_XREFS = {7, 13}
VECTOR_FIGURES = {83: (220, 510, 392, 692)}   # gráficos vectoriales (pág. PDF)

CHAPTERS = [  # (texto del H1 normalizado, archivo, título de navegación)
    ("SOBRE 0RNITORRINCO LABS", "preliminares/ornitorrinco-labs.md", "Sobre 0rnitorrinco Labs"),
    ("AGRADECIMIENTOS", "preliminares/agradecimientos.md", "Agradecimientos"),
    ("SOBRE ESTE LIBRO", "preliminares/sobre-este-libro.md", "Sobre este libro"),
    ("SOBRE EL AUTOR", "preliminares/sobre-el-autor.md", "Sobre el autor"),
    ("INTRODUCCION", "00-introduccion.md", "Introducción"),
    ("CAPITULO 1", "01-ideas-fundamentales.md", "1. Ideas fundamentales"),
    ("CAPITULO 2", "02-entendimiento-complejo.md", "2. Hacia un entendimiento complejo"),
    ("CAPITULO 3", "03-ciencias-de-la-complejidad.md", "3. Ciencias de la complejidad en Kolm3na"),
    ("CAPITULO 4", "04-modelo-kolm3na.md", "4. Modelo Kolm3na"),
    ("CAPITULO 5", "05-agentes-de-ia.md", "5. Agentes de IA en ciberseguridad"),
    ("CONCLUSIONES", "06-conclusiones.md", "Conclusiones"),
    ("BIBLIOGRAF", "bibliografia.md", "Bibliografía"),
]

BULLETS = {"\uf0fc", "\uf0b7", "\uf0a7", "\uf0d8", "•", "▪", "◦"}


URL_RE = re.compile(r"(https?://\S+|www\.\S+)")


def esc(t):
    parts = URL_RE.split(t)
    return "".join(p if i % 2 else _esc(p) for i, p in enumerate(parts))


def _esc(t):
    t = t.replace("\\", "\\\\")
    for ch in "*_`[]{}":
        t = t.replace(ch, "\\" + ch)
    t = t.replace("<", "&lt;").replace(">", "&gt;")
    return t


def cell_md(c):
    lines = [l.strip() for l in (c or "").split("\n") if l.strip()]
    out = ""
    for l in lines:
        if not out:
            out = esc(l)
        elif re.match(r"^[-•▪]\s", l):
            out += "<br />" + esc(l)
        else:
            out += ("" if out.endswith("-") else " ") + esc(l)
    return out.replace("|", "\\|")


def span_kind(s):
    f, size, flags = s["font"], s["size"], s["flags"]
    bold = "Bold" in f
    ital = "Italic" in f
    txt = s["text"]
    if size < 9.8 and txt.strip():
        if flags & 1 and re.fullmatch(r"\s*\d+\s*", txt):
            return "fn"
        if flags & 1:
            return "sup"
        return "sub"
    return ("b" if bold else "") + ("i" if ital else "")


def spans_to_md(spans, strip_bold=False):
    out = []
    runs = []
    for s in spans:
        if s["font"].startswith(("Wingdings", "Symbol")) and s["text"].strip() in BULLETS:
            continue
        k = span_kind(s)
        if strip_bold:
            k = k.replace("b", "").replace("i", "")
        if runs and runs[-1][0] == k and k not in ("fn",):
            runs[-1][1] += s["text"]
        else:
            runs.append([k, s["text"]])
    for k, t in runs:
        if k == "fn":
            out.append(f"[^{t.strip()}]")
            continue
        core = t.strip()
        if not core:
            out.append(t)
            continue
        lead = t[: len(t) - len(t.lstrip())]
        trail = t[len(t.rstrip()):]
        c = esc(core)
        if k == "sup":
            c = f"<sup>{c}</sup>"
        elif k == "sub":
            c = f"<sub>{c}</sub>"
        elif k == "bi":
            c = f"***{c}***"
        elif k == "b":
            c = f"**{c}**"
        elif k == "i":
            c = f"*{c}*"
        out.append(lead + c + trail)
    md = "".join(out)
    # fusiona marcas contiguas del mismo estilo: "*a* *b*" queda igual (válido)
    return md


def norm(t):
    t = t.upper()
    for a, b in zip("ÁÉÍÓÚ", "AEIOU"):
        t = t.replace(a, b)
    return re.sub(r"[^A-Z0-9]+", " ", t).strip()


def front_assets(doc):
    """Portada, favicon (ícono de la portada) y sello de licencia de la pág. 3."""
    import io
    from PIL import Image
    doc[0].get_pixmap(dpi=150).save(IMG / "portada.png")

    def with_mask(x, s):
        base = Image.open(io.BytesIO(doc.extract_image(x)["image"])).convert("RGB")
        mask = Image.open(io.BytesIO(doc.extract_image(s)["image"])).convert("L")
        base.putalpha(mask.resize(base.size))
        return base
    with_mask(13, 14).resize((128, 128), Image.LANCZOS).save(IMG / "favicon.png")
    with_mask(37, 38).save(IMG / "cc-by-nc.png")


def main(pdf):
    doc = pymupdf.open(pdf)
    IMG.mkdir(parents=True, exist_ok=True)
    front_assets(doc)
    # Índice del PDF (páginas 5-7) para reconocer títulos de sección
    toc_titles = set()
    for pno in range(4, 7):
        for line in doc[pno].get_text().splitlines():
            m = re.match(r"\s*(.+?)\s*\.{3,}\s*\d+\s*$", line)
            if m:
                toc_titles.add(norm(m.group(1)))
    toc_text = norm(" ".join(doc[p].get_text() for p in range(4, 7)))

    elements = []   # secuencia de (tipo, datos, página)
    footnotes = {}  # num -> texto md
    last_fn = None
    fig_count = 0
    report = {"pages": doc.page_count, "figures": [], "tables": [], "unknown_sup": []}

    for pno in range(FIRST_BODY_PAGE - 1, doc.page_count):
        page = doc[pno]
        pn = pno + 1
        excl = []  # regiones excluidas del texto (figuras/tablas)
        items = []  # (y, tipo, payload)

        # Figuras rasterizadas
        seen = set()
        for info in page.get_image_info(xrefs=True):
            xr = info["xref"]
            if xr in BACKGROUND_XREFS or xr in COVER_XREFS or xr == 0:
                continue
            bbox = pymupdf.Rect(info["bbox"])
            if bbox.width < 40 or bbox.height < 40 or (xr, tuple(bbox)) in seen:
                continue
            seen.add((xr, tuple(bbox)))
            fig_count += 1
            name = f"fig-{fig_count:03d}-p{pn:03d}.png"
            pix = pymupdf.Pixmap(doc, xr)
            smask = [im for im in page.get_images() if im[0] == xr]
            if smask and smask[0][1]:
                try:
                    pix = pymupdf.Pixmap(pix, pymupdf.Pixmap(doc, smask[0][1]))
                except Exception:
                    pass
            if pix.n - pix.alpha >= 4:
                pix = pymupdf.Pixmap(pymupdf.csRGB, pix)
            pix.save(IMG / name)
            excl.append(bbox)
            items.append((bbox.y0, "img", name))
            report["figures"].append({"page_pdf": pn, "file": name, "kind": "raster"})
        if pn in VECTOR_FIGURES:
            r = pymupdf.Rect(VECTOR_FIGURES[pn])
            fig_count += 1
            name = f"fig-{fig_count:03d}-p{pn:03d}.png"
            page.get_pixmap(clip=r, dpi=200).save(IMG / name)
            excl.append(r)
            items.append((r.y0, "img", name))
            report["figures"].append({"page_pdf": pn, "file": name, "kind": "vector (renderizado)"})

        # Tablas
        try:
            tabs = page.find_tables().tables if len(page.get_drawings()) > 20 else []
        except Exception:
            tabs = []
        for t in tabs:
            rows = t.extract()
            if not rows or t.col_count < 2:
                continue
            r = pymupdf.Rect(t.bbox)
            excl.append(r)
            clean = [[cell_md(c) for c in row] for row in rows]
            items.append((r.y0, "table", {"rows": clean, "top": r.y0, "bottom": r.y1}))
            report["tables"].append({"page_pdf": pn, "rows": t.row_count, "cols": t.col_count})

        # Líneas de texto
        raw = []
        for b in page.get_text("dict")["blocks"]:
            if b["type"] != 0:
                continue
            for l in b["lines"]:
                spans = [s for s in l["spans"]]
                if not spans:
                    continue
                bb = pymupdf.Rect(l["bbox"])
                raw.append((bb, spans))
        # fusiona fragmentos en la misma línea base
        raw.sort(key=lambda x: (round(x[0].y1), x[0].x0))
        lines = []
        for bb, spans in raw:
            if lines and abs(lines[-1][0].y1 - bb.y1) < 2.5 and bb.x0 >= lines[-1][0].x0:
                pbb, pspans = lines[-1]
                gap_sp = [] if "".join(s["text"] for s in pspans).endswith(" ") else [dict(spans[0], text=" ")]
                lines[-1] = (pbb | bb, pspans + gap_sp + spans)
            else:
                lines.append((bb, spans))

        fn_zone = False
        for bb, spans in lines:
            text = "".join(s["text"] for s in spans)
            f0 = spans[0]["font"]
            sz = max(s["size"] for s in spans if s["text"].strip()) if text.strip() else spans[0]["size"]
            # encabezado y número de página
            if bb.y1 < 60 and "Cuaderno uno" in text:
                continue
            if f0.startswith("Calibri") and re.fullmatch(r"\s*\d+\s*", text) and bb.x0 > 400:
                continue
            if any(r.intersects(bb) and (r & bb).get_area() > 0.5 * bb.get_area() for r in excl):
                continue
            if f0.startswith("Calibri") and not text.strip():
                if bb.y0 > 380:
                    fn_zone = True  # separador de notas al pie
                continue
            # notas al pie
            if f0.startswith("Calibri") and (fn_zone or bb.y0 > 400):
                fn_zone = True
                first = spans[0]
                if first["size"] < 9.5 and re.fullmatch(r"\d+", first["text"].strip()):
                    last_fn = (first["text"].strip(), pn)
                    footnotes[last_fn] = [text[len(first["text"]):]]
                elif last_fn is not None:
                    footnotes[last_fn].append(text)
                continue
            if not text.strip():
                items.append((bb.y0, "blank", None))
                continue
            kind = "text"
            if sz >= 20:
                kind = "h1"
            elif all(("Bold" in s["font"]) for s in spans if s["text"].strip()) and sz >= 12.5 and not any(
                s["font"].startswith(("Wingdings", "Symbol")) for s in spans):
                kind = "bold"
            elif sz < 11.5 and f0.startswith("Times"):
                kind = "small"
            bullet = spans[0]["text"].strip() in BULLETS or (
                spans[0]["font"].startswith(("Wingdings", "Symbol")))
            items.append((bb.y0, kind, {"spans": spans, "text": text, "x": bb.x0, "bullet": bullet}))

        items.sort(key=lambda x: x[0])
        for y, kind, payload in items:
            elements.append((kind, payload, pn))
        elements.append(("pagebreak", None, pn))

    # ---------- ensamblaje en bloques ----------
    blocks = []  # dicts: type, md, page
    cur = None   # párrafo en construcción

    def flush():
        nonlocal cur
        if cur:
            blocks.append(cur)
        cur = None

    def ends_sentence(md):
        return bool(re.search(r"[.:!?;”\"»)\]]\**\s*(\[\^\d+\])?\s*$", md))

    for kind, p, pn in elements:
        if kind == "pagebreak":
            if cur and cur["type"] in ("p", "li", "oli") and ends_sentence(cur["md"]):
                cur["pending_break"] = True
            continue
        if kind == "blank":
            flush()
            continue
        if kind in ("img", "table"):
            flush()
            if kind == "table" and blocks and blocks[-1]["type"] == "table" and blocks[-1].get("bottom", 0) > 600 \
                    and p["top"] < 120 and len(p["rows"][0]) == len(blocks[-1]["rows"][0]):
                rows = p["rows"]
                if rows[0] == blocks[-1]["rows"][0]:
                    rows = rows[1:]
                if rows and not rows[0][0].strip():
                    prev = blocks[-1]["rows"][-1]
                    for ci, c in enumerate(rows[0]):
                        if c.strip():
                            prev[ci] = (prev[ci] + "<br />" + c) if prev[ci] else c
                    rows = rows[1:]
                blocks[-1]["rows"] += rows
                blocks[-1]["bottom"] = p["bottom"]
                continue
            if kind == "img":
                blocks.append({"type": "img", "src": p, "page": pn})
            else:
                blocks.append({"type": "table", "rows": p["rows"], "bottom": p["bottom"], "page": pn})
            continue
        if kind == "h1":
            t = p["text"].strip()
            if cur and cur["type"] == "h1" and cur["page"] == pn:
                cur["md"] += " " + esc(t)
                cur["raw"] += " " + t
                continue
            flush()
            cur = {"type": "h1", "md": esc(t), "raw": t, "page": pn}
            continue
        if kind == "bold":
            t = p["text"]
            if cur and cur["type"] == "bold" and cur["page"] == pn:
                sep = "" if cur["rawt"].endswith(("-",)) and not cur["rawt"].endswith(" ") else " "
                cur["rawt"] = cur["rawt"].rstrip() + sep + t.strip() if cur["rawt"].endswith(" ") else cur["rawt"] + t.strip()
                cur["spans"] += p["spans"]
                continue
            flush()
            cur = {"type": "bold", "rawt": t, "spans": list(p["spans"]), "page": pn}
            continue
        md = re.sub(r"\[\^(\d+)\]", lambda m: f"[^{m.group(1)}@{pn}]", spans_to_md(p["spans"]))
        if p["bullet"]:
            flush()
            cur = {"type": "li", "md": md.strip(), "raw": p["text"], "page": pn, "x": p["x"]}
            continue
        if cur and cur["type"] == "li" and p["x"] < cur["x"] - 5:
            flush()
        if kind != "small" and pn < 360 and re.match(r"^\s*\d{1,2}[.)]\s+\S", p["text"]) and not (
                cur and cur["type"] in ("p", "li", "oli") and not ends_sentence(cur["md"])):
            flush()
            cur = {"type": "oli", "md": md.strip(), "raw": p["text"], "page": pn}
            continue
        if kind == "small" and cur is None and blocks and blocks[-1]["type"] == "table" \
                and (re.match(r"^\s*-\s", p["text"]) or blocks[-1].get("tail")):
            row = blocks[-1]["rows"][-1]
            sep = "<br />" if re.match(r"^\s*-\s", p["text"]) else " "
            row[-1] = row[-1] + sep + esc(p["text"].strip())
            blocks[-1]["tail"] = True
            continue
        if blocks and blocks[-1]["type"] == "table":
            blocks[-1]["tail"] = False
        if kind == "small" and not (cur and cur["type"] == "caption") and not (
                blocks and blocks[-1]["type"] in ("img", "table")):
            flush()
            cur = {"type": "p", "md": md.strip(), "raw": p["text"], "page": pn}
            continue
        if kind == "small" and not (cur and cur["type"] == "caption"):
            flush()
            cur = {"type": "caption", "md": md.strip(), "raw": p["text"], "page": pn}
            continue
        if cur and cur["type"] in ("p", "li", "oli", "caption"):
            if cur.get("pending_break") and not re.match(r"^\s*[a-záéíóúñ]", p["text"]):
                flush()
            else:
                sep = " " if cur["raw"].endswith((" ", "\u00a0")) or cur.get("pending_break") else ""
                cur["md"] = cur["md"].rstrip() + sep + md.lstrip() if sep else cur["md"] + md.lstrip()
                cur["raw"] = p["text"]
                cur.pop("pending_break", None)
                continue
        if cur and cur["type"] not in ("p", "li", "oli", "caption"):
            flush()
        cur = {"type": "p", "md": md.strip(), "raw": p["text"], "page": pn}
    flush()

    # ---------- cabeceras en negrita: secciones o párrafos ----------
    for b in blocks:
        if b["type"] == "bold":
            title = b["rawt"].strip()
            n = norm(title)
            hmd = re.sub(r"\s+", " ", spans_to_md(b["spans"], strip_bold=True)).strip()
            if "=" in title:
                b["type"], b["md"] = "formula", re.sub(r"\s+", " ", spans_to_md(b["spans"])).strip()
            elif n in toc_titles or (len(n) > 25 and n in toc_text) or re.match(r"FASE \d ", n):
                b["type"], b["md"] = "h2", hmd
            elif len(title) < 110 and not re.search(r"[.]\s*$", title):
                b["type"], b["md"] = "h3", hmd
            else:
                b["type"], b["md"] = "p", spans_to_md(b["spans"])

    # ---------- fusiona títulos h1 partidos y divide en capítulos ----------
    chapters = []
    for b in blocks:
        if b["type"] == "h1":
            n = norm(b["raw"])
            match = next((c for c in CHAPTERS if n.startswith(norm(c[0]))), None)
            if match and (not chapters or chapters[-1]["file"] != match[1]):
                chapters.append({"file": match[1], "nav": match[2], "title": b["raw"].strip(),
                                 "page": b["page"], "blocks": []})
                continue
            if chapters and chapters[-1]["page"] == b["page"]:
                chapters[-1]["title"] += " " + b["raw"].strip()
                continue
        if chapters:
            chapters[-1]["blocks"].append(b)

    used_fn = set()
    manifest = []
    for ch in chapters:
        title = re.sub(r"\s+", " ", ch["title"]).strip()
        out = []
        refs = []
        lis = False
        blist = ch["blocks"]
        for bi, b in enumerate(blist):
            t = b["type"]
            if t == "li":
                if lis == "ol":
                    out.append("")
                out.append(f"- {b['md']}")
                lis = "ul"
                continue
            if t == "oli":
                # lista real solo si es una serie consecutiva que empieza en 1
                j = bi
                while j > 0 and blist[j - 1]["type"] == "oli":
                    j -= 1
                k = bi
                while k + 1 < len(blist) and blist[k + 1]["type"] == "oli":
                    k += 1
                first_num = re.match(r"^(\d+)", blist[j]["md"])
                real = k > j and first_num and first_num.group(1) == "1"
                if real:
                    if lis == "ul":
                        out.append("")
                    out.append(re.sub(r"^(\d{1,2})\)\s", r"\1. ", b["md"]))
                    lis = "ol"
                    continue
                if lis:
                    out.append("")
                    lis = False
                out.append(re.sub(r"^(\d{1,2})([.)])", r"\1\\\2", b["md"]))
                out.append("")
                continue
            if lis:
                out.append("")
                lis = False
            if t == "p":
                if b["md"].strip() == "PAGINA INTENCIONALMENTE DEJADA SIN CONTENIDO":
                    continue
                out.append(re.sub(r"(?<![*\\])\* \*(?!\*)", " ", b["md"]))
            elif t == "formula":
                out.append(f'<p class="formula" markdown>{b["md"]}</p>')
            elif t == "h2":
                out.append(f"## {b['md']}")
            elif t == "h3":
                out.append(f"### {b['md']}")
            elif t == "img":
                nxt = blist[bi + 1] if bi + 1 < len(blist) else None
                alt = re.sub(r"[*\\]", "", nxt["md"]).strip() if nxt and nxt["type"] == "caption" else f"Figura (pág. {b['page'] - 1} del original)"
                alt = alt.replace("[", "(").replace("]", ")")
                src = "../" * ch["file"].count("/") + "assets/img/" + b["src"]
                out.append(f"![{alt}]({src}){{ loading=lazy }}")
            elif t == "caption":
                out.append(f'<p class="caption" markdown>{b["md"]}</p>')
            elif t == "table":
                rows = b["rows"]
                out.append("| " + " | ".join(c or " " for c in rows[0]) + " |")
                out.append("|" + "---|" * len(rows[0]))
                for r in rows[1:]:
                    out.append("| " + " | ".join(c or " " for c in r) + " |")
            out.append("")
        body = "\n".join(out)
        fn_lines = []
        ids_used = set()
        for ref in dict.fromkeys(re.findall(r"\[\^(\d+@\d+)\]", body)):
            n_, pg = ref.split("@")
            key = next(((n_, q) for q in (int(pg), int(pg) + 1, int(pg) - 1) if (n_, q) in footnotes), None)
            if key and key not in used_fn:
                txt = " ".join(x.strip() for x in footnotes[key])
                txt = re.sub(r"\s+", " ", txt).strip()
                fid = n_ if n_ not in ids_used else f"{n_}-{pg}"
                ids_used.add(fid)
                body = body.replace(f"[^{ref}]", f"[^{fid}]")
                fn_lines.append(f"[^{fid}]: {esc(txt)}")
                used_fn.add(key)
            else:
                body = body.replace(f"[^{ref}]", f"<sup>{n_}</sup>")
                report["unknown_sup"].append({"file": ch["file"], "num": n_, "page_pdf": int(pg)})
        desc = f"{ch['nav']} — Más Carbono, Menos Silicio (Cuaderno uno), Freddy V. Grey."
        fm = f"---\ntitle: \"{ch['nav']}\"\ndescription: \"{desc}\"\n---\n\n"
        content = fm + f"# {esc(title)}\n\n" + re.sub(r"\n{3,}", "\n\n", body).strip() + "\n"
        if fn_lines:
            content += "\n" + "\n".join(fn_lines) + "\n"
        path = DOCS / ch["file"]
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        manifest.append({"file": ch["file"], "nav": ch["nav"], "title": title, "start_page_pdf": ch["page"],
                         "start_page_book": ch["page"] - 1, "words": len(re.findall(r"\w+", body))})
    report["chapters"] = manifest
    report["footnotes_total"] = len(footnotes)
    report["footnotes_unreferenced"] = [list(k) for k in sorted(set(footnotes) - used_fn, key=lambda k: k[1])]
    (ROOT / "scripts" / "extraction-report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2))
    print(json.dumps({k: v for k, v in report.items() if k != "figures"}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main(sys.argv[1])
