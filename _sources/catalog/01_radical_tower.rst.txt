:type: catalog
:order: 1
:nav_title: 1. The √17 Radical Tower & 17 Vertices
:layout: book

=========================================
The √17 Radical Tower & All 17 Vertices
=========================================

Because :math:`17 = 2^{2^2} + 1` is a Fermat prime, :math:`\varphi(17) = 16 = 2^4`, so the
cyclotomic field :math:`\mathbb{Q}(\zeta_{17})` decomposes into a 4-step tower of quadratic
extensions:

.. math::

   \mathbb{Q} \;\subset\; \mathbb{Q}(\sqrt{17}) \;\subset\; \mathbb{Q}\!\left(\sqrt{34 - 2\sqrt{17}}\right) \;\subset\; K_8 = \mathbb{Q}\!\left(\cos\tfrac{2\pi}{17}\right) \;\subset\; K_{16} = K_8\!\left(\sin\tfrac{2\pi}{17}\right)

Basis of :math:`K_8`
--------------------

Every :math:`x`-coordinate lives in the 8-dimensional real subfield :math:`K_8`, spanned over
:math:`\mathbb{Q}` by Gauss's 8 nested-radical basis elements
:math:`\{1,\, \sqrt{17},\, A_-,\, A_+,\, R_1,\, R_2,\, R_3,\, R_4\}` implemented in
``geometor.heptadecagon.algebra``:

.. list-table::
   :header-rows: 1
   :widths: 12 10 56 22

   * - Symbol
     - Depth
     - Exact Radical Definition (Pure :math:`\sqrt{17}`)
     - Numeric
   * - :math:`\sqrt{17}`
     - 1
     - :math:`\sqrt{17}`
     - ``+4.1231056256``
   * - :math:`A_-`
     - 2
     - :math:`\sqrt{34 - 2\sqrt{17}}`
     - ``+5.0748190853``
   * - :math:`A_+`
     - 2
     - :math:`\sqrt{34 + 2\sqrt{17}} = \tfrac{1 + \sqrt{17}}{4}\,A_-`
     - ``+6.4997085513``
   * - :math:`R_1`
     - 3
     - :math:`\sqrt{17 + 3\sqrt{17} - A_- - 2A_+}`
     - ``+3.3608154798``
   * - :math:`R_2`
     - 3
     - :math:`\sqrt{17 + 3\sqrt{17} + A_- + 2A_+}`
     - ``+6.8879280676``
   * - :math:`R_3`
     - 3
     - :math:`\sqrt{17 - 3\sqrt{17} + 2A_- - A_+}`
     - ``+2.8776053834``
   * - :math:`R_4`
     - 3
     - :math:`\sqrt{17 - 3\sqrt{17} - 2A_- + A_+}`
     - ``+0.9903299974``

- **Coupled Level-2 Radicals**: :math:`A_- A_+ = 8\sqrt{17}`, so :math:`A_-` and :math:`A_+`
  generate the same quartic field :math:`\mathbb{Q}(A_-)`.
- **Eisenstein Minimal Polynomial at 17**: :math:`t = R_1` satisfies
  :math:`t^8 - 68t^6 + 1088t^4 - 5440t^2 + 4352 = 0`, whose non-leading coefficients are all
  multiples of :math:`17` (:math:`-4\cdot 17,\, +64\cdot 17,\, -320\cdot 17,\, +256\cdot 17`).

Quadratic Residues vs. Non-Residues Mod 17
------------------------------------------

The 16 non-trivial vertices split into two orbits of 8:

- **Quadratic Residues (QR)** :math:`k \in \{1, 2, 4, 8, 9, 13, 15, 16\}`: carry
  :math:`+\sqrt{17}`, :math:`A_-`, and :math:`\{R_1, R_2\}`, summing to
  :math:`\sum_{k \in \text{QR}} x_k = \tfrac{-1 + \sqrt{17}}{2}`.
- **Quadratic Non-Residues (NR)** :math:`k \in \{3, 5, 6, 7, 10, 11, 12, 14\}`: carry
  :math:`-\sqrt{17}`, :math:`A_+`, and :math:`\{R_3, R_4\}`, summing to
  :math:`\sum_{k \in \text{NR}} x_k = \tfrac{-1 - \sqrt{17}}{2}`.

