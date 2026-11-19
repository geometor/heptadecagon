GEOMETOR • heptadecagon
=======================

**Visit the Online Archive:** https://geometor.github.io/heptadecagon/

**Exact symbolic constructions (Richmond 1893, DeTemple Carlyle 1991, Mohr-Mascheroni compass-only) and Gaussian radical tower for p = 17.**

Mission
-------

``geometor/heptadecagon`` is part of the `GEOMETOR Digital Library <https://geometor.com>`_. Grounded in *The Regular Heptadecagon (17-gon)* (phiarchitect), it models mathematical structures as atomic, one-item-per-page symbolic constructions in exact ``SymPy`` algebra linked across 2,400 years of geometric works.


Catalogs in This Repository
---------------------------

- `The Regular Heptadecagon (17-gon) <https://geometor.github.io/heptadecagon/catalog/>`_ — Exact symbolic Catalog inspired by **phiarchitect** (``docsrc/catalog/``).

Repository Contents
-------------------

- ``docsrc/`` — One-item-per-page mathematical catalog RST pages and theme-adaptive SVG diagrams compiled by `PHOTON publish <https://github.com/photon-platform/publish>`_.
- ``resources/`` — ``catalog_manifest.json``, ``concordance.json``, and structured registries (``persons.json``, ``citations.json``, ``glossary.json``).
- ``src/geometor/heptadecagon/`` — Exact ``SymPy`` symbolic catalog generators and algebraic invariant verifiers.


Local Build & Verification
--------------------------

.. code-block:: bash

   publish build
   uv run --no-sync pytest
   ruff check src tests demos

Part of the GEOMETOR Digital Library
------------------------------------

Explore all **Digital Editions** and **Catalogs** at https://geometor.com/books/.

