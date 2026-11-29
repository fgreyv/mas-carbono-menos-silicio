#!/usr/bin/env python3
"""Prepara los capítulos de docs/ para Pandoc (PDF y EPUB).

- Respeta el orden de navegación de mkdocs.yml.
- Quita el front matter YAML de cada archivo.
- Hace únicos los identificadores de notas al pie entre capítulos.
- Convierte las leyendas HTML del sitio (<p class="caption">) en leyendas de figura.
- Reescribe rutas de imágenes relativas a la raíz del repositorio.
"""
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
OUT = Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / "_book")
SKIP = {"index.md", "como-citar.md"}


class _Loader(yaml.SafeLoader):
    pass


_Loader.add_multi_constructor("tag:yaml.org,2002:python/", lambda l, s, n: None)
_Loader.add_constructor("!ENV", lambda l, n: None)


def nav_files(nav):
    for item in nav:
        if isinstance(item, str):
            yield item
        elif isinstance(item, dict):
            for v in item.values():
                if isinstance(v, str):
                    yield v
                else:
                    yield from nav_files(v)


def lang_nav(cfg, lang):
    if not lang:
        return cfg["nav"]
    for plugin in cfg.get("plugins") or []:
        if not isinstance(plugin, dict) or "i18n" not in plugin:
            continue
        for item in plugin["i18n"].get("languages") or []:
            if item.get("locale") == lang and item.get("nav"):
                return item["nav"]
    raise SystemExit(f"No nav found for language {lang}")


def main():
    global OUT
    args = sys.argv[1:]
    lang = None
    if "--lang" in args:
        i = args.index("--lang")
        lang = args[i + 1]
        del args[i:i + 2]
    if args:
        OUT = Path(args[0])
    cfg = yaml.load((ROOT / "mkdocs.yml").read_text(encoding="utf-8"), Loader=_Loader)
    OUT.mkdir(parents=True, exist_ok=True)
    skip = set(SKIP)
    if lang == "en":
        skip = {"index.md", "how-to-cite.md"}
    files = [f for f in nav_files(lang_nav(cfg, lang)) if f not in skip]
    outputs = []
    docs_root = DOCS / lang if lang else DOCS
    for i, rel in enumerate(files):
        src = docs_root / rel
        if not src.exists():
            src = DOCS / rel
        text = src.read_text(encoding="utf-8")
        text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
        text = re.sub(r"\[\^([\w-]+)\]", lambda m: f"[^c{i:02d}-{m.group(1)}]", text)
        # rutas de imágenes -> relativas a docs/
        base = src.parent

        def fix(m):
            p = (base / m.group(2)).resolve().relative_to(DOCS.resolve())
            return f"![{m.group(1)}](docs/{p.as_posix()})"
        text = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", fix, text)
        text = re.sub(r"\{ loading=lazy \}", "", text)
        text = re.sub(r"\{ width=\"(\d+)\" \}", r"{width=\1px}", text)
        # leyenda inmediatamente después de una imagen: ya es el texto alternativo -> se elimina
        text = re.sub(r"(!\[[^\]]*\]\([^)]+\)[^\n]*\n\n)<p class=\"caption\" markdown>.*?</p>\n", r"\1", text)
        text = re.sub(r"<p class=\"(caption|formula)\" markdown>(.*?)</p>", r"::: \1\n\2\n:::", text)
        text = re.sub(r"<p class=\"mcms-dedication\">(.*?)</p>", r"::: dedication\n\1\n:::", text)
        text = re.sub(r"^!!! note \"(.*?)\"\n((?:    .*\n?)+)",
                      lambda m: f"**{m.group(1)}**\n\n" + re.sub(r"^    ", "", m.group(2), flags=re.M), text, flags=re.M)
        name = f"{i:02d}-{Path(rel).name}"
        (OUT / name).write_text(text, encoding="utf-8")
        outputs.append(str(OUT / name))
    print("\n".join(outputs))


if __name__ == "__main__":
    main()
