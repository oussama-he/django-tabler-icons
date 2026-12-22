from __future__ import annotations

from importlib import resources
from markupsafe import Markup
from zipfile import ZipFile

__version__ = "0.1.0"
TABLER_ICONS_VERSION = "3.61.0"

_archive = resources.files(__package__) / "tabler_icons.zip"


def _normalize_name(name: str) -> str:
    return name.strip().lower().replace("_", "-")


def render_tablericon(
    name: str,
    *,
    style: str = "outline",
    size: int | None = 24,
    **attributes: object,
) -> Markup:
    if style not in {"outline", "filled"}:
        raise ValueError(f"Unknown Tabler Icons style: {style!r}")

    icon_name = _normalize_name(name)
    archive_name = f"{style}/{icon_name}.svg"
    try:
        with ZipFile(str(_archive)) as icons:
            svg = icons.read(archive_name).decode("utf-8")
    except KeyError:
        raise LookupError(
            f"Unknown Tabler Icons icon: {icon_name!r} in style {style!r}"
        ) from None

    normalized_attributes = {
        str(key).replace("_", "-"): value
        for key, value in attributes.items()
    }
    normalized_attributes.pop("size", None)

    if size is not None:
        normalized_attributes["width"] = size
        normalized_attributes["height"] = size

    from xml.etree import ElementTree

    ElementTree.register_namespace("", "http://www.w3.org/2000/svg")
    root = ElementTree.fromstring(svg)
    if size is None:
        root.attrib.pop("width", None)
        root.attrib.pop("height", None)
    for key, value in normalized_attributes.items():
        if value is not True and value is not False and value is not None:
            root.set(key, str(value))
        elif value is True:
            root.set(key, "")

    return Markup(ElementTree.tostring(root, encoding="unicode"))

