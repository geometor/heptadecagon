:date: 26.323-120936
:author: phiarchitect
:type: log
:categories: research, combinatorics
:tags: 17-136-100, chords, polygons, incidence

==============================================================
17 – 136 – 100: Chord-Line Intersection Law for Regular n-Gons
==============================================================

For the regular 17-gon, **17** vertices generate **136** projected chord lines, and every
single line carries **100** distinct intersection points:

- **136** total lines (:math:`\binom{17}{2}`)
- **− 1** self
- **− 7** parallel lines (same slope) :math:`\implies` **128** intersecting lines
- **− 30** lines meeting at the two endpoints :math:`V_i, V_j` (`15` at :math:`V_i` + `15` at :math:`V_j`)
  :math:`\implies` **98** distinct non-vertex intersections
- **+ 2** endpoints (:math:`V_i, V_j`) = **100** distinct points per line.

General Law for Regular Odd :math:`n`-Gons
-------------------------------------------

For any odd regular :math:`n`-gon with no accidental 3-way concurrences (verified for all odd
:math:`n \in \{3, 5, 7, 9, 11, 13, 15, 17\}`), every chord line carries the exact same number
of points:

.. math::

   L(n) = \frac{n(n - 1)}{2}, \qquad
   P_{\text{odd}}(n) = L(n) - 1 - \frac{n - 3}{2} - 2(n - 2) + 2
   = \frac{n^2 - 6n + 13}{2} = \binom{n - 3}{2} + 4

.. list-table::
   :header-rows: 1
   :widths: 15 20 25 40

   * - :math:`n`
     - Lines :math:`L(n)`
     - Points / Line :math:`P(n)`
     - Ratio :math:`P(n) / L(n)`
   * - 3
     - 3
     - **2**
     - ``0.6667``
   * - 5
     - 10
     - **4**
     - ``0.4000``
   * - 7
     - 21
     - **10**
     - ``0.4762``
   * - 9
     - 36
     - **20**
     - ``0.5556``
   * - 11
     - 55
     - **34**
     - ``0.6182``
   * - 13
     - 78
     - **52**
     - ``0.6667``
   * - 15
     - 105
     - **74**
     - ``0.7048``
   * - **17**
     - **136**
     - **100**
     - **``0.7353``**

Even :math:`n`-gons (such as :math:`n = 4, 6, 8`) do **not** have a single constant count per
line: diameters concur at the center and symmetric diagonals concur in multi-line nodes, causing
:math:`P(n)` to vary by chord span (e.g., ``[2, 3]`` for :math:`n=4`, ``[5, 6, 7]`` for
:math:`n=6`, ``[9, 12, 15]`` for :math:`n=8`).
