"""Pair Spanish and English pages with different slugs for the language switcher."""

import re

PAIRS = {
    "": "",
    "creditos/": "credits/",
    "preliminares/ornitorrinco-labs/": "preliminares/ornitorrinco-labs/",
    "preliminares/agradecimientos/": "preliminares/acknowledgements/",
    "preliminares/sobre-este-libro/": "preliminares/about-this-book/",
    "preliminares/sobre-el-autor/": "preliminares/about-the-author/",
    "00-introduccion/": "00-introduction/",
    "01-ideas-fundamentales/": "01-fundamental-ideas/",
    "02-entendimiento-complejo/": "02-complex-understanding/",
    "03-ciencias-de-la-complejidad/": "03-complexity-sciences/",
    "04-modelo-kolm3na/": "04-kolm3na-model/",
    "05-agentes-de-ia/": "05-ai-agents/",
    "06-conclusiones/": "06-conclusions/",
    "bibliografia/": "bibliography/",
    "como-citar/": "how-to-cite/",
}
EN_TO_ES = {v: k for k, v in PAIRS.items()}
PREFIX = "/mas-carbono-menos-silicio"


def _local_url(page_url: str) -> tuple[str, str]:
    """Return (locale, path relative to that language's root)."""
    url = (page_url or "").lstrip("/")
    if url.startswith("en/"):
        return "en", url[3:]
    return "es", url


def on_post_page(output, page, config):
    locale, local = _local_url(page.url)
    if locale == "es":
        en_path = PAIRS.get(local)
        if en_path is None:
            return output
        target = f"{PREFIX}/en/{en_path}" if en_path else f"{PREFIX}/en/"
        output = re.sub(
            r'(href=")(/mas-carbono-menos-silicio/en/")(\s+hreflang="en")',
            r"\1" + target + r'"\3',
            output,
        )
    else:
        es_path = EN_TO_ES.get(local)
        if es_path is None:
            return output
        target = f"{PREFIX}/{es_path}" if es_path else f"{PREFIX}/"
        output = re.sub(
            r'(href=")(/mas-carbono-menos-silicio/")(\s+hreflang="es")',
            r"\1" + target + r'"\3',
            output,
        )
    return output
