#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""sitio.py — mantenimiento de opengeorock.org, sin dependencias.

    python tools/sitio.py            sincroniza y regenera
    python tools/sitio.py --check    sincroniza y además comprueba

Qué hace (idempotente, se puede lanzar cuantas veces se quiera):

* Sustituye en cada página las regiones marcadas ``<!-- @inc X -->`` …
  ``<!-- @end X -->`` por los parciales de ``tools/partials/`` (cabecera, pie,
  cabeza del documento, índice lateral de la documentación…), con las rutas
  relativas correctas para la profundidad de la página y su idioma.
* Pone el idioma y la raíz relativa en ``<html>``, el selector EN/ES, los
  ``hreflang`` y la entrada activa del menú.
* En la documentación: numera secciones (h2), ecuaciones (``div.eq``),
  figuras (``figure.fig``) y tablas (``figure.tbl``) con el número del
  capítulo, rellena las referencias cruzadas ``a.xref``, genera «en esta
  página», anterior/siguiente y la portada de grupos.
* Rellena ``<span data-v></span>`` con la versión de OGR Slip2D y
  ``<span data-v="data"></span>`` con la del programa que se nombre.
  ``<span data-vdoc="slip2d"></span>`` lleva la versión que describe el
  manual (``docs_version`` de site.json; si no hay, la de ``version``).
* Rellena las tablas de descarga ``<!-- @inc dl:PROGRAMA -->`` con los archivos
  de la última versión de cada programa (``programs.*.release`` de site.json),
  la matriz programa × sistema ``<!-- @inc dlmatrix -->``, la fila de botones
  ``<!-- @inc latestrow -->`` y el bloque de descarga de una ficha
  ``<!-- @inc latest:PROGRAMA -->``. El botón «última versión» abre
  ``<repo>/releases/latest``; un programa sin release lo lleva bloqueado.
* En la documentación, una página del árbol cuyo archivo aún no existe sale
  sin enlace (``.pend``); el grupo de tutoriales no lleva número.
* «Code cited on this page»: los enlaces de los ``.ic-foot`` del artículo, en
  la columna «en esta página»; y el árbol despliega los apartados de la página
  abierta (``ol.subs``).
* Las páginas de redirección (``<meta http-equiv="refresh">``) no se tocan ni
  entran en el buscador ni en el sitemap.
* Genera el índice de búsqueda (``assets/js/search-index.{en,es}.js``) y
  ``sitemap.xml``.

Con ``--check`` además: enlaces y anclas rotos, paridad EN/ES, imágenes de
más de 300 KB, ``<img>`` sin ``alt``, ecuaciones sin renderizar
(``node tools/render_math.cjs``) y marcadores ``{{…}}`` olvidados.

