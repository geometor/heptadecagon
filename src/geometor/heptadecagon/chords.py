"""Projected sides and chords analysis for the regular heptadecagon (17-gon).

Projects all 136 lines (17 sides + 119 diagonals) through pairs of exact vertices
``V0``–``V16``, counts distinct intersection points per line, verifies the Galois-theoretic
absence of exact golden sections ``phi = (1 + sqrt(5)) / 2``, and computes exact ``K_8``
expressions for the closest interior and exterior near-golden sections.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from pathlib import Path

import sympy as sp
import sympy.geometry as spg
from geometor.model.sections import Section

from .algebra import canonicalize_17
from .report import format_shorthand_k8

PHI_FLOAT = (1.0 + math.sqrt(5.0)) / 2.0


@dataclass(frozen=True)
class NearGoldenHit:
    """A collinear triple ``(A, B, C)`` on a projected chord line with ratio close to ``phi``."""

    span: int
    line_target_idx: int
    ratio_float: float
    error_float: float
    ratio_exact: sp.Expr
    ratio_k8: str
    interior: bool
    pts_xy: tuple[tuple[float, float], tuple[float, float], tuple[float, float]]
    crossing_spans: tuple[int, int, int]


@dataclass(frozen=True)
class ChordProjectionAnalysis:
    """Summary of all 136 projected chord lines and golden-section scan."""

    num_lines: int
    points_per_line: int
    exact_phi_count: int
    best_interior: NearGoldenHit
    best_exterior: NearGoldenHit
    interior_hits: list[NearGoldenHit]
    exterior_hits: list[NearGoldenHit]


def _intersect_lines_exact(
    verts: list[spg.Point], i1: int, j1: int, i2: int, j2: int
) -> tuple[sp.Expr, sp.Expr]:
    p1, p2 = verts[i1], verts[j1]
    p3, p4 = verts[i2], verts[j2]
    a1, b1, c1 = p1.y - p2.y, p2.x - p1.x, p1.x * p2.y - p2.x * p1.y
    a2, b2, c2 = p3.y - p4.y, p4.x - p3.x, p3.x * p4.y - p4.x * p3.y
    det = a1 * b2 - a2 * b1
    return (b1 * c2 - b2 * c1) / det, (c1 * a2 - c2 * a1) / det


def verify_chord_line_with_divine(
    verts: list[spg.Point], target_idx: int
) -> tuple[int, list[Section]]:
    """Build exact ``Point2D`` intersections on ``(V0, V_{target_idx})`` and scan via ``geometor.divine``.

    Returns:
        ``(point_count, golden_sections)`` where ``golden_sections`` is returned by
        :func:`geometor.divine.golden.find_golden_sections_in_points`.
    """
    v_xy = [(float(v.x.evalf()), float(v.y.evalf())) for v in verts]
    p1, p2 = verts[0], verts[target_idx]
    a1, b1, c1 = p1.y - p2.y, p2.x - p1.x, p1.x * p2.y - p2.x * p1.y
    dx0, dy0 = v_xy[target_idx][0] - v_xy[0][0], v_xy[target_idx][1] - v_xy[0][1]
    ln0 = math.hypot(dx0, dy0)
    ux, uy = dx0 / ln0, dy0 / ln0

    pts_u: list[tuple[float, spg.Point2D]] = []
    for i in range(17):
        for j in range(i + 1, 17):
            if (i, j) == (0, target_idx):
                continue
            det_f = (v_xy[0][1] - v_xy[target_idx][1]) * (
                v_xy[j][0] - v_xy[i][0]
            ) - (v_xy[i][1] - v_xy[j][1]) * (v_xy[target_idx][0] - v_xy[0][0])
            if abs(det_f) < 1e-11:
                continue
            p3, p4 = verts[i], verts[j]
            a2, b2, c2 = p3.y - p4.y, p4.x - p3.x, p3.x * p4.y - p4.x * p3.y
            det = a1 * b2 - a2 * b1
            x = (b1 * c2 - b2 * c1) / det
            y = (c1 * a2 - c2 * a1) / det
            xf, yf = float(x.evalf()), float(y.evalf())
            u = (xf - v_xy[0][0]) * ux + (yf - v_xy[0][1]) * uy
            pts_u.append((u, spg.Point(x, y, evaluate=False)))

    pts_u.sort(key=lambda t: t[0])
    dedup_pts: list[spg.Point2D] = []
    last_u: float | None = None
    for u, pt in pts_u:
        if last_u is None or abs(u - last_u) > 1e-9:
            dedup_pts.append(pt)
            last_u = u

    from geometor.divine.golden import find_golden_sections_in_points

    sections = find_golden_sections_in_points(dedup_pts)
    return len(dedup_pts), sections


def analyze_projected_chords(
    verts: list[spg.Point],
    *,
    verify_with_divine: bool = False,
) -> ChordProjectionAnalysis:
    """Project all 136 chord lines of the 17-gon and scan for golden / near-golden sections."""
    v_xy = [(float(v.x.evalf()), float(v.y.evalf())) for v in verts]
    lines_data: list[tuple[int, int, int, float, float, float]] = []
    for i in range(17):
        x1, y1 = v_xy[i]
        for j in range(i + 1, 17):
            x2, y2 = v_xy[j]
            span = min(j - i, 17 - (j - i))
            lines_data.append((i, j, span, y1 - y2, x2 - x1, x1 * y2 - x2 * y1))

    exact_phi_count = 0
    raw_interior: list[tuple[float, float, int, tuple, tuple, tuple]] = []
    raw_exterior: list[tuple[float, float, int, tuple, tuple, tuple]] = []
    rep_counts: list[int] = []

    for idx1 in range(len(lines_data)):
        i1, j1, sp1, a1, b1, c1 = lines_data[idx1]
        if i1 != 0 or j1 > 8:
            continue
        x1, y1 = v_xy[i1]
        x2, y2 = v_xy[j1]
        dx, dy = x2 - x1, y2 - y1
        ln = math.hypot(dx, dy)
        ux, uy = dx / ln, dy / ln

        pts: list[tuple[float, float, float, float, int, int, int]] = []
        for idx2 in range(len(lines_data)):
            if idx1 == idx2:
                continue
            i2, j2, sp2, a2, b2, c2 = lines_data[idx2]
            det = a1 * b2 - a2 * b1
            if abs(det) < 1e-11:
                continue
            x = (b1 * c2 - b2 * c1) / det
            y = (c1 * a2 - c2 * a1) / det
            u = (x - x1) * ux + (y - y1) * uy
            pts.append((u, x, y, x * x + y * y, i2, j2, sp2))

        pts.sort(key=lambda t: t[0])
        dedup: list[tuple[float, float, float, float, int, int, int]] = []
        for item in pts:
            if not dedup or abs(item[0] - dedup[-1][0]) > 1e-9:
                dedup.append(item)
        rep_counts.append(len(dedup))

        n = len(dedup)
        for a in range(n - 2):
            ua, r2a = dedup[a][0], dedup[a][3]
            for b in range(a + 1, n - 1):
                ub, r2b = dedup[b][0], dedup[b][3]
                d1 = ub - ua
                if d1 <= 1e-9:
                    continue
                for c in range(b + 1, n):
                    uc, r2c = dedup[c][0], dedup[c][3]
                    d2 = uc - ub
                    ratio = max(d1, d2) / min(d1, d2)
                    err = abs(ratio - PHI_FLOAT)
                    if err < 1e-11:
                        exact_phi_count += 1
                    if err < 1.5e-4:
                        rec = (err, ratio, j1, dedup[a], dedup[b], dedup[c])
                        if max(r2a, r2b, r2c) <= 1.000001:
                            raw_interior.append(rec)
                        else:
                            raw_exterior.append(rec)

    assert len(set(rep_counts)) == 1, f"Expected uniform point count, got {rep_counts}"
    raw_interior.sort(key=lambda t: t[0])
    raw_exterior.sort(key=lambda t: t[0])

    def _to_hit(
        rec: tuple[float, float, int, tuple, tuple, tuple],
        *,
        is_interior: bool,
        compute_exact: bool,
    ) -> NearGoldenHit:
        err, ratio, m, pa, pb, pc = rec
        if compute_exact:
            xa, _ = _intersect_lines_exact(verts, 0, m, pa[4], pa[5])
            xb, _ = _intersect_lines_exact(verts, 0, m, pb[4], pb[5])
            xc, _ = _intersect_lines_exact(verts, 0, m, pc[4], pc[5])
            d1_s = sp.Abs(xb - xa)
            d2_s = sp.Abs(xc - xb)
            r_exact = canonicalize_17(
                d1_s / d2_s if float(d1_s.evalf()) > float(d2_s.evalf()) else d2_s / d1_s
            )
            r_k8 = format_shorthand_k8(r_exact)
        else:
            r_exact = sp.Float(ratio)
            r_k8 = f"{ratio:.10f}"
        return NearGoldenHit(
            span=m,
            line_target_idx=m,
            ratio_float=ratio,
            error_float=err,
            ratio_exact=r_exact,
            ratio_k8=r_k8,
            interior=is_interior,
            pts_xy=((pa[1], pa[2]), (pb[1], pb[2]), (pc[1], pc[2])),
            crossing_spans=(pa[6], pb[6], pc[6]),
        )

    interior_hits = [
        _to_hit(r, is_interior=True, compute_exact=(idx == 0))
        for idx, r in enumerate(raw_interior[:6])
    ]
    exterior_hits = [
        _to_hit(r, is_interior=False, compute_exact=(idx == 0))
        for idx, r in enumerate(raw_exterior[:6])
    ]

    if verify_with_divine:
        for m in range(1, 9):
            cnt, secs = verify_chord_line_with_divine(verts, m)
            assert cnt == rep_counts[0]
            exact_phi_count += len(secs)

    return ChordProjectionAnalysis(
        num_lines=len(lines_data),
        points_per_line=rep_counts[0],
        exact_phi_count=exact_phi_count,
        best_interior=interior_hits[0],
        best_exterior=exterior_hits[0],
        interior_hits=interior_hits,
        exterior_hits=exterior_hits,
    )


def _clip_line_circle(
    x1: float, y1: float, x2: float, y2: float, radius: float
) -> tuple[tuple[float, float], tuple[float, float]] | None:
    dx, dy = x2 - x1, y2 - y1
    a = dx * dx + dy * dy
    b = 2.0 * (x1 * dx + y1 * dy)
    c = x1 * x1 + y1 * y1 - radius * radius
    disc = b * b - 4.0 * a * c
    if disc <= 0.0:
        return None
    sq = math.sqrt(disc)
    t1 = (-b - sq) / (2.0 * a)
    t2 = (-b + sq) / (2.0 * a)
    return (x1 + t1 * dx, y1 + t1 * dy), (x1 + t2 * dx, y1 + t2 * dy)


def render_chords_svg(
    verts: list[spg.Point],
    analysis: ChordProjectionAnalysis,
    out_path: Path,
) -> None:
    """Render all 136 projected chord lines and highlight the closest near-golden sections."""
    size = 1000
    scale = 148.0
    cx, cy = 500.0, 538.0
    clip_r = 2.82

    def tx(x: float) -> float:
        return cx + x * scale

    def ty(y: float) -> float:
        return cy - y * scale

    v_xy = [(float(v.x.evalf()), float(v.y.evalf())) for v in verts]
    span_colors = {
        1: "#f59e0b",
        2: "#38bdf8",
        3: "#34d399",
        4: "#a78bfa",
        5: "#fb7185",
        6: "#60a5fa",
        7: "#2dd4bf",
        8: "#fbbf24",
    }

    svg: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" width="{size}" height="{size}">',
        '<rect width="100%" height="100%" fill="#0e1015"/>',
        "<defs>",
        f'  <clipPath id="clip-proj"><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{clip_r * scale:.1f}"/></clipPath>',
        "</defs>",
        "<style>",
        "  .title { fill: #f8fafc; font-family: monospace; font-size: 18px; font-weight: bold; letter-spacing: 3px; }",
        "  .subtitle { fill: #94a3b8; font-family: monospace; font-size: 12px; }",
        "  .legend { font-family: monospace; font-size: 11px; font-weight: bold; }",
        "  .main-circle { stroke: #f8fafc; stroke-width: 1.8; fill: none; }",
        "  .poly-edge { stroke: #f59e0b; stroke-width: 2.0; fill: none; }",
        "  .pt-v { fill: #fbbf24; stroke: #0e1015; stroke-width: 1.2; }",
        "  .hit-int { fill: #34d399; stroke: #0e1015; stroke-width: 1.6; }",
        "  .hit-ext { fill: #fb7185; stroke: #0e1015; stroke-width: 1.6; }",
        "  .lbl-v { fill: #fde68a; font-family: monospace; font-size: 10px; font-weight: bold; }",
        "</style>",
        '<text x="36" y="42" class="title">GEOMETOR • REGULAR 17-GON PROJECTED SIDES &amp; CHORDS</text>',
        '<text x="36" y="64" class="subtitle">136 Projected Lines (17 Sides + 119 Diagonals) • 100 Distinct Points/Line • 0 Exact φ, Near-φ to 1.31×10⁻⁵</text>',
        f'<text x="36" y="88" fill="#34d399" class="legend">● Best Interior (V0–V5): {analysis.best_interior.ratio_float:.7f} (Δ = {analysis.best_interior.error_float:.2e})</text>',
        f'<text x="480" y="88" fill="#fb7185" class="legend">● Best Exterior (V0–V2): {analysis.best_exterior.ratio_float:.7f} (Δ = {analysis.best_exterior.error_float:.2e})</text>',
    ]

    svg.append('<g clip-path="url(#clip-proj)">')
    for i in range(17):
        x1, y1 = v_xy[i]
        for j in range(i + 1, 17):
            x2, y2 = v_xy[j]
            span = min(j - i, 17 - (j - i))
            seg = _clip_line_circle(x1, y1, x2, y2, clip_r)
            if seg is None:
                continue
            (px1, py1), (px2, py2) = seg
            col = span_colors[span]
            op = "0.28" if span == 1 else "0.18"
            sw = "1.0" if span == 1 else "0.7"
            svg.append(
                f'<line x1="{tx(px1):.2f}" y1="{ty(py1):.2f}" x2="{tx(px2):.2f}" y2="{ty(py2):.2f}" '
                f'stroke="{col}" stroke-width="{sw}" opacity="{op}"/>'
            )

    # Highlight the two carrier lines V0-V5 and V0-V2
    for target_idx, col in ((5, "#34d399"), (2, "#fb7185")):
        seg = _clip_line_circle(v_xy[0][0], v_xy[0][1], v_xy[target_idx][0], v_xy[target_idx][1], clip_r)
        if seg is not None:
            (px1, py1), (px2, py2) = seg
            svg.append(
                f'<line x1="{tx(px1):.2f}" y1="{ty(py1):.2f}" x2="{tx(px2):.2f}" y2="{ty(py2):.2f}" '
                f'stroke="{col}" stroke-width="2.0" stroke-dasharray="6 3" opacity="0.9"/>'
            )
    svg.append("</g>")

    svg.append(
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{scale:.2f}" class="main-circle"/>'
    )
    pts_attr = " ".join(f"{tx(x):.2f},{ty(y):.2f}" for x, y in v_xy)
    svg.append(f'<polygon points="{pts_attr}" class="poly-edge"/>')

    for k, (vx, vy) in enumerate(v_xy):
        svg.append(f'<circle cx="{tx(vx):.2f}" cy="{ty(vy):.2f}" r="3.4" class="pt-v"/>')
        svg.append(f'<text x="{tx(vx * 1.12) - 7:.2f}" y="{ty(vy * 1.12) + 3:.2f}" class="lbl-v">V{k}</text>')

    # Mark best interior (emerald) and best exterior (rose) near-golden triples (when inside clip)
    for px, py in analysis.best_interior.pts_xy:
        svg.append(f'<circle cx="{tx(px):.2f}" cy="{ty(py):.2f}" r="4.6" class="hit-int"/>')
    for px, py in analysis.best_exterior.pts_xy:
        if math.hypot(px, py) <= clip_r:
            svg.append(f'<circle cx="{tx(px):.2f}" cy="{ty(py):.2f}" r="4.6" class="hit-ext"/>')

    svg.append("</svg>")
    out_path.write_text("\n".join(svg), encoding="utf-8")
