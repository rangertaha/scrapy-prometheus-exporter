from importlib.metadata import version as _version

project = "scrapy-prometheus-exporter"
author = "rangertaha"
copyright = "2017, rangertaha"
release = _version("scrapy-prometheus-exporter")
version = ".".join(release.split(".")[:2])

extensions = [
    "myst_parser",
    "sphinx.ext.autodoc",
    "sphinx.ext.intersphinx",
    "sphinx.ext.napoleon",
    "sphinx.ext.viewcode",
]

source_suffix = {".md": "markdown", ".rst": "restructuredtext"}
exclude_patterns = ["_build"]
myst_heading_anchors = 3

autodoc_member_order = "bysource"
autodoc_typehints = "description"

intersphinx_mapping = {
    "python": ("https://docs.python.org/3", None),
    "scrapy": ("https://docs.scrapy.org/en/latest", None),
}

html_theme = "furo"
html_title = f"{project} {release}"
