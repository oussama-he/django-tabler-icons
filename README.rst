django-tabler-icons
===================

Use `Tabler Icons <https://tabler.io/icons>`__ in Django and Jinja templates.

Requirements
------------

Python 3.9 and later are supported. Django 4.2 and later are supported.

Installation
------------

For Django templates:

.. code-block:: console

   python -m pip install django-tabler-icons

For Jinja templates:

.. code-block:: console

   python -m pip install django-tabler-icons[jinja]

Django usage
------------

Add ``django_tabler_icons`` to ``INSTALLED_APPS`` and load the template library:

.. code-block:: django

   {% load django_tabler_icons %}

Render outline and filled icons with:

.. code-block:: django

   {% tablericon "home" %}
   {% tablericon_outline "home" %}
   {% tablericon_filled "heart" size=32 class="text-danger" aria_hidden="true" %}

``tablericon`` defaults to the outline style, like ``tablericon_outline``.
Set ``size=None`` to omit width and height attributes. Underscores in keyword
attribute names are converted to dashes.

Jinja usage
-----------

Register the icon functions in a Jinja environment:

.. code-block:: python

   from django_tabler_icons.jinja import tablericon_filled, tablericon_outline

   env.globals.update(
       {
           "tablericon_outline": tablericon_outline,
           "tablericon_filled": tablericon_filled,
       }
   )

Then use:

.. code-block:: jinja

   {{ tablericon_outline("home") }}
   {{ tablericon_filled("heart", size=32, class="text-danger") }}
