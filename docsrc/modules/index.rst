:navigation: footer
:order: 60
:nav_title: Modules

=======
Modules
=======

API summary for ``geometor.heptadecagon``:

- :mod:`geometor.heptadecagon` — Public package interface exporting ``__version__`` and :func:`~geometor.heptadecagon.app.run`.
- :mod:`geometor.heptadecagon.app` — Command-line parser (:func:`~geometor.heptadecagon.app.build_parser`) and entry point (:func:`~geometor.heptadecagon.app.main`).
- :mod:`geometor.heptadecagon.catalog` — Typed catalog manifest descriptor (:class:`~geometor.heptadecagon.catalog.CatalogEntrySpec`), loader (:func:`~geometor.heptadecagon.catalog.load_catalog_manifest`), and exact-algebra guard (:func:`~geometor.heptadecagon.catalog.assert_no_floats`).
