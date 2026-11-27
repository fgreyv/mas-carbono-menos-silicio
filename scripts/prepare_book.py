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


def main():
    cfg = yaml.load((ROOT / "mkdocs.yml").read_text(encoding="utf-8"), Loader=_Loader)
    OUT.mkdir(parents=True, exist_ok=True)
    files = [f for f in nav_files(cfg["nav"]) if f not in SKIP]
    outputs = []
    for i, rel in enumerate(files):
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
