from django_tabler_icons import render_tablericon


def test_render_outline_icon():
    html = str(render_tablericon("a-b-2", style="outline"))

    assert html.startswith("<svg")
    assert 'width="24"' in html
    assert 'height="24"' in html
    assert "<path" in html


def test_render_filled_icon():
    html = str(
        render_tablericon(
            "accessible",
            style="filled",
            size=32,
            **{"class": "icon"},
        )
    )

    assert 'width="32"' in html
    assert 'height="32"' in html
    assert 'class="icon"' in html


def test_size_none_removes_dimensions():
    html = str(render_tablericon("home", size=None))

    assert ' width=' not in html
    assert ' height=' not in html