La estructura de la documentación vive en ``tools/site.json``: un árbol de
capítulos por programa (``programs.<clave>.docs``), servido en
``docs/<clave>/<capítulo>/<página>.html``. Añadir una página es añadirla allí y
crear el archivo.
"""
from __future__ import annotations

import argparse
import html as htmlmod
import json
import posixpath
import re
import sys
import unicodedata
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / "tools"
PARTIALS = TOOLS / "partials"
CFG = json.loads((TOOLS / "site.json").read_text(encoding="utf-8"))
BASE = CFG["base_url"]
VERSION = CFG["version"]
PROGS: dict = CFG["programs"]
DOC_PROGS = [k for k, v in PROGS.items() if v.get("docs")]

EXCLUDE_TOP = {".git", ".claude", ".vscode", "tools", "spec", "dev", "node_modules", "assets"}
IMG_BUDGET = 300 * 1024

L = {
    "en": {
        "docs": "Documentation", "fig": "Figure", "tbl": "Table", "eq": "Eq.", "sec": "Section",
        "prev": "Previous", "next": "Next", "on_page": "On this page", "print": "Print this page",
        "edit": "Edit this page", "issue": "Report a problem", "describes": "Describes", "devel": "development",
        "docs_home": "Documentation home", "contents": "Contents", "search": "Search the documentation",
        "anchor": "Link to this section", "lang": "Language", "chapter": "Chapter",
        "crumbs": "Breadcrumb", "pager": "Pages", "programs": "Programs", "soon": "In preparation",
        "download": "Download", "source": "Source code on GitHub", "os": {"windows": "Windows", "macos": "macOS", "linux": "Linux"},
        "program": "Program", "latest": "Latest", "latest_v": "Latest version", "latest_dl": "Download the latest version",
        "first": "No installers yet", "all_inst": "All installers and checksums",
        "from_src": "From the source code", "dev": "In development",
        "no_inst": "It runs from its source code, the",
        "rel_page": "development version on GitHub", "rel_tail": ", which is always the latest", "cited": "Code cited on this page", "lines": "lines", "empty": "In preparation.",
        "kind": {"setup": "Installer", "msi": "MSI package", "zip": "Portable ZIP", "pkg": "Installer package",
                 "dmg": "Disk image", "deb": "Debian · Ubuntu", "rpm": "Fedora · RHEL", "tar": "Portable archive"},
    },
    "es": {
        "docs": "Documentación", "fig": "Figura", "tbl": "Tabla", "eq": "Ec.", "sec": "Sección",
        "prev": "Anterior", "next": "Siguiente", "on_page": "En esta página", "print": "Imprimir esta página",
        "edit": "Editar esta página", "issue": "Informar de un problema", "describes": "Válido para", "devel": "desarrollo",
        "docs_home": "Portada de la documentación", "contents": "Contenido", "search": "Buscar en la documentación",
        "anchor": "Enlace a esta sección", "lang": "Idioma", "chapter": "Capítulo",
        "crumbs": "Ruta de navegación", "pager": "Páginas", "programs": "Programas", "soon": "En preparación",
        "download": "Descargar", "source": "Código fuente en GitHub", "os": {"windows": "Windows", "macos": "macOS", "linux": "Linux"},
        "program": "Programa", "latest": "Última", "latest_v": "Última versión", "latest_dl": "Descargar la última versión",
        "first": "Aún sin instaladores", "all_inst": "Todos los instaladores y sus sumas",
        "from_src": "Desde el código fuente", "dev": "En desarrollo",
        "no_inst": "Funciona desde su código fuente, la",
        "rel_page": "versión de desarrollo en GitHub", "rel_tail": ", que es siempre la más reciente", "cited": "Código citado en esta página", "lines": "líneas", "empty": "En preparación.",
        "kind": {"setup": "Instalador", "msi": "Paquete MSI", "zip": "ZIP portátil", "pkg": "Paquete instalador",
                 "dmg": "Imagen de disco", "deb": "Debian · Ubuntu", "rpm": "Fedora · RHEL", "tar": "Archivo portátil"},
    },
}

ICON = {
    "search": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>',
    "book": '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" aria-hidden="true"><path d="M4 5.5A2.5 2.5 0 016.5 3H20v15H6.5A2.5 2.5 0 004 20.5z"/><path d="M4 20.5A2.5 2.5 0 016.5 18H20v3H6.5A2.5 2.5 0 014 20.5z"/></svg>',
    "list": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M8 6h13M8 12h13M8 18h13M3 6h.01M3 12h.01M3 18h.01"/></svg>',
    "print": '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" aria-hidden="true"><path d="M6 9V3h12v6"/><rect x="3" y="9" width="18" height="8" rx="1.5"/><path d="M6 14h12v7H6z"/></svg>',
}

# ---------------------------------------------------------------------------
# rutas


def all_pages() -> list[str]:
    out = []
    for p in ROOT.rglob("*.html"):
        rel = p.relative_to(ROOT).as_posix()
        parts = rel.split("/")
        if parts[0] in EXCLUDE_TOP or any(x.startswith("_") for x in parts):
            continue
        out.append(rel)
    return sorted(out)


def lang_of(rel: str) -> str:
    return "es" if rel.startswith("es/") else "en"


def base_rel(rel: str) -> str:
    return rel[3:] if rel.startswith("es/") else rel


def root_of(rel: str) -> str:
    # GitHub Pages sirve 404.html en cualquier ruta inexistente, a cualquier
    # profundidad: sus enlaces tienen que ser absolutos desde la raíz.
    if base_rel(rel) == "404.html":
        return "/"
    return "../" * rel.count("/")


def localized(base: str, lang: str) -> str:
    return ("es/" + base) if lang == "es" else base


def pretty(rel: str) -> str:
    return rel[: -len("index.html")] if rel.endswith("index.html") else rel


def nav_key(rel: str) -> str | None:
    b = base_rel(rel)
    for prefix, key in CFG["nav_sections"].items():
        if b.startswith(prefix):
            return key
    return None


# ---------------------------------------------------------------------------
# documentación: índice plano

DOC_PAGES: list[dict] = []
for _k in DOC_PROGS:
    for _g in PROGS[_k]["docs"]:
        for _p in _g["pages"]:
            DOC_PAGES.append({**_p, "group": _g, "prog": _k, "rel": f"docs/{_k}/{_g['dir']}/{_p['slug']}.html"})
DOC_BY_REL = {d["rel"]: d for d in DOC_PAGES}


def written(rel: str, lang: str) -> bool:
    """¿Existe ya esta página (del árbol de site.json) en ese idioma? Las que no, salen sin enlace."""
    return (ROOT / localized(rel, lang)).exists()


def doc_live(key: str, lang: str) -> bool:
    """Un manual se enlaza cuando existe su portada en ese idioma."""
    return key in DOC_PROGS and written(f"docs/{key}/index.html", lang)


def gtitle(g: dict, lang: str) -> str:
    """Título de un capítulo: «3 · Theory manual»; el grupo de tutoriales no lleva número."""
    return f'{g["n"]} · {g[lang]}' if g["n"] else g[lang]


def nspan(n: str) -> str:
    return f'<span class="n">{n}</span>' if n else ""


def prog_of(rel: str) -> str | None:
    """El programa de una página de docs/<programa>/…, o None (el portal y el resto del sitio)."""
    parts = base_rel(rel).split("/")
    return parts[1] if len(parts) > 2 and parts[0] == "docs" and parts[1] in PROGS else None


def is_redirect(text: str) -> bool:
    return 'http-equiv="refresh"' in text[:1200]


# ---------------------------------------------------------------------------
# utilidades HTML


def region(text: str, name: str, content: str) -> str:
    pat = re.compile(r"(<!-- @inc %s -->)(.*?)(<!-- @end %s -->)" % (re.escape(name), re.escape(name)), re.S)
    return pat.sub(lambda m: m.group(1) + "\n" + content.strip("\n") + "\n" + m.group(3), text)


def has_region(text: str, name: str) -> bool:
    return f"<!-- @inc {name} -->" in text


def strip_tags(s: str) -> str:
    s = re.sub(r"<!--k-->.*?<!--/k-->", " ", s, flags=re.S)
    s = re.sub(r"<(script|style|svg)\b.*?</\1>", " ", s, flags=re.S | re.I)
    s = re.sub(r"<[^>]+>", " ", s)
    s = htmlmod.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def slugify(s: str) -> str:
    s = unicodedata.normalize("NFKD", strip_tags(s)).encode("ascii", "ignore").decode()
    s = re.sub(r"[^a-zA-Z0-9]+", "-", s).strip("-").lower()
    return s or "section"


def attr(tag: str, name: str) -> str | None:
    m = re.search(r'\s%s="([^"]*)"' % re.escape(name), tag)
    return m.group(1) if m else None


def set_attr(tag: str, name: str, value: str) -> str:
    if attr(tag, name) is not None:
        return re.sub(r'(\s%s=")[^"]*(")' % re.escape(name), lambda m: m.group(1) + value + m.group(2), tag, count=1)
    return tag[:-1] + f' {name}="{value}">' if tag.endswith(">") else tag


def partial(name: str, lang: str) -> str:
    for cand in (PARTIALS / f"{name}.{lang}.html", PARTIALS / f"{name}.html"):
        if cand.exists():
            return cand.read_text(encoding="utf-8")
    raise FileNotFoundError(f"falta el parcial {name} ({lang})")


def fill(tpl: str, ctx: dict) -> str:
    return re.sub(r"\{\{(\w+)\}\}", lambda m: str(ctx.get(m.group(1), m.group(0))), tpl)


def title_of(text: str) -> str:
    m = re.search(r"<title>(.*?)</title>", text, re.S)
    return htmlmod.unescape(m.group(1).strip()) if m else ""


def desc_of(text: str) -> str:
    m = re.search(r'<meta name="description" content="([^"]*)"', text)
    return htmlmod.unescape(m.group(1)) if m else ""


# ---------------------------------------------------------------------------
# parciales comunes


def has_lang(b: str, lang: str) -> bool:
    """¿Existe la página b (ruta sin «es/») en ese idioma? Mientras falte su traducción (se monta
    en la fase de español), el selector lleva a la portada de ese idioma y no se anuncia el
    hreflang; --check sigue avisando con «falta la versión ES de…»."""
    return (ROOT / localized(b, lang)).exists()


def lang_switch(rel: str) -> str:
    lang, root, b = lang_of(rel), root_of(rel), base_rel(rel)
    cur = ' aria-current="true"'
    en = b if has_lang(b, "en") else "index.html"
    es = b if has_lang(b, "es") else "index.html"
    return (
        f'<span class="lang" role="group" aria-label="{L[lang]["lang"]}">'
        f'<a href="{root}{en}" hreflang="en" lang="en"{cur if lang == "en" else ""}>EN</a>'
        f'<a href="{root}es/{es}" hreflang="es" lang="es"{cur if lang == "es" else ""}>ES</a></span>'
    )


def head_html(rel: str, text: str) -> str:
    lang, root, b = lang_of(rel), root_of(rel), base_rel(rel)
    alts = (
        f'<link rel="alternate" hreflang="en" href="{BASE}{pretty(b)}">\n'
        + (f'<link rel="alternate" hreflang="es" href="{BASE}{pretty("es/" + b)}">\n' if has_lang(b, "es") else "")
        + f'<link rel="alternate" hreflang="x-default" href="{BASE}{pretty(b)}">'
    )
    extra = []
    if b.startswith("docs/"):
        extra.append(f'<link rel="stylesheet" href="{root}assets/css/docs.css">')
    if "data-tex=" in text:
        extra.append(f'<link rel="stylesheet" href="{root}assets/vendor/katex/katex.min.css">')
    ctx = {
        "root": root, "base": BASE, "canonical": BASE + pretty(rel), "alternates": alts,
        "og_title": htmlmod.escape(title_of(text), quote=True), "og_desc": htmlmod.escape(desc_of(text), quote=True),
        "og_locale": "es_ES" if lang == "es" else "en_GB", "extra_css": "\n".join(extra), "version": VERSION,
    }
    return fill(partial("head", lang), ctx)


def header_html(rel: str) -> str:
    lang, root = lang_of(rel), root_of(rel)
    h = fill(partial("header", lang), {"root": root, "lroot": root + ("es/" if lang == "es" else ""),
                                       "lang_switch": lang_switch(rel), **version_ctx()})
    key = nav_key(rel)
    if key:
        h = re.sub(r'(<a [^>]*data-nav="%s")' % key, r'\1 aria-current="page"', h)
        h = h.replace(f'<div class="has-menu" data-nav="{key}"', f'<div class="has-menu current" data-nav="{key}"')
    return h


def footer_html(rel: str) -> str:
    lang, root = lang_of(rel), root_of(rel)
    return fill(partial("footer", lang), {"root": root, "lroot": root + ("es/" if lang == "es" else ""),
                                          "lang_switch": lang_switch(rel), **version_ctx()})


def version_ctx() -> dict:
    ctx = {"version": VERSION, "version_date": CFG["version_date"]}
    for k, v in PROGS.items():
        if v.get("version"):
            ctx[f"v_{k}"] = v["version"]
            ctx[f"d_{k}"] = v.get("date", "")
        main = next((x for x in v.get("release", {}).get("assets", []) if x.get("main")), None)
        if main and main.get("bytes"):
            ctx[f"s_{k}"] = mb(main["bytes"])
    return ctx


def mb(n: int) -> str:
    """Tamaño como lo muestran GitHub y los changelogs de los programas (MiB, con un decimal)."""
    return f"{n / 1048576:.1f} MB"


def downloads_html(rel: str, key: str) -> str:
    """Tabla de descargas directas de la última versión de un programa (componente .dl-rows)."""
    lang = lang_of(rel)
    t = L[lang]
    pr = PROGS[key]
    rel_ = pr["release"]
    url = f'{pr["repo"]}/releases/download/{rel_["tag"]}/'
    icon = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" '
            'stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11M7 10l5 5 5-5M5 20h14"/></svg>')
    rows = [f'<ul class="dl-rows" data-program="{key}">']
    for a in rel_["assets"]:
        # una versión preparada antes de publicarse no tiene aún tamaños ni sumas: se omiten (--check avisa)
        sha = f'<small title="SHA-256">sha256 {a["sha256"][:16]}…</small>' if a.get("sha256") else ""
        size = mb(a["bytes"]) if a.get("bytes") else ""
        label = f'{a["file"]} ({size})' if size else a["file"]
        cls = ' class="main"' if a.get("main") else ""
        rows.append(
            f'<li{cls}><span class="os">{t["os"][a["os"]]}<small>{t["kind"][a["kind"]]}</small></span>'
            f'<span class="file">{a["file"]}{sha}</span>'
            f'<span class="size">{size}</span>'
            f'<a class="get" href="{url}{a["file"]}" aria-label="{t["download"]} {label}">{icon}</a></li>'
        )
    rows.append("</ul>")
    return "\n".join(rows)


def fam_class(key: str) -> str:
    """Clase del tinte de familia de un programa (.fam-blocks…)."""
    return f'fam-{PROGS[key]["family"]}'


def latest_url(key: str) -> str:
    """La última release publicada: GitHub redirige siempre a ella, no hay que tocarla al subir de versión."""
    return f'{PROGS[key]["repo"]}/releases/latest'


def ext_link(href: str, text: str, cls: str = "") -> str:
    c = f' class="{cls}"' if cls else ""
    return f'<a{c} href="{href}" target="_blank" rel="noopener">{text}</a>'


def latest_html(rel: str, key: str) -> str:
    """Bloque de descarga de la tarjeta lateral de una ficha (region latest:clave)."""
    lang, root = lang_of(rel), root_of(rel)
    t, pr = L[lang], PROGS[key]
    if pr.get("release"):
        return (ext_link(latest_url(key), f'{t["latest_dl"]} <span class="arrow">↗</span>', "btn primary") + "\n"
                f'<a class="btn sm" href="{root}{localized("download/index.html", lang)}#{key}">{t["all_inst"]}</a>')
    return (f'<span class="btn primary locked" aria-disabled="true">{t["first"]}</span>\n'
            f'<p>{t["no_inst"]} {ext_link(pr["repo"], t["rel_page"] + " ↗")}{t["rel_tail"]}.</p>')


def systems(key: str, lang: str) -> str:
    oss = [a["os"] for a in PROGS[key].get("release", {}).get("assets", [])]
    return " · ".join(L[lang]["os"][o] for o in ("windows", "macos", "linux") if o in oss)


def latestrow_html(rel: str) -> str:
    """Fila de botones «última versión»: un programa por casilla, solo los que tienen release."""
    lang, root = lang_of(rel), root_of(rel)
    t = L[lang]
    out = ['<div class="latest-row">']
    for k, pr in PROGS.items():
        if not pr.get("release"):
            continue
        out.append(f'<div class="{fam_class(k)}"><div class="who">{prog_mark(k, root, 40)}<div><b>{pr["name"]}</b>'
                   f'<small>{systems(k, lang)}</small></div></div>'
                   + ext_link(latest_url(k), f'{t["latest_v"]} <span class="arrow">↗</span>', "btn primary") + "</div>")
    out.append("</div>")
    return "\n".join(out)


def dlmatrix_html(rel: str) -> str:
    """Matriz programa × sistema de la página de descargas (region dlmatrix)."""
    lang, root = lang_of(rel), root_of(rel)
    t = L[lang]
    oss = ("windows", "macos", "linux")
    out = ['<div class="dl-matrix-wrap">', '<table class="dl-matrix">',
           f'<thead><tr><th>{t["program"]}</th><th>{t["latest"]}</th>'
           + "".join(f'<th>{t["os"][o]}</th>' for o in oss) + "</tr></thead>", "<tbody>"]
    for k, pr in PROGS.items():
        if pr["status"] == "planned" or not pr.get("repo"):
            continue
        rl = pr.get("release")
        sub = " · ".join(x for x in (pr["version"], pr.get("date")) if x) if rl else t["dev"]
        row = [f'<tr class="{fam_class(k)}" id="{k}"><th scope="row"><div class="who">{prog_mark(k, root, 34)}'
               f'<div><b>{pr["name"]}</b><small>{sub}</small></div></div></th>']
        if rl:
            row.append(f'<td class="latest-c" data-os="{t["latest"]}">'
                       + ext_link(latest_url(k), f'{t["latest"]} ↗', "btn sm primary") + "</td>")
            url = f'{pr["repo"]}/releases/download/{rl["tag"]}/'
            for o in oss:
                files = [a for a in rl["assets"] if a["os"] == o]
                if not files:
                    row.append(f'<td class="none" data-os="{t["os"][o]}">{t["from_src"]}</td>')
                    continue
                cell = "".join(
                    f'<a class="f" href="{url}{a["file"]}">{a["file"]}</a>'
                    f'<span class="meta">{t["kind"][a["kind"]]}'
                    + (f' · {mb(a["bytes"])}' if a.get("bytes") else "")
                    + (f'<br>sha256 {a["sha256"]}' if a.get("sha256") else "") + "</span>"
                    for a in files)
                row.append(f'<td data-os="{t["os"][o]}">{cell}</td>')
        else:
            row.append(f'<td class="latest-c" data-os="{t["latest"]}"><span class="btn sm locked" aria-disabled="true">{t["first"]}</span></td>')
            row.append(f'<td class="none" colspan="3">{t["no_inst"]} {ext_link(pr["repo"], t["rel_page"] + " ↗")}{t["rel_tail"]}.</td>')
        out.append("".join(row) + "</tr>")
    out += ["</tbody>", "</table>", "</div>"]
    return "\n".join(out)


# ---------------------------------------------------------------------------
# documentación


def doc_link(root: str, lang: str, d: dict) -> str:
    return root + localized(d["rel"], lang)


def prog_mark(key: str, root: str, size: int = 26) -> str:
    pr = PROGS[key]
    if pr.get("icon"):
        return f'<img src="{root}assets/img/iconos/{pr["icon"]}" alt="" width="{size}" height="{size}">'
    return f'<span class="mk" aria-hidden="true">{pr.get("mark", "")}</span>'


def prog_links(key: str, rel: str, cls: str = "prog-links") -> str:
    """Enlaces de un programa a su descarga y a su repositorio de GitHub (proyecto de código abierto)."""
    lang, root = lang_of(rel), root_of(rel)
    t, pr = L[lang], PROGS[key]
    out = []
    if pr.get("release"):
        out.append(f'<a href="{root}{localized("download/index.html", lang)}#{key}">{t["download"]}</a>')
    if pr.get("repo"):
        out.append(f'<a href="{pr["repo"]}" target="_blank" rel="noopener">{t["source"]} ↗</a>')
    return f'<span class="{cls}">' + "".join(out) + "</span>" if out else ""


def progswitch_html(rel: str) -> str:
    """Los programas con documentación (enlazados) y los que la tendrán (sin enlace)."""
    lang, root = lang_of(rel), root_of(rel)
    cur = prog_of(rel)
    t = L[lang]
    out = [f'<nav class="doc-progs" aria-label="{t["programs"]}">']
    for k, pr in PROGS.items():
        if pr["status"] == "planned":
            continue
        name = pr["name"].replace("OGR ", "")
        if doc_live(k, lang):
            ac = ' aria-current="true"' if k == cur else ""
            ver = f'<small>{pr["version"]}</small>' if pr.get("version") else ""
            out.append(f'<a href="{root}{localized(f"docs/{k}/index.html", lang)}"{ac}>{prog_mark(k, root, 22)}<span>{name}</span>{ver}</a>')
        else:
            out.append(f'<span class="soon" title="{t["soon"]}">{prog_mark(k, root, 22)}<span>{name}</span><small>{t["soon"]}</small></span>')
    out.append("</nav>")
    return "".join(out)


def doc_item(root: str, lang: str, d: dict, extra: str = "", li_extra: str = "") -> str:
    """Una página del árbol: enlazada si ya existe en ese idioma; si no, sin enlace (.pend)."""
    n = d["n"]
    cls = "" if n else ' class="nonum"'
    inner = f'{nspan(n)}<span>{d[lang]}</span>'
    if written(d["rel"], lang):
        return f'<li><a{cls} href="{doc_link(root, lang, d)}"{extra}>{inner}</a>{li_extra}</li>'
    pc = "pend nonum" if not n else "pend"
    return f'<li><span class="{pc}">{inner}</span></li>'


def docnav_html(rel: str, toc=None) -> str:
    lang, root, b = lang_of(rel), root_of(rel), base_rel(rel)
    t = L[lang]
    key = prog_of(rel)
    out = [
        '<div class="doc-search">' + ICON["search"]
        + f'<input type="search" placeholder="{t["search"]}  /" aria-label="{t["search"]}" autocomplete="off">'
        + '<div class="results" role="listbox"></div></div>',
        progswitch_html(rel),
        f'<nav class="doc-nav" aria-label="{t["docs"]}">',
    ]
    if key in DOC_PROGS:
        pr = PROGS[key]
        home = localized(f"docs/{key}/index.html", lang)
        hc = ' aria-current="page"' if b == f"docs/{key}/index.html" else ""
        if written(f"docs/{key}/index.html", lang):
            out.append(f'<a class="home" href="{root}{home}"{hc}>{prog_mark(key, root, 22)} {pr["name"]}</a>')
        else:
            out.append(f'<span class="home">{prog_mark(key, root, 22)} {pr["name"]}</span>')
        out.append(prog_links(key, rel))
        for g in pr["docs"]:
            if not g["pages"]:
                continue
            out.append(f'<details open><summary>{gtitle(g, lang)}</summary><ul>')
            for p in g["pages"]:
                d = DOC_BY_REL[f"docs/{key}/{g['dir']}/{p['slug']}.html"]
                if d["rel"] == b:
                    subs = ""
                    h2 = [x for x in (toc or []) if x[0] == "h2"]
                    if h2:
                        subs = ('<ol class="subs">' + "".join(
                            f'<li><a href="#{i}">{nspan(n)}<span>{htmlmod.escape(x)}</span></a></li>'
                            for _, i, x, n in h2) + "</ol>")
                    out.append(doc_item(root, lang, d, ' aria-current="page"', subs))
                else:
                    out.append(doc_item(root, lang, d))
            out.append("</ul></details>")
    else:
        out.append(f'<a class="home" href="{root}{localized("docs/index.html", lang)}">{ICON["book"]} {t["docs_home"]}</a>')
    out.append("</nav>")
    return "\n".join(out)


def docindex_head_html(rel: str) -> str:
    """Cabecera de la portada de un manual que usa la maqueta de página (docs/<prog>/index.html):
    la ruta, el h1 y «Describes …», como en dochead_html."""
    lang, root, b = lang_of(rel), root_of(rel), base_rel(rel)
    key = b.split("/")[1]
    pr, t = PROGS[key], L[lang]
    vattr = "" if key == "slip2d" else f'="{key}"'
    dv = pr.get("docs_version")
    vspan = (f'<span data-vdoc="{key}">{dv}</span> · {t["devel"]}' if dv and dv != pr.get("version")
             else f'<span data-v{vattr}>{pr.get("version", "")}</span>')
    h1 = (f'{pr["name"]} <em>documentation</em>' if lang == "en" else f'Documentación de <em>{pr["name"]}</em>')
    return (
        f'<nav class="crumbs label" aria-label="{t["crumbs"]}"><a href="{root}{localized("docs/index.html", lang)}">{t["docs"]}</a>'
        f'<span aria-hidden="true">/</span><span>{pr["name"]}</span></nav>\n'
        f'<h1>{h1}</h1>\n'
        f'<div class="meta label"><span>{t["describes"]} {pr["name"]} {vspan}</span>{prog_links(key, rel, "meta-links")}</div>'
    )


def doc_version(key: str) -> str:
    pr = PROGS.get(key, {})
    return pr.get("docs_version") or pr.get("version", "")


def dochead_html(rel: str) -> str:
    lang, root, b = lang_of(rel), root_of(rel), base_rel(rel)
    d, t = DOC_BY_REL[b], L[lang]
    g, key = d["group"], d["prog"]
    pr = PROGS[key]
    vattr = "" if key == "slip2d" else f'="{key}"'
    dv = pr.get("docs_version")
    vspan = (f'<span data-vdoc="{key}">{dv}</span> · {t["devel"]}' if dv and dv != pr.get("version")
             else f'<span data-v{vattr}>{pr.get("version", "")}</span>')
    return (
        f'<button class="doc-side-toggle" type="button" aria-controls="doc-side" aria-expanded="false">{ICON["list"]} {t["contents"]}</button>\n'
        f'<nav class="crumbs label" aria-label="{t["crumbs"]}"><a href="{root}{localized("docs/index.html", lang)}">{t["docs"]}</a>'
        + (f'<span aria-hidden="true">/</span><a href="{root}{localized(f"docs/{key}/index.html", lang)}">{pr["name"]}</a>'
           if written(f"docs/{key}/index.html", lang) else f'<span aria-hidden="true">/</span><span>{pr["name"]}</span>')
        + f'<span aria-hidden="true">/</span><span>{gtitle(g, lang)}</span></nav>\n'
        f'<div class="chapter label">{d["n"] or g[lang]}</div>\n'
        f'<h1>{d[lang]}</h1>\n'
        f'<div class="meta label"><span>{t["describes"]} {pr["name"]} {vspan}</span>{prog_links(key, rel, "meta-links")}</div>'
    )


def docfoot_html(rel: str) -> str:
    lang, root, b = lang_of(rel), root_of(rel), base_rel(rel)
    t = L[lang]
    key = DOC_BY_REL[b]["prog"]
    pages = [d for d in DOC_PAGES if d["prog"] == key and (d["rel"] == b or written(d["rel"], lang))]
    i = next(k for k, d in enumerate(pages) if d["rel"] == b)
    parts = [f'<nav class="doc-pager" aria-label="{t["pager"]}">']
    if i > 0:
        p = pages[i - 1]
        pn = f' · {p["n"]}' if p["n"] else ""
        parts.append(f'<a class="prev" href="{doc_link(root, lang, p)}"><span class="label">← {t["prev"]}{pn}</span><b>{p[lang]}</b></a>')
    if i < len(pages) - 1:
        n = pages[i + 1]
        nn = f'{n["n"]} · ' if n["n"] else ""
        parts.append(f'<a class="next" href="{doc_link(root, lang, n)}"><span class="label">{nn}{t["next"]} →</span><b>{n[lang]}</b></a>')
    parts.append("</nav>")
    parts.append(
        f'<div class="doc-edit label"><a href="{CFG["repo_web"]}/blob/main/{rel}" target="_blank" rel="noopener">{t["edit"]} ↗</a>'
        f'<a href="{PROGS[key].get("repo", CFG["repo_program"])}/issues" target="_blank" rel="noopener">{t["issue"]} ↗</a></div>'
    )
    return "\n".join(parts)


def docgroups_html(rel: str) -> str:
    lang, root = lang_of(rel), root_of(rel)
    t = L[lang]
    key = prog_of(rel) or "slip2d"
    out = ['<div class="groups">']
    for g in PROGS[key]["docs"]:
        out.append(f'<section class="group" id="g-{g["dir"]}"><h3>{nspan(g["n"])}{g[lang]}</h3>')
        out.append(f'<p>{g.get("d_" + lang, "")}</p>')
        if not g["pages"]:
            out.append(f'<p class="empty">{t["empty"]}</p></section>')
            continue
        out.append("<ul>")
        for p in g["pages"]:
            out.append(doc_item(root, lang, DOC_BY_REL[f"docs/{key}/{g['dir']}/{p['slug']}.html"]))
        out.append("</ul></section>")
    out.append("</div>")
    return "\n".join(out)


PORTAL = {
    "en": {"available": "Available", "dev": "In development", "planned": "Planned", "open": "Open the manual",
           "soon_d": "Its documentation will be written as the program is published.",
           "d": {"slip2d": "2D slope stability by limit equilibrium.", "data": "Strength properties of rocks and soils.",
                 "suprablock": "Planar, wedge and toppling failure in rock slopes.",
                 "infrablock": "Wedges around underground excavations.",
                 "fem2d": "2D finite elements: stress, deformation and tunnels."}},
    "es": {"available": "Disponible", "dev": "En desarrollo", "planned": "Planificado", "open": "Abrir el manual",
           "soon_d": "Su documentación se escribirá cuando se publique el programa.",
           "d": {"slip2d": "Estabilidad de taludes 2D por equilibrio límite.", "data": "Propiedades resistentes de rocas y suelos.",
                 "suprablock": "Rotura plana, en cuña y por vuelco en taludes de roca.",
                 "infrablock": "Cuñas alrededor de excavaciones subterráneas.",
                 "fem2d": "Elementos finitos 2D: tensión, deformación y túneles."}},
}


def docportal_html(rel: str) -> str:
    """Portal de la documentación: una ficha por programa con sus capítulos."""
    lang, root = lang_of(rel), root_of(rel)
    P = PORTAL[lang]
    out = ['<div class="doc-portal">']
    for k, pr in PROGS.items():
        if pr["status"] == "planned":
            continue
        has = doc_live(k, lang)
        st = {"available": f'<span class="tag live">{P["available"]}</span>', "dev": f'<span class="tag dev">{P["dev"]}</span>'}[pr["status"]]
        ver = f'<span class="label">{pr["version"]}</span>' if pr.get("version") else ""
        mark = prog_mark(k, root, 60).replace('class="mk"', 'class="mk lg"').replace("<img ", '<img class="pc-ic" ')
        cls = "pcard" if has else "pcard planned"
        out.append(f'<section class="{cls}" id="{k}"><div class="pc-top">{st}{ver}</div><div class="pc-body">'
                   f'<div class="pc-id">{mark}<div><h3>{pr["name"]}</h3><div class="sub">{P["d"].get(k, "")}</div></div></div>')
        if has:
            out.append('<ul class="chapters">')
            for g in pr["docs"]:
                first = next((p for p in g["pages"] if written(f"docs/{k}/{g['dir']}/{p['slug']}.html", lang)), None)
                inner = f'{nspan(g["n"])}<span>{g[lang]}</span>'
                if first:
                    href = f'{root}{localized(f"docs/{k}/{g["dir"]}/{first["slug"]}.html", lang)}'
                    out.append(f'<li><a href="{href}">{inner}</a></li>')
                else:
                    out.append(f'<li><span class="pend">{inner}</span></li>')
            out.append(f'</ul><p class="mt-m"><a class="btn sm primary" href="{root}{localized(f"docs/{k}/index.html", lang)}">{P["open"]} <span class="arrow">→</span></a></p>')
        else:
            out.append(f'<p class="desc">{P["soon_d"]}</p>')
        out.append(f'<p class="mt-s">{prog_links(k, rel)}</p>')
        out.append("</div></section>")
    out.append("</div>")
    return "\n".join(out)


ARTICLE_RE = re.compile(r'(<article class="doc[^"]*"[^>]*>)(.*?)(</article>)', re.S)


def number_article(body: str, num: str, lang: str):
    """Numera h2, ecuaciones, figuras y tablas. Devuelve (html, etiquetas, índice)."""
    labels: dict[str, tuple[str, str]] = {}
    toc: list[tuple[str, str, str]] = []
    t = L[lang]
    counters = {"sec": 0, "eq": 0, "fig": 0, "tbl": 0}
    pre = f"{num}." if num else ""  # los tutoriales no llevan número de capítulo

    def heading(m):
        level, attrs, inner = m.group(1), m.group(2), m.group(3)
        inner = re.sub(r'<span class="secnum">.*?</span>\s*', "", inner, flags=re.S)
        inner = re.sub(r'\s*<a class="anchor"[^>]*>.*?</a>', "", inner, flags=re.S).strip()
        wrapped = re.fullmatch(r'<span class="ht">(.*)</span>', inner, flags=re.S)
        if wrapped:
            inner = wrapped.group(1).strip()
        hid = attr("<x" + attrs + ">", "id")
        if not hid:
            hid = slugify(inner)
            attrs += f' id="{hid}"'
        text = strip_tags(inner)
        num_html = ""
        if level == "2":
            counters["sec"] += 1
            sn = f"{pre}{counters['sec']}"
            labels[hid] = ("sec", sn)
            toc.append(("h2", hid, text, sn))
            num_html = f'<span class="secnum">{sn}</span>'
        else:
            toc.append(("h3", hid, text, ""))
        anchor = f'<a class="anchor" href="#{hid}" aria-label="{t["anchor"]}">#</a>'
        return f'<h{level}{attrs}>{num_html}<span class="ht">{inner}</span>{anchor}</h{level}>'

    body = re.sub(r"<h([23])((?:\s[^>]*)?)>(.*?)</h\1>", heading, body, flags=re.S)

    def classes(tag: str) -> set[str]:
        return set((attr(tag, "class") or "").split())

    def eq(m):
        tag = m.group(0)
        if "eq" not in classes(tag):
            return tag
        counters["eq"] += 1
        n = f"{pre}{counters['eq']}"
        eid = attr(tag, "id")
        if eid:
            labels[eid] = ("eq", n)
        return set_attr(tag, "data-n", n)

    body = re.sub(r"<div\b[^>]*>", eq, body)

    def fig(m):
        whole = m.group(0)
        open_tag = whole.split(">", 1)[0] + ">"
        cls = classes(open_tag)
        if not cls & {"fig", "tbl"}:
            return whole
        kind = "tbl" if "tbl" in cls else "fig"
        counters[kind] += 1
        n = f"{pre}{counters[kind]}"
        fid = attr(open_tag, "id")
        if fid:
            labels[fid] = (kind, n)
        word = t[kind]

        def cap(cm):
            inner = re.sub(r'<span class="fignum">.*?</span>\s*', "", cm.group(2), flags=re.S)
            return f'{cm.group(1)}<span class="fignum">{word} {n}</span> {inner.strip()}</figcaption>'

        return re.sub(r"(<figcaption[^>]*>)(.*?)</figcaption>", cap, whole, count=1, flags=re.S)

    body = re.sub(r"<figure\b[^>]*>.*?</figure>", fig, body, flags=re.S)
    return body, labels, toc


CITED_RE = re.compile(r'<footer class="ic-foot"><a href="(https://github\.com/[^"]+)"')
BLOB_RE = re.compile(r"https://github\.com/[^/]+/([^/]+)/blob/([^/]+)/([^#]+)(?:#L(\d+)(?:-L(\d+))?)?")


def cited_html(lang: str, body: str) -> str:
    """«Code cited on this page»: los enlaces fijados de las cajas .impl-code del artículo."""
    t = L[lang]
    items, seen = [], set()
    for url in CITED_RE.findall(body):
        m = BLOB_RE.match(url)
        if not m or url in seen:
            continue
        seen.add(url)
        repo, ref, path, a, b = m.groups()
        if re.fullmatch(r"[0-9a-f]{40}", ref):
            ref = ref[:7]  # como en las .impl-code: entero no cabe en la columna; el enlace lo conserva
        parts = path.split("/")
        short = "/".join(parts[1:]) if len(parts) > 2 else path
        lines = f'{t["lines"]} {a}–{b}' if b else (f'{t["lines"][:-1]} {a}' if a else "")
        meta = " · ".join(x for x in (lines, f'{repo.replace("-", " ")} {ref}') if x)
        items.append(f'<li><a href="{url}" target="_blank" rel="noopener">{short}</a><small>{meta}</small></li>')
    if not items:
        return ""
    return f'<div class="cited"><span class="label">{t["cited"]}</span><ul>' + "".join(items) + "</ul></div>"


def pagetoc_html(rel: str, toc, body: str = "") -> str:
    t = L[lang_of(rel)]
    items = "".join(f'<li class="{lv}"><a href="#{i}">{htmlmod.escape(f"{n} {x}".strip())}</a></li>' for lv, i, x, n in toc)
    return (f'<span class="label">{t["on_page"]}</span><ul>{items}</ul>' + cited_html(lang_of(rel), body)
            + f'<button class="print" type="button">{ICON["print"]} {t["print"]}</button>')


def fill_xrefs(rel: str, text: str, all_labels: dict) -> tuple[str, list[str]]:
    lang = lang_of(rel)
    t = L[lang]
    problems = []

    def rep(m):
        tag, inner = m.group(1), m.group(2)
        if attr(tag, "data-keep") is not None:
            return m.group(0)
        href = attr(tag, "href") or ""
        path, _, frag = href.partition("#")
        target = rel if not path else posixpath.normpath(posixpath.join(posixpath.dirname(rel), path))
        lab = None
        if frag:
            lab = all_labels.get(target, {}).get(frag)
        elif base_rel(target) in DOC_BY_REL:
            dp = DOC_BY_REL[base_rel(target)]
            lab = ("page", dp["n"]) if dp["n"] else ("title", dp[lang])
        if not lab:
            problems.append(f"{rel}: referencia cruzada sin destino numerado: {href}")
            return m.group(0)
        kind, n = lab
        label = {"eq": f"{t['eq']} ({n})", "fig": f"{t['fig']} {n}", "tbl": f"{t['tbl']} {n}",
                 "sec": f"{t['sec']} {n}", "page": f"{t['sec']} {n}", "title": n}[kind]
        return f"{tag}{label}</a>"

    text = re.sub(r'(<a class="xref"[^>]*>)(.*?)</a>', rep, text, flags=re.S)
    return text, problems


# ---------------------------------------------------------------------------
# índice de búsqueda y sitemap


def search_entries(rel: str, text: str) -> list[dict]:
    b = base_rel(rel)
    lang = lang_of(rel)
    if b in DOC_BY_REL:
        d = DOC_BY_REL[b]
        page_title = f'{PROGS[d["prog"]]["name"].replace("OGR ", "")} · {d["n"]} {d[lang]}'.replace(" ·  ", " · ")
    else:
        page_title = re.sub(r"\s*[—|-]\s*OpenGeoRock.*$", "", title_of(text)).strip() or title_of(text)
    m = ARTICLE_RE.search(text) or re.search(r"(<main[^>]*>)(.*?)(</main>)", text, re.S)
    body = m.group(2) if m else ""
    out = []
    chunks = re.split(r"(?=<h2[\s>])", body)
    intro = strip_tags(chunks[0])[:420] if chunks else ""
    out.append({"t": page_title, "u": rel, "x": intro or desc_of(text)})
    for ch in chunks[1:]:
        hm = re.match(r"<h2([^>]*)>(.*?)</h2>", ch, re.S)
        if not hm:
            continue
        hid = attr("<x" + hm.group(1) + ">", "id")
        htext = strip_tags(re.sub(r'<span class="secnum">.*?</span>|<a class="anchor".*?</a>', "", hm.group(2), flags=re.S))
        out.append({"t": page_title, "h": htext, "u": rel + (f"#{hid}" if hid else ""), "x": strip_tags(ch[hm.end():])[:360]})
    return out


def write_sitemap(pages: list[str], skip: set[str]):
    rows = ['<?xml version="1.0" encoding="UTF-8"?>',
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for rel in pages:
        if base_rel(rel) == "404.html" or rel in skip:
            continue
        b = base_rel(rel)
        rows.append(f"  <url><loc>{BASE}{pretty(rel)}</loc>"
                    + "".join(f'<xhtml:link rel="alternate" hreflang="{lg}" href="{BASE}{pretty(localized(b, lg))}"/>'
                              for lg in ("en", "es") if has_lang(b, lg))
                    + "</url>")
    rows.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(rows) + "\n", encoding="utf-8")


# ---------------------------------------------------------------------------
# comprobaciones


class Collector(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links: list[tuple[str, str]] = []
        self.ids: set[str] = set()
        self.imgs_no_alt: list[str] = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a and a["id"]:
            self.ids.add(a["id"])
        if tag == "a" and a.get("name"):
            self.ids.add(a["name"])
        for key in ("href", "src"):
            if key in a and a[key] is not None and tag in ("a", "link", "script", "img", "source", "iframe"):
                self.links.append((tag, a[key]))
        if tag == "img" and "alt" not in a:
            self.imgs_no_alt.append(a.get("src", "?"))


def check(pages: list[str]) -> int:
    errors, warns = [], []
    parsed = {}
    for rel in pages:
        c = Collector()
        txt = (ROOT / rel).read_text(encoding="utf-8")
        c.feed(txt)
        parsed[rel] = (c, txt)
    for rel, (c, txt) in parsed.items():
        for src in c.imgs_no_alt:
            errors.append(f"{rel}: <img> sin alt ({src})")
        if re.search(r"\{\{\w+\}\}", txt):
            errors.append(f"{rel}: marcador {{...}} sin rellenar")
        if re.search(r'data-tex="[^"]*"[^>]*>(?!<!--k-->)', txt):
            warns.append(f"{rel}: hay ecuaciones sin renderizar (node tools/render_math.cjs)")
        for tag, link in c.links:
            if re.match(r"^(https?:|mailto:|tel:|javascript:|data:)", link) or link == "":
                continue
            path, _, frag = link.partition("#")
            path = path.partition("?")[0]  # ?v=2 en los favicons: la consulta no es parte del archivo
            if not path:
                target = rel
            elif path.startswith("/"):
                target = posixpath.normpath(path.lstrip("/")) if path.strip("/") else "index.html"
                if path.endswith("/") and path.strip("/"):
                    target = posixpath.join(target, "index.html")
                if not (ROOT / target).exists():
                    errors.append(f"{rel}: enlace roto: {link}")
                    continue
            else:
                target = posixpath.normpath(posixpath.join(posixpath.dirname(rel), path))
                if path.endswith("/"):
                    target = posixpath.join(target, "index.html")
                if target.startswith(".."):
                    errors.append(f"{rel}: enlace fuera del sitio: {link}")
                    continue
                if not (ROOT / target).exists():
                    errors.append(f"{rel}: enlace roto: {link}")
                    continue
            if frag and target.endswith(".html"):
                if target in parsed and frag not in parsed[target][0].ids:
                    errors.append(f"{rel}: ancla inexistente: {link}")
    en = {p for p in pages if lang_of(p) == "en" and p != "404.html"}
    es = {base_rel(p) for p in pages if lang_of(p) == "es" and base_rel(p) != "404.html"}
    for p in sorted(en - es):
        warns.append(f"falta la versión ES de {p}")
    for p in sorted(es - en):
        warns.append(f"falta la versión EN de es/{p}")
    pend: dict[tuple[str, str], int] = {}
    for d in DOC_PAGES:
        for lang in ("en", "es"):
            if localized(d["rel"], lang) not in parsed:
                pend[(d["prog"], lang)] = pend.get((d["prog"], lang), 0) + 1
    for (k, lang), n in sorted(pend.items()):
        warns.append(f"manual de {k} ({lang}): {n} páginas del árbol aún sin escribir (salen sin enlace)")
    for img in (ROOT / "assets").rglob("*"):
        if img.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp", ".gif") and img.stat().st_size > IMG_BUDGET:
            warns.append(f"imagen de más de 300 KB: {img.relative_to(ROOT).as_posix()} ({img.stat().st_size // 1024} KB)")
    for k, pr in PROGS.items():
        rl = pr.get("release")
        if rl and not (pr.get("date") and all(a.get("bytes") and a.get("sha256") for a in rl["assets"])):
            warns.append(f"{k} {pr['version']}: faltan la fecha, los tamaños o las sumas SHA-256 en site.json; "
                         "no publicar hasta tenerlos")
    for w in warns:
        print("AVISO ", w)
    for e in errors:
        print("ERROR ", e)
    print(f"\n{len(pages)} páginas · {len(errors)} errores · {len(warns)} avisos")
    return 1 if errors else 0


# ---------------------------------------------------------------------------


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="comprobar enlaces, paridad e imágenes")
    ap.add_argument("--only", nargs="+", metavar="PÁGINA",
                    help="escribir solo estas páginas (rutas relativas al repo); no regenera índice ni sitemap. "
                         "Para trabajar en paralelo sin pisar páginas ajenas")
    a = ap.parse_args()
    only = {Path(p).resolve().relative_to(ROOT).as_posix() if Path(p).is_absolute() else Path(p).as_posix()
            for p in (a.only or [])}

    pages = all_pages()
    texts: dict[str, str] = {}
    all_labels: dict[str, dict] = {}
    tocs: dict[str, list] = {}
    redirects: set[str] = set()
    for rel in pages:
        text = (ROOT / rel).read_text(encoding="utf-8")
        if is_redirect(text):
            redirects.add(rel)
            continue
        lang, root = lang_of(rel), root_of(rel)
        text = re.sub(r"<html[^>]*>", f'<html class="no-js" lang="{lang}" data-root="{root}">', text, count=1)
        text = region(text, "head", head_html(rel, text))
        text = region(text, "header", header_html(rel))
        text = region(text, "footer", footer_html(rel))
        text = re.sub(r"<span data-v>[^<]*</span>", f"<span data-v>{VERSION}</span>", text)
        text = re.sub(r'<span data-v="(\w+)">[^<]*</span>',
                      lambda m: f'<span data-v="{m.group(1)}">{PROGS.get(m.group(1), {}).get("version", "")}</span>', text)
        text = re.sub(r'<span data-vdoc="(\w+)">[^<]*</span>',
                      lambda m: f'<span data-vdoc="{m.group(1)}">{doc_version(m.group(1))}</span>', text)
        for k in PROGS:
            if PROGS[k].get("release") and has_region(text, f"dl:{k}"):
                text = region(text, f"dl:{k}", downloads_html(rel, k))
            if PROGS[k].get("repo") and has_region(text, f"latest:{k}"):
                text = region(text, f"latest:{k}", latest_html(rel, k))
        if has_region(text, "dlmatrix"):
            text = region(text, "dlmatrix", dlmatrix_html(rel))
        if has_region(text, "latestrow"):
            text = region(text, "latestrow", latestrow_html(rel))
        b = base_rel(rel)
        if b in DOC_BY_REL:
            toc = []
            m = ARTICLE_RE.search(text)
            if m:
                body, labels, toc = number_article(m.group(2), DOC_BY_REL[b]["n"], lang)
                text = text[: m.start(2)] + body + text[m.end(2):]
                all_labels[rel] = labels
                tocs[rel] = toc
            text = region(text, "docnav", docnav_html(rel, toc))
            text = region(text, "dochead", dochead_html(rel))
            text = region(text, "docfoot", docfoot_html(rel))
        elif has_region(text, "docnav"):
            text = region(text, "docnav", docnav_html(rel))
            if (has_region(text, "dochead") and re.fullmatch(r"docs/\w+/index\.html", b)
                    and b.split("/")[1] in PROGS):
                text = region(text, "dochead", docindex_head_html(rel))
        if has_region(text, "docportal"):
            text = region(text, "docportal", docportal_html(rel))
        if has_region(text, "docgroups"):
            text = region(text, "docgroups", docgroups_html(rel))
        texts[rel] = text

    problems = []
    index = {"en": [], "es": []}
    for rel, text in texts.items():
        text, probs = fill_xrefs(rel, text, all_labels)
        problems += probs
        if rel in tocs:
            am = ARTICLE_RE.search(text)
            text = region(text, "pagetoc", pagetoc_html(rel, tocs[rel], am.group(2) if am else ""))
        texts[rel] = text
        if base_rel(rel) != "404.html":
            index[lang_of(rel)] += search_entries(rel, text)
        if only and rel not in only:
            continue
        old = (ROOT / rel).read_text(encoding="utf-8")
        if old != text:
            (ROOT / rel).write_text(text, encoding="utf-8")

    if only:
        missing = only - set(texts)
        for m in sorted(missing):
            print("AVISO  --only: no es una página del sitio:", m)
        print(f"escritas solo {len(only - missing)} páginas (sin índice ni sitemap)")
        return check(all_pages()) if a.check else 0
    for lang, entries in index.items():
        js = "window.OGR_SEARCH=" + json.dumps(entries, ensure_ascii=False, separators=(",", ":")) + ";\n"
        (ROOT / "assets" / "js" / f"search-index.{lang}.js").write_text(js, encoding="utf-8")
    write_sitemap(pages, redirects)
    for p in problems:
        print("AVISO ", p)
    print(f"sincronizadas {len(pages)} páginas · versión {VERSION}")
    if a.check:
        return check(all_pages())
    return 0


if __name__ == "__main__":
    sys.exit(main())
