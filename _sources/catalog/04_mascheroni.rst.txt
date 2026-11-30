:type: catalog
:order: 4
:nav_title: 4. Mohr–Mascheroni Pure Compass (0 Lines)
:layout: book
:kicker: Carlyle Circles & Pure-Compass Geometry · Zero Straight Lines
:description: Compare Duane DeTemple's four Carlyle circles solving Gauss's period quadratics on the x-axis against a strictly collapsible pure-compass construction (0 lines, 83 circles) built from Napoleon's…
:card_image: _static/heptadecagon_mascheroni.svg

=================================================
Method 3: Mohr–Mascheroni Pure Compass (0 Lines)
=================================================

.. image:: /_static/heptadecagon_mascheroni.svg
   :align: center
   :width: 100%
   :alt: Mohr–Mascheroni Pure-Compass Regular Heptadecagon Construction

Implemented in :func:`geometor.heptadecagon.construct_mascheroni_heptadecagon`
(**``0`` lines**, ``83`` collapsible circles, ``73`` points). Every single point is constructed
strictly via ``model.construct_circle(center_pt, radius_pt)`` starting from :math:`O(0, 0)` and
:math:`V_0(1, 0)`.

Two Compass-Only Mechanisms
---------------------------

1. **Symmetric Mirror-Circle Carlyle Gadget** (:math:`k = 3` scale): Without a straightedge,
   there is no :math:`x`-axis line to intersect. Reflecting a center :math:`H(c, 0)` across
   :math:`y = +2` and :math:`y = -2` to :math:`P_\pm = (c, \pm 4)` and drawing circles
   :math:`(P_+, A_s)` and :math:`(P_-, A)` gives two symmetric circles of squared radius
   :math:`c^2 + 25` intersecting transversely on :math:`y = 0` at
   :math:`(x - c)^2 + 16 = c^2 + 25 \iff x^2 - 2cx - 9 = 0`.
2. **Circle Inversion in** :math:`C_{\sqrt{3}}` (:math:`R^2 = 3`): Hexagonal stepping around
   :math:`C_0` yields :math:`R_{\text{up}} = (0, \sqrt{3})`, establishing the inversion circle
   :math:`C_{\sqrt{3}} = (O, R_{\text{up}})`. Inverting :math:`\hat{Z}_1 = (6\cos\tfrac{2\pi}{17}, 0)`
   in :math:`C_{\sqrt{3}}` yields the secant half-point
   :math:`P_1 = \left(\tfrac{1}{2\cos(2\pi/17)}, 0\right)`. Then circle :math:`(P_1, O)` cuts the
   unit circle :math:`C_0` directly at :math:`V_1` and :math:`V_{16}`.

Pure-Compass Milestones
-----------------------

.. list-table::
   :header-rows: 1
   :widths: 10 40 32 18

   * - ID
     - Compass-Only Step (``len(model.lines) == 0``)
     - Exact Coordinates :math:`(x, y)`
     - Float :math:`(x, y)`
   * - ``R_up``
     - :math:`(T_1, O) \cap (T_2, O) \to` defines :math:`C_{\sqrt{3}}` (:math:`R^2 = 3`)
     - :math:`(0,\; \sqrt{3})`
     - ``(+0.000, +1.732)``
   * - ``N_up``
     - Napoleon circles :math:`(V_0, T_2) \cap (W, T_1) \to \sqrt{2}` seed
     - :math:`(0,\; \sqrt{2})`
     - ``(+0.000, +1.414)``
   * - ``H0``
     - Inverse of :math:`X_{-4}(-4, 0)` in :math:`C_{\sqrt{3}}`
     - :math:`\left(-\tfrac{3}{4},\; 0\right)`
     - ``(-0.750, +0.000)``
   * - ``H1_hat``
     - Symmetric Carlyle pair at ``H0`` :math:`\to 3\,u_1`
     - :math:`\left(\dfrac{-3 + 3\sqrt{17}}{4},\; 0\right)`
     - ``(+2.342, +0.000)``
   * - ``W1_hat``
     - Symmetric Carlyle pair at ``H1_hat`` :math:`\to 3\,w_1`
     - :math:`\left(\dfrac{-3 + 3\sqrt{17} + 3A_-}{4},\; 0\right)`
     - ``(+6.148, +0.000)``
   * - ``W3_hat``
     - Symmetric Carlyle pair at ``H2_hat`` :math:`\to 3\,w_3`
     - :math:`\left(\dfrac{-3 - 3\sqrt{17} + 3A_+}{4},\; 0\right)`
     - ``(+1.032, +0.000)``
   * - ``M4_up``
     - 7-circle Mascheroni midpoint :math:`\left(\tfrac{3w_1}{2},\, \tfrac{3 + 3w_3}{2}\right)`
     - :math:`\left(\dfrac{-3 + 3\sqrt{17} + 3A_-}{8},\; \dfrac{9 - 3\sqrt{17} + 3A_+}{8}\right)`
     - ``(+3.074, +2.016)``
   * - ``Z1_hat``
     - :math:`(M_{4,\text{up}}, A_3) \cap (M_{4,\text{dn}}, A_{3s}) \to 6\cos\tfrac{2\pi}{17}`
     - :math:`\left(\dfrac{-3 + 3\sqrt{17} + 3A_- + 6R_1}{8},\; 0\right)`
     - ``(+5.595, +0.000)``
   * - ``P1``
     - Inverse of ``Z1_hat`` in :math:`C_{\sqrt{3}} \to \dfrac{1}{2\cos(2\pi/17)}`
     - :math:`\left(\dfrac{4 + 2\sqrt{17} + A_- + A_+ - 2R_2 - 2R_3}{8},\; 0\right)`
     - ``(+0.536, +0.000)``

Notice how ``P1`` mixes **both** quadratic-residue (:math:`A_-, R_2`) and non-residue
(:math:`A_+, R_3`) radicals under circle inversion—and how all :math:`A_+, R_2, R_3` terms
annihilate identically the instant :math:`(P_1, O)` cuts the unit circle :math:`C_0` at
:math:`V_1` and :math:`V_{16}`!
