"""Sphinx configuration for the fhir.resources documentation."""

from __future__ import annotations

import datetime
import pathlib
import sys

DOCS_DIR = pathlib.Path(__file__).resolve().parent
ROOT_DIR = DOCS_DIR.parent

# Make the package and the local extension importable without installing.
sys.path.insert(0, str(ROOT_DIR))
sys.path.insert(0, str(DOCS_DIR / "_ext"))

import fhir.resources  # noqa: E402

# -- Project information -----------------------------------------------------

project = "fhir.resources"
author = "Md Nazrul Islam"
copyright = f"2019-{datetime.date.today().year}, {author}"
release = fhir.resources.__version__
version = ".".join(release.split(".")[:2])

# -- General configuration ---------------------------------------------------

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.doctest",
    "sphinx.ext.extlinks",
    "sphinx.ext.intersphinx",
    "sphinx.ext.napoleon",
    "sphinx.ext.viewcode",
    "sphinx_copybutton",
    "sphinx_design",
    "fhir_catalogue",
]

templates_path = ["_templates"]
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]
root_doc = "index"
language = "en"
nitpicky = False

# Links that appear over and over in the guide.
extlinks = {
    "issue": ("https://github.com/nazrulworld/fhir.resources/issues/%s", "#%s"),
    "pr": ("https://github.com/nazrulworld/fhir.resources/pull/%s", "PR #%s"),
    "fhir": ("https://hl7.org/fhir/R5/%s", "%s"),
}

intersphinx_mapping = {
    "python": ("https://docs.python.org/3", None),
    "pydantic": ("https://pydantic.dev/docs/validation/latest", None),
}
intersphinx_timeout = 10

autodoc_member_order = "bysource"
autodoc_typehints = "description"
autodoc_default_options = {"show-inheritance": True}

# Doctest: every ``>>>`` example in the guide is executed by
# ``make -C docs doctest`` so the documentation cannot drift from the code.
doctest_global_setup = """
import pathlib
STATIC = pathlib.Path(r"%s") / "tests" / "static"
""" % ROOT_DIR

copybutton_prompt_text = r">>> |\.\.\. |\$ "
copybutton_prompt_is_regexp = True

# -- HTML output -------------------------------------------------------------

html_theme = "furo"
html_title = f"fhir.resources {release}"
html_short_title = "fhir.resources"
html_static_path = ["_static"]
html_css_files = ["custom.css"]
html_logo = "_static/logo.svg"
html_favicon = "_static/logo.svg"
html_baseurl = "https://nazrulworld.github.io/fhir.resources/"
html_show_sourcelink = False
html_theme_options = {
    "source_repository": "https://github.com/nazrulworld/fhir.resources/",
    "source_branch": "main",
    "source_directory": "docs/",
    "navigation_with_keys": True,
    "light_css_variables": {
        "color-brand-primary": "#c2410c",
        "color-brand-content": "#b45309",
    },
    "dark_css_variables": {
        "color-brand-primary": "#fb923c",
        "color-brand-content": "#fbbf24",
    },
    "footer_icons": [
        {
            "name": "GitHub",
            "url": "https://github.com/nazrulworld/fhir.resources",
            "html": (
                '<svg stroke="currentColor" fill="currentColor" stroke-width="0" '
                'viewBox="0 0 16 16"><path fill-rule="evenodd" d="M8 0C3.58 0 0 '
                "3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 "
                "0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94"
                "-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 "
                "1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 "
                "0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82."
                "64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 "
                "2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 "
                "3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 "
                '.21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"></path>'
                "</svg>"
            ),
            "class": "",
        },
        {
            "name": "PyPI",
            "url": "https://pypi.org/project/fhir.resources/",
            "html": "PyPI",
            "class": "",
        },
    ],
}
