GEOMETOR • heptadecagon
=======================

.. image:: docsrc/_static/logo.png
   :alt: GEOMETOR • heptadecagon Medallion
   :target: https://geometor.github.io/heptadecagon/
   :width: 180px
   :align: center

**Visit the Online Catalog:** https://geometor.github.io/heptadecagon/

.. image:: docsrc/_static/heptadecagon_richmond.svg
   :alt: GEOMETOR • Regular Heptadecagon (17-gon)
   :target: https://geometor.github.io/heptadecagon/catalog/
   :align: center
   :width: 640px

**Three exact symbolic constructions (H. W. Richmond 1893, Duane W. DeTemple Carlyle 1991, and Mohr–Mascheroni pure compass) converging to the identical 17 vertices in** :math:`\mathbb{Q}(\zeta_{17})`.

Mission
-------

``geometor/heptadecagon`` is part of the `GEOMETOR Digital Library <https://geometor.com>`_. Starting solely from :math:`O(0, 0)` and :math:`V_0(1, 0)`, it constructs the regular heptadecagon (:math:`17`-gon) in exact ``SymPy`` cyclotomic arithmetic over Gauss's 4-level :math:`\sqrt{17}` radical tower :math:`K_8[\sqrt{3}, \sqrt{U}]`:

- **H. W. Richmond (1893)** — Compass-and-straightedge angle-quartering construction (``12`` lines, ``37`` circles, ``61`` points), landing first on Quadratic Non-Residue vertices :math:`V_3, V_{14}` and :math:`V_5, V_{12}`.
- **Duane W. DeTemple (1991)** — Four Carlyle circles through :math:`A(0, 1)` solving Gauss's 8-, 4-, and 2-period quadratics (``8`` lines, ``31`` circles, ``48`` points), landing first on Quadratic Residue vertices :math:`V_1, V_{16}` and :math:`V_4, V_{13}`.
- **Mohr–Mascheroni Pure Compass** — Strictly collapsible circles (**``0`` lines**, ``83`` circles, ``73`` points) using Napoleon's :math:`\sqrt{2}` seed, circle inversion in :math:`C_{\sqrt{3}}`, and symmetric Carlyle circle pairs.

Catalog & Interactive Docs
--------------------------

- `The Regular Heptadecagon (17-gon) <https://geometor.github.io/heptadecagon/catalog/>`_ — Illustrated 4-chapter Book Codex (``docsrc/catalog/``) with vector diagrams, milestone tables, all 17 exact vertex coordinates, and :math:`\{17/m\}` star chords.

Repository Contents
-------------------

- ``src/geometor/heptadecagon/`` — Exact ``SymPy`` symbolic constructions (``richmond.py``, ``carlyle.py``, ``mascheroni.py``), cyclotomic engine (``algebra.py``), and SVG/JSON reporter (``report.py``).
- ``docsrc/`` — Illustrated Book Codex RST chapters and theme-adaptive SVGs compiled by `PHOTON publish <https://github.com/photon-platform/publish>`_.
- ``tests/`` — Symbolic identity, Gauss period, chord-law, and JSON round-trip verification suite.

Local Build & Verification
--------------------------

.. code-block:: bash

   publish build
   uv run --no-sync pytest
   ruff check src tests demos

Part of the GEOMETOR Digital Library
------------------------------------

Explore all **Digital Editions** and **Catalogs** at https://geometor.com/books/.
