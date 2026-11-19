:type: catalog
:order: 3
:nav_title: 3. Duane W. DeTemple (1991) — Carlyle Circles
:layout: book

=====================================================
Method 2: Duane W. DeTemple (1991) — Carlyle Circles
=====================================================

.. image:: /_static/heptadecagon_carlyle.svg
   :align: center
   :width: 100%
   :alt: Duane W. DeTemple (1991) 4-Carlyle-Circle Heptadecagon Construction

Implemented in :func:`geometor.heptadecagon.construct_carlyle_heptadecagon`
(``8`` lines, ``31`` circles, ``48`` points). A **Carlyle circle** for
:math:`x^2 - sx + p = 0` is the circle on diameter from :math:`(0, 1)` to :math:`(s, p)`—centered
at :math:`\left(\tfrac{s}{2},\, \tfrac{1+p}{2}\right)` through :math:`A(0, 1)`—whose
:math:`x`-intercepts are the exact roots of the quadratic.

Four Circles Solving Gauss's Period Chain
-----------------------------------------

Whenever :math:`p = -1`, the Carlyle center lies directly on the :math:`x`-axis at
:math:`\left(\tfrac{s}{2}, 0\right)`. Four circles :math:`C_1, C_2, C_3, C_4` all passing through
:math:`A(0, 1)` materialize Gauss's 8-, 4-, and 2-periods directly on :math:`OV_0`, landing first
on the **Quadratic Residue** vertices :math:`V_1, V_{16}` and :math:`V_4, V_{13}`:

.. list-table::
   :header-rows: 1
   :widths: 8 42 32 18

   * - ID
     - Carlyle Circle / Quadratic Solved
     - Exact Coordinates :math:`(x, y)`
     - Float :math:`(x, y)`
   * - ``M1``
     - Center of :math:`C_1` for :math:`u^2 + \tfrac{1}{2}u - 1 = 0`
     - :math:`\left(-\tfrac{1}{4},\; 0\right)`
     - ``(-0.250, +0.000)``
   * - ``H1``
     - :math:`C_1 = (M_1, A) \cap x\text{-axis} \to u_1 = \tfrac{\eta_1}{2}`
     - :math:`\left(\dfrac{-1 + \sqrt{17}}{4},\; 0\right)`
     - ``(+0.781, +0.000)``
   * - ``H2``
     - :math:`C_1 = (M_1, A) \cap x\text{-axis} \to u_2 = \tfrac{\eta_2}{2}`
     - :math:`\left(\dfrac{-1 - \sqrt{17}}{4},\; 0\right)`
     - ``(-1.281, +0.000)``
   * - ``W1``
     - :math:`C_2 = (H_1, A) \cap x\text{-axis}` (:math:`w^2 - 2u_1 w - 1 = 0`)
     - :math:`\left(\dfrac{-1 + \sqrt{17} + A_-}{4},\; 0\right)`
     - ``(+2.049, +0.000)``
   * - ``W2``
     - :math:`C_2 = (H_1, A) \cap x\text{-axis}`
     - :math:`\left(\dfrac{-1 + \sqrt{17} - A_-}{4},\; 0\right)`
     - ``(-0.488, +0.000)``
   * - ``W3``
     - :math:`C_3 = (H_2, A) \cap x\text{-axis}` (:math:`w^2 - 2u_2 w - 1 = 0`)
     - :math:`\left(\dfrac{-1 - \sqrt{17} + A_+}{4},\; 0\right)`
     - ``(+0.344, +0.000)``
   * - ``W4``
     - :math:`C_3 = (H_2, A) \cap x\text{-axis}`
     - :math:`\left(\dfrac{-1 - \sqrt{17} - A_+}{4},\; 0\right)`
     - ``(-2.906, +0.000)``
   * - ``M4``
     - Center :math:`\left(\tfrac{w_1}{2}, \tfrac{1 + w_3}{2}\right)` of :math:`C_4` for :math:`z^2 - w_1 z + w_3 = 0`
     - :math:`\left(\dfrac{-1 + \sqrt{17} + A_-}{8},\; \dfrac{3 - \sqrt{17} + A_+}{8}\right)`
     - ``(+1.025, +0.672)``
   * - ``Z1``
     - :math:`C_4 = (M_4, A) \cap x\text{-axis} \to 2\cos\tfrac{2\pi}{17} = 2V_1.x`
     - :math:`\left(\dfrac{-1 + \sqrt{17} + A_- + 2R_1}{8},\; 0\right)`
     - ``(+1.865, +0.000)``
   * - ``Z4``
     - :math:`C_4 = (M_4, A) \cap x\text{-axis} \to 2\cos\tfrac{8\pi}{17} = 2V_4.x`
     - :math:`\left(\dfrac{-1 + \sqrt{17} + A_- - 2R_1}{8},\; 0\right)`
     - ``(+0.185, +0.000)``
