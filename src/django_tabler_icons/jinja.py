from . import render_tablericon


def tablericon_outline(
    name: str,
    *,
    size: int | None = 24,
    **attributes: object,
) -> str:
    return str(render_tablericon(name, style="outline", size=size, **attributes))


def tablericon_filled(
    name: str,
    *,
    size: int | None = 24,
    **attributes: object,
) -> str:
    return str(render_tablericon(name, style="filled", size=size, **attributes))

