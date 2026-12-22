import pytest
from django.conf import settings
from django.template import Context, Template, TemplateSyntaxError


pytestmark = pytest.mark.skipif(
    "django" not in __import__("sys").modules,
    reason="Django is not installed",
)


if not settings.configured:
    settings.configure(
        INSTALLED_APPS=["django_tabler_icons"],
        TEMPLATES=[
            {
                "BACKEND": "django.template.backends.django.DjangoTemplates",
                "APP_DIRS": True,
            }
        ],
    )


def test_django_template_tag():
    from django import setup

    setup()
    html = Template(
        "{% load django_tabler_icons %}"
        '{% tablericon_outline "home" size=40 class="icon" %}'
    ).render(Context())

    assert 'width="40"' in html
    assert 'height="40"' in html
    assert 'class="icon"' in html


def test_tablericon_tag_defaults_to_outline():
    from django import setup

    setup()
    html = Template(
        "{% load django_tabler_icons %}"
        '{% tablericon "home" size=40 class="icon" %}'
    ).render(Context())
    outline_html = Template(
        "{% load django_tabler_icons %}"
        '{% tablericon_outline "home" size=40 class="icon" %}'
    ).render(Context())

    assert html == outline_html


def test_unknown_icon():
    from django import setup

    setup()
    with pytest.raises(TemplateSyntaxError, match="Unknown Tabler Icons icon"):
        Template(
            "{% load django_tabler_icons %}"
            '{% tablericon_outline "not-a-real-icon" %}'
        ).render(Context())
