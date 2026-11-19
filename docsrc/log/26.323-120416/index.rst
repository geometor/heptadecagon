:date: 26.323-120416
:author: phiarchitect
:type: log
:categories: research, divine
:tags: chords, golden-ratio, divine, cyclotomic

======================================================
Projected 136-Chord Lattice & Golden Section Scan Test
======================================================

Projected all :math:`\binom{17}{2} = 136` lines (**17** boundary sides + **119** diagonals)
of the exact regular 17-gon and scanned their intersections for exact and near-golden sections
using :func:`geometor.heptadecagon.chords.analyze_projected_chords` and
:func:`geometor.divine.golden.find_golden_sections_in_points`.

.. image:: /_static/heptadecagon_chords.svg
   :align: center
   :width: 640px
   :alt: Projected 136 Sides and Chords of the Regular 17-gon

Findings
--------

- **100 Distinct Points Per Line**: Because :math:`17` is an odd prime, no three diagonals
  concur at any interior or exterior point. Every projected chord line intersects :math:`128`
  non-parallel lines, with :math:`30` meeting at its two endpoints, leaving **exactly 100
  distinct intersection points** on every line.
- **Exact Golden Sections (:math:`\phi = \frac{1+\sqrt{5}}{2}`): ``0``**:
  ``geometor.divine.golden.find_golden_sections_in_points`` returned ``[]`` across all ``100``
  exact ``Point2D`` intersections on representative line ``(V0, V2)``. Algebraically,
  :math:`\mathbb{Q}(\zeta_{17})` is cyclic of degree 16 with unique quadratic subfield
  :math:`\mathbb{Q}(\sqrt{17})`, so :math:`\sqrt{5} \notin \mathbb{Q}(\zeta_{17})`.
- **Near-Golden Sections in** :math:`K_8`:

  - Across the 8 representative span lines ``(V0, V1)``–``(V0, V8)``, we observed **8 interior**
    and **102 exterior** triples within :math:`\Delta < 2\times 10^{-4}` (**344** total within
    :math:`\Delta < 5\times 10^{-4}`), corresponding by 17-fold rotational symmetry to **136
    interior** and **1,734 exterior** near-golden triples across all 136 lines.
  - **Best Interior** (on :math:`V_0 V_5`):
    :math:`\frac{11 - \sqrt{17} - 2A_- + A_+ + 2R_3 + 4R_4}{8} \approx 1.6179369389`
    (:math:`\Delta = 9.70 \times 10^{-5}`).
  - **Best Exterior** (on :math:`V_0 V_2`):
    :math:`\frac{-363 + 123\sqrt{17} - 9A_- + 24A_+ + 82R_1 + 88R_2 - 132R_3 + 112R_4}{536} \approx 1.6180209213`
    (:math:`\Delta = 1.31 \times 10^{-5}`).

Verification
------------

- ``pytest tests -k test_projected_chords_golden_scan`` passed (``1 passed, 5 deselected in 230.16s``).
- ``ruff check src tests`` passed (``All checks passed!``).
