from __future__ import annotations

from django import template
from django.template import TemplateSyntaxError

from django_tabler_icons import render_tablericon

register = template.Library()


def _icon_tag(style: str):
    def render(parser, token):
        bits = token.split_contents()
        if len(bits) < 2:
            raise TemplateSyntaxError(
                f"{bits[0]} tag requires at least one icon name argument"
            )

        name = parser.compile_filter(bits[1])
        kwargs = {}
        for bit in bits[2:]:
            if "=" not in bit:
                raise TemplateSyntaxError(
                    f"{bits[0]} tag arguments must be keyword arguments"
                )
            key, value = bit.split("=", 1)
            kwargs[key] = parser.compile_filter(value)

        class IconNode(template.Node):
            def render(self, context):
                resolved_name = name.resolve(context)
                resolved_kwargs = {
                    key: value.resolve(context)
                    for key, value in kwargs.items()
                }
                try:
                    return render_tablericon(
                        str(resolved_name),
                        style=style,
                        **resolved_kwargs,
                    )
                except LookupError as error:
                    raise TemplateSyntaxError(str(error)) from error

        return IconNode()

    return render


register.tag("tablericon", _icon_tag("outline"))
register.tag("tablericon_outline", _icon_tag("outline"))
register.tag("tablericon_filled", _icon_tag("filled"))

