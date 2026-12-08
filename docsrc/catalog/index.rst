:navigation: header
:order: 1
:type: book
:nav_title: The Regular Heptadecagon (17-gon)
:breadcrumb_title: The Regular Heptadecagon (17-gon)
:layout: book
:book_title: The Regular Heptadecagon (17-gon)
:book_subtitle: Three Exact Symbolic Constructions & Gauss's √17 Radical Tower
:author: phiarchitect
:year: 2026
:kicker: Illustrated Book Codex · 5 Chapters · Exact SymPy Coordinates
:description: Walk step by step through Gauss's 4-level \sqrt{17} radical tower, Richmond's angle-quartering construction (12 lines, 37 circles), exact vertex tables for all 17 points.
:card_image: _static/heptadecagon_richmond.svg
:excerpt: Three exact symbolic straightedge-and-compass constructions of the regular 17-gon—Gauss, Richmond, and Carlyle—certified in Q(zeta_17) algebra.
:media_style: vector

.. _heptadecagon-catalog:

=================================
The Regular Heptadecagon (17-gon)
=================================

.. rubric:: Three Constructive Pathways to the Same Exact 17 Points in :math:`\mathbb{Q}(\zeta_{17})`

Starting solely from the two given points :math:`O(0, 0)` and :math:`V_0(1, 0)`, this catalog
synthesizes **three completely distinct exact symbolic constructions** in ``geometor.model``:

1. **H. W. Richmond (1893)** — Compass-and-straightedge angle-quartering, landing first on
   **Quadratic Non-Residue** vertices :math:`V_3, V_{14}` and :math:`V_5, V_{12}`.
2. **Duane W. DeTemple (1991)** — Four Carlyle circles through :math:`A(0, 1)` solving
   Gauss's 8-, 4-, and 2-period quadratics directly, landing first on **Quadratic Residue**
   vertices :math:`V_1, V_{16}` and :math:`V_4, V_{13}`.
3. **Mohr–Mascheroni Pure Compass** — Strictly collapsible Euclidean circles (**0 lines**)
   combining Napoleon's :math:`\sqrt{2}` seed, circle inversion in :math:`C_{\sqrt{3}}`, and
   symmetric Carlyle circle pairs to land directly on :math:`V_1, V_{16}`.

All three constructions converge to the **identical 17 exact symbolic** ``Point2D`` **coordinates**
built exclusively out of rational numbers and nested :math:`\sqrt{17}` radicals.

Side-by-Side Comparison
-----------------------

.. list-table::
   :header-rows: 1
   :widths: 22 18 7 8 11 14 20

   * - Method
     - Allowed Tools
     - Lines
     - Circles
     - Points (Primary)
     - First Vertices
     - Core Mechanism
   * - :doc:`02_richmond`
     - Compass + Straightedge
     - ``12``
     - ``37``
     - ``61`` (``29``)
     - ``V3, V14`` & ``V5, V12`` (NR)
     - Quarters :math:`\angle OBV_0 = \arctan(4)`; circle :math:`(C, E)` splits :math:`\cos\tfrac{6\pi}{17}` and :math:`\cos\tfrac{10\pi}{17}`
   * - :doc:`03_carlyle`
     - Compass + Straightedge
     - ``8``
     - ``31``
     - ``48`` (``30``)
     - ``V1, V16`` & ``V4, V13`` (QR)
     - Four Carlyle circles through :math:`A(0, 1)` solve Gauss's period quadratics on the :math:`x`-axis
   * - :doc:`04_mascheroni`
     - **Compass ONLY**
     - **``0``**
     - ``83``
     - ``73`` (``31``)
     - ``V1, V16`` (QR)
     - Napoleon :math:`\sqrt{2}` + :math:`C_{\sqrt{3}}` inversion + symmetric Carlyle pairs + :math:`(P_1, O) \cap C_0`

Chapters
--------

.. collection:: catalog
   :sort: order
