:site_title: The Regular Heptadecagon (17-gon)

.. container:: author-overline

   semantic digital archive • mathematical catalog

=================================
The Regular Heptadecagon (17-gon)
=================================

.. image:: _static/medallion.svg
   :alt: The Regular Heptadecagon (17-gon) Medallion
   :class: repo-medallion-hero

In 1796, nineteen-year-old Carl Friedrich Gauss proved that the regular 17-gon can be built with compass and straightedge—the first new constructible prime-sided polygon discovered since antiquity. Starting solely from :math:`O(0, 0)` and :math:`V_0(1, 0)`, **geometor.heptadecagon** traces three completely different constructive pathways—**H. W. Richmond (1893)**, **Duane W. DeTemple's Carlyle Circles (1991)**, and a **Mohr–Mascheroni pure-compass** construction using zero straight lines—all converging in exact ``SymPy`` arithmetic to the identical 17 vertices in :math:`\mathbb{Q}(\zeta_{17})`.

Catalog & Constructive Pathways
-------------------------------

.. container:: home-book-hero

   .. container:: home-book-thumb

      .. image:: _static/heptadecagon_richmond.svg
         :alt: H. W. Richmond (1893) Regular Heptadecagon Construction
         :target: catalog/index.html

   .. container:: home-book-body

      .. rubric:: Illustrated Book Codex · 5 Chapters · Exact SymPy Coordinates

      **The Regular Heptadecagon (17-gon)** — Walk step by step through Gauss's 4-level :math:`\sqrt{17}` radical tower, Richmond's angle-quartering construction (12 lines, 37 circles), exact vertex tables for all 17 points, and the complete :math:`\{17/m\}` star chord laws.

      .. container:: home-actions

         * :doc:`Read the Codex → <catalog/index>`
         * :doc:`Chapter 1: Gauss's Radical Tower → <catalog/01_radical_tower>`
         * :doc:`Chapter 2: Richmond (1893) → <catalog/02_richmond>`

.. container:: home-book-hero

   .. container:: home-book-thumb

      .. image:: _static/heptadecagon_mascheroni.svg
         :alt: Mohr–Mascheroni Pure-Compass Regular Heptadecagon Construction
         :target: catalog/04_mascheroni.html

   .. container:: home-book-body

      .. rubric:: Carlyle Circles & Pure-Compass Geometry · Zero Straight Lines

      **DeTemple Carlyle & Mohr–Mascheroni Pathways** — Compare Duane DeTemple's four Carlyle circles solving Gauss's period quadratics on the :math:`x`-axis against a strictly collapsible pure-compass construction (0 lines, 83 circles) built from Napoleon's :math:`\sqrt{2}` seed and circle inversion.

      .. container:: home-actions

         * :doc:`Chapter 3: Carlyle Circles → <catalog/03_carlyle>`
         * :doc:`Chapter 4: Mohr–Mascheroni (0 Lines) → <catalog/04_mascheroni>`
         * :doc:`Chapter 5: Star Chords {17/m} → <catalog/05_chord_projections>`

Key Features
------------

.. container:: home-feature-grid

   .. container:: home-feature-card

      **Gauss's Cyclotomic Tower**

      Every coordinate lives in the exact nested quadratic tower :math:`K_8[\sqrt{3}, \sqrt{U}]` over :math:`\mathbb{Q}` with zero floating-point approximation.

   .. container:: home-feature-card

      **Three Convergent Constructions**

      Side-by-side comparison of Richmond (12 lines, 37 circles), DeTemple Carlyle (8 lines, 31 circles), and pure-compass Mascheroni (0 lines, 83 circles).

   .. container:: home-feature-card

      **Verified Star Chords & Exports**

      Certifies all 17 vertex ``Point2D`` coordinates, :math:`\{17/m\}` diagonal lengths, and automated SVG/JSON reports.

Reference & Project
-------------------

.. container:: home-columns

   .. container:: home-col

      .. rubric:: Scholarly Apparatus

      * :doc:`Persons <persons>` — Historical profiles of Carl Friedrich Gauss, H. W. Richmond, Duane W. DeTemple, and Lorenzo Mascheroni
      * :doc:`Bibliography <bibliography>` — *Disquisitiones Arithmeticae*, journal papers, and primary treatises
      * :doc:`Glossary <glossary>` & :doc:`Sources <sources/index>` — Cyclotomic periods, Carlyle circles, and archival sources

   .. container:: home-col

      .. rubric:: About & Developer

      * :doc:`About This Edition <about/index>` — Scope, symbolic methodology, and repository layout
      * :doc:`Using This Edition <usage/index>` & :doc:`Demos <demos/index>` — CLI commands, interactive demos, and :doc:`Python API <modules/index>`
      * :doc:`Research Log <log/index>`, :doc:`Changelog <changelog>` & :doc:`Connect <connect>` — Development notes and community links
