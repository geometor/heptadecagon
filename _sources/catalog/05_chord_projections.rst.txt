:type: catalog
:order: 5
:nav_title: 5. Projected Chords & Golden Ratio Scan
:layout: book

============================================
Projected Chords & Golden Section Scan
============================================

.. image:: /_static/heptadecagon_chords.svg
   :align: center
   :width: 100%
   :alt: Projected 136 Sides and Chords of the Regular 17-gon

Projecting all :math:`\binom{17}{2} = 136` lines through pairs of vertices :math:`(V_i, V_j)`
(**17** boundary sides and **119** diagonals) produces a dense concentric star lattice
implemented in :func:`geometor.heptadecagon.chords.analyze_projected_chords`.

1. Incidence & Galois-Theoretic Proof (0 Exact :math:`\phi`)
-------------------------------------------------------------

- **100 Distinct Points Per Line**: Because :math:`17` is an odd prime, no three diagonals
  concur at any interior or exterior point. Every projected chord line intersects :math:`128`
  non-parallel lines, of which :math:`30` meet at its two endpoints :math:`V_i, V_j`, leaving
  **exactly 100 distinct intersection points** on every one of the 136 lines.
- **0 Exact Golden Sections**: Every intersection coordinate lies in the cyclotomic field
  :math:`\mathbb{Q}(\zeta_{17})`, which is cyclic of degree :math:`16` and therefore contains a
  **unique** quadratic subfield, :math:`\mathbb{Q}(\sqrt{17})`. Since
  :math:`\sqrt{5} \notin \mathbb{Q}(\sqrt{17})`, **zero** exact golden sections
  :math:`\phi = \tfrac{1 + \sqrt{5}}{2}` can exist anywhere in the projected 17-gon.

2. Closest Near-Golden Sections in :math:`K_8`
----------------------------------------------

Although exact :math:`\phi` is forbidden by Galois theory, the dense 100-point chord lattice
produces remarkable **near-golden** collinear triples :math:`(A, B, C)` inside :math:`K_8`:

- **Best Interior Section** (on diagonal :math:`V_0 V_5`, formed by crossing diagonals
  :math:`(V_1, V_7)`, :math:`(V_2, V_7)`, and :math:`(V_4, V_{11})`):

  .. math::

     \frac{|BC|}{|AB|} \;=\; \frac{11 - \sqrt{17} - 2A_- + A_+ + 2R_3 + 4R_4}{8}
     \;\approx\; 1.6179369389 \qquad (\Delta = 9.70 \times 10^{-5})

- **Best Exterior Projected Section** (on projected diagonal :math:`V_0 V_2`, formed by
  crossing diagonals :math:`(V_5, V_{15})`, :math:`(V_4, V_{12})`, and :math:`(V_8, V_{10})`):

  .. math::

     \frac{|BC|}{|AB|} \;=\; \frac{-363 + 123\sqrt{17} - 9A_- + 24A_+ + 82R_1 + 88R_2 - 132R_3 + 112R_4}{536}
     \;\approx\; 1.6180209213 \qquad (\Delta = 1.31 \times 10^{-5})
