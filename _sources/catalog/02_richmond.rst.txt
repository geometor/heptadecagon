:type: catalog
:order: 2
:nav_title: 2. H. W. Richmond (1893) — Angle Quartering
:layout: book

================================================
Method 1: H. W. Richmond (1893) Angle Quartering
================================================

.. image:: /_static/heptadecagon_richmond.svg
   :align: center
   :width: 100%
   :alt: H. W. Richmond (1893) Regular Heptadecagon Construction

Implemented in :func:`geometor.heptadecagon.construct_richmond_heptadecagon`
(``12`` lines, ``37`` circles, ``61`` points). By placing :math:`B` at :math:`(0, \tfrac{1}{4})`
so that :math:`\tan\angle OBV_0 = 4`, quartering :math:`\angle OBV_0` folds Gauss's period
algebra into two angle bisections and a :math:`45^\circ` ray, landing directly on the
**Quadratic Non-Residue** vertices :math:`V_3` and :math:`V_5`.

Axial Milestones
----------------

.. list-table::
   :header-rows: 1
   :widths: 8 42 32 18

   * - ID
     - Geometric Construction Step
     - Exact Coordinates :math:`(x, y)`
     - Float :math:`(x, y)`
   * - ``B``
     - Quarter-radius mark (:math:`OB = \tfrac{1}{4}OA`)
     - :math:`\left(0,\; \tfrac{1}{4}\right)`
     - ``(+0.000, +0.250)``
   * - ``S``
     - 1st bisection (:math:`\angle OBS = \tfrac{1}{2}\angle OBV_0`) — QR centroid
     - :math:`\left(\dfrac{-1 + \sqrt{17}}{16},\; 0\right)`
     - ``(+0.195, +0.000)``
   * - ``C``
     - 2nd bisection (:math:`\angle OBC = \tfrac{1}{4}\angle OBV_0`) — midpoint of :math:`V_3.x, V_5.x`
     - :math:`\left(\dfrac{-1 - \sqrt{17} + A_+}{16},\; 0\right)`
     - ``(+0.086, +0.000)``
   * - ``D``
     - :math:`45^\circ` ray intersection (:math:`\angle DBC = 45^\circ` on :math:`OV_0`)
     - :math:`\left(\dfrac{-1 + \sqrt{17} - A_-}{16},\; 0\right)`
     - ``(-0.122, +0.000)``
   * - ``E``
     - Circle on diameter :math:`DV_0 \cap OA` (:math:`y_E = \sqrt{-x_D}`)
     - :math:`\left(0,\; \dfrac{\sqrt{1 - \sqrt{17} + A_-}}{4}\right)`
     - ``(+0.000, +0.349)``
   * - ``F``
     - Circle :math:`(C, E) \cap OV_0` right (:math:`|CE| = \tfrac{R_3}{8}`) :math:`\to V_3.x`
     - :math:`\left(\dfrac{-1 - \sqrt{17} + A_+ + 2R_3}{16},\; 0\right)`
     - ``(+0.446, +0.000)``
   * - ``G``
     - Circle :math:`(C, E) \cap OV_0` left :math:`\to V_5.x`
     - :math:`\left(\dfrac{-1 - \sqrt{17} + A_+ - 2R_3}{16},\; 0\right)`
     - ``(-0.274, +0.000)``

Why Circle :math:`(C, E)` Collapses Into :math:`K_8`
-----------------------------------------------------

Although the auxiliary circle intersections :math:`Q_1, Q_2, Q_3` on :math:`(B, O)` carry a
transient non-cyclotomic square root :math:`\rho = \sqrt{16 + (-1 - \sqrt{17} + A_+)^2}`,
it cancels identically when bisecting the :math:`90^\circ` angle :math:`\angle Q_3 B Q_1` to
locate :math:`D`. Then in Step 6, :math:`|CE|^2 = C_x^2 + E_y^2 = C_x^2 - D_x` simplifies to the
exact square :math:`\left(\tfrac{R_3}{8}\right)^2` in :math:`K_8`, splitting :math:`C_x`
symmetrically into :math:`V_3.x = \cos\tfrac{6\pi}{17}` and :math:`V_5.x = \cos\tfrac{10\pi}{17}`.
Stepping backward by :math:`|V_3 V_5|` from :math:`V_3` reaches :math:`V_1`.