Complete Symbolic Coordinates (:math:`V_0` – :math:`V_{16}`)
------------------------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: 8 10 34 34 14

   * - ID
     - Class
     - Exact :math:`x_k = \cos\frac{2\pi k}{17}`
     - Exact :math:`y_k = \sin\frac{2\pi k}{17}`
     - Numeric
   * - ``V0``
     - ``0``
     - :math:`1`
     - :math:`0`
     - ``(+1.000, +0.000)``
   * - ``V1``
     - **QR**
     - :math:`\tfrac{1}{16}(-1 + \sqrt{17} + A_- + 2R_1)`
     - :math:`+\tfrac{1}{8}\sqrt{34 - 2\sqrt{17} + 2A_- - 4R_2}`
     - ``(+0.932, +0.361)``
   * - ``V2``
     - **QR**
     - :math:`\tfrac{1}{16}(-1 + \sqrt{17} - A_- + 2R_2)`
     - :math:`+\tfrac{1}{8}\sqrt{34 - 2\sqrt{17} - 2A_- + 4R_1}`
     - ``(+0.739, +0.674)``
   * - ``V3``
     - **NR**
     - :math:`\tfrac{1}{16}(-1 - \sqrt{17} + A_+ + 2R_3)`
     - :math:`+\tfrac{1}{8}\sqrt{34 + 2\sqrt{17} + 2A_+ - 4R_4}`
     - ``(+0.446, +0.895)``
   * - ``V4``
     - **QR**
     - :math:`\tfrac{1}{16}(-1 + \sqrt{17} + A_- - 2R_1)`
     - :math:`+\tfrac{1}{8}\sqrt{34 - 2\sqrt{17} + 2A_- + 4R_2}`
     - ``(+0.092, +0.996)``
   * - ``V5``
     - **NR**
     - :math:`\tfrac{1}{16}(-1 - \sqrt{17} + A_+ - 2R_3)`
     - :math:`+\tfrac{1}{8}\sqrt{34 + 2\sqrt{17} + 2A_+ + 4R_4}`
     - ``(-0.274, +0.962)``
   * - ``V6``
     - **NR**
     - :math:`\tfrac{1}{16}(-1 - \sqrt{17} - A_+ + 2R_4)`
     - :math:`+\tfrac{1}{8}\sqrt{34 + 2\sqrt{17} - 2A_+ + 4R_3}`
     - ``(-0.603, +0.798)``
   * - ``V7``
     - **NR**
     - :math:`\tfrac{1}{16}(-1 - \sqrt{17} - A_+ - 2R_4)`
     - :math:`+\tfrac{1}{8}\sqrt{34 + 2\sqrt{17} - 2A_+ - 4R_3}`
     - ``(-0.850, +0.526)``
   * - ``V8``
     - **QR**
     - :math:`\tfrac{1}{16}(-1 + \sqrt{17} - A_- - 2R_2)`
     - :math:`+\tfrac{1}{8}\sqrt{34 - 2\sqrt{17} - 2A_- - 4R_1}`
     - ``(-0.983, +0.184)``
   * - ``V9``
     - **QR**
     - :math:`\tfrac{1}{16}(-1 + \sqrt{17} - A_- - 2R_2)`
     - :math:`-\tfrac{1}{8}\sqrt{34 - 2\sqrt{17} - 2A_- - 4R_1}`
     - ``(-0.983, -0.184)``
   * - ``V10``
     - **NR**
     - :math:`\tfrac{1}{16}(-1 - \sqrt{17} - A_+ - 2R_4)`
     - :math:`-\tfrac{1}{8}\sqrt{34 + 2\sqrt{17} - 2A_+ - 4R_3}`
     - ``(-0.850, -0.526)``
   * - ``V11``
     - **NR**
     - :math:`\tfrac{1}{16}(-1 - \sqrt{17} - A_+ + 2R_4)`
     - :math:`-\tfrac{1}{8}\sqrt{34 + 2\sqrt{17} - 2A_+ + 4R_3}`
     - ``(-0.603, -0.798)``
   * - ``V12``
     - **NR**
     - :math:`\tfrac{1}{16}(-1 - \sqrt{17} + A_+ - 2R_3)`
     - :math:`-\tfrac{1}{8}\sqrt{34 + 2\sqrt{17} + 2A_+ + 4R_4}`
     - ``(-0.274, -0.962)``
   * - ``V13``
     - **QR**
     - :math:`\tfrac{1}{16}(-1 + \sqrt{17} + A_- - 2R_1)`
     - :math:`-\tfrac{1}{8}\sqrt{34 - 2\sqrt{17} + 2A_- + 4R_2}`
     - ``(+0.092, -0.996)``
   * - ``V14``
     - **NR**
     - :math:`\tfrac{1}{16}(-1 - \sqrt{17} + A_+ + 2R_3)`
     - :math:`-\tfrac{1}{8}\sqrt{34 + 2\sqrt{17} + 2A_+ - 4R_4}`
     - ``(+0.446, -0.895)``
   * - ``V15``
     - **QR**
     - :math:`\tfrac{1}{16}(-1 + \sqrt{17} - A_- + 2R_2)`
     - :math:`-\tfrac{1}{8}\sqrt{34 - 2\sqrt{17} - 2A_- + 4R_1}`
     - ``(+0.739, -0.674)``
   * - ``V16``
     - **QR**
     - :math:`\tfrac{1}{16}(-1 + \sqrt{17} + A_- + 2R_1)`
     - :math:`-\tfrac{1}{8}\sqrt{34 - 2\sqrt{17} + 2A_- - 4R_2}`
     - ``(+0.932, -0.361)``

The 8 Star-Heptadecagon Chords :math:`\{17/m\}`
------------------------------------------------

The 8 distinct chord spans :math:`d_m = |V_0 V_m| = 2\sin\tfrac{m\pi}{17}` satisfy
:math:`\sum_{m=1}^{8} d_m^2 = 17` and :math:`\prod_{m=1}^{8} d_m = \sqrt{17}`:

.. list-table::
   :header-rows: 1
   :widths: 10 16 14 42 18

   * - Span :math:`m`
     - Star Figure
     - Vertical Twin
     - Exact Chord Length :math:`d_m = |V_0 V_m|`
     - Numeric
   * - 1
     - :math:`\{17\}` side
     - :math:`2\,y_8`
     - :math:`\tfrac{1}{4}\sqrt{34 - 2\sqrt{17} - 2A_- - 4R_1}`
     - ``0.3674990356``
   * - 2
     - :math:`\{17/2\}` star
     - :math:`2\,y_1`
     - :math:`\tfrac{1}{4}\sqrt{34 - 2\sqrt{17} + 2A_- - 4R_2}`
     - ``0.7224833324``
   * - 3
     - :math:`\{17/3\}` star
     - :math:`2\,y_7`
     - :math:`\tfrac{1}{4}\sqrt{34 + 2\sqrt{17} - 2A_+ - 4R_3}`
     - ``1.0528643258``
   * - 4
     - :math:`\{17/4\}` star
     - :math:`2\,y_2`
     - :math:`\tfrac{1}{4}\sqrt{34 - 2\sqrt{17} - 2A_- + 4R_1}`
     - ``1.3473912873``
   * - 5
     - :math:`\{17/5\}` star
     - :math:`2\,y_6`
     - :math:`\tfrac{1}{4}\sqrt{34 + 2\sqrt{17} - 2A_+ + 4R_3}`
     - ``1.5960344546``
   * - 6
     - :math:`\{17/6\}` star
     - :math:`2\,y_3`
     - :math:`\tfrac{1}{4}\sqrt{34 + 2\sqrt{17} + 2A_+ - 4R_4}`
     - ``1.7903265827``
   * - 7
     - :math:`\{17/7\}` star
     - :math:`2\,y_5`
     - :math:`\tfrac{1}{4}\sqrt{34 + 2\sqrt{17} + 2A_+ + 4R_4}`
     - ``1.9236512863``
   * - 8
     - :math:`\{17/8\}` star
     - :math:`2\,y_4`
     - :math:`\tfrac{1}{4}\sqrt{34 - 2\sqrt{17} + 2A_- + 4R_2}`
     - ``1.9914683526``
