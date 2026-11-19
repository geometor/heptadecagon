"""Tests for ``geometor.heptadecagon`` catalog and all three symbolic 17-gon constructions."""

from __future__ import annotations

import math
from pathlib import Path

import pytest
import sympy as sp
import sympy.geometry as spg
from geometor.model import load_model

from geometor.heptadecagon import (
    A_MINUS,
    A_PLUS,
    QUAD_RESIDUES_17,
    R1,
    R2,
    R3,
    R4,
    SQRT17,
    CatalogEntrySpec,
    __version__,
    analyze_projected_chords,
    assert_no_floats,
    canonicalize_17,
    construct_carlyle_heptadecagon,
    construct_mascheroni_heptadecagon,
    construct_richmond_heptadecagon,
    load_catalog_manifest,
    run,
    verify_chord_line_with_divine,
)


def test_version_and_cli() -> None:
    """Verify initial semantic version and clean zero-argument CLI execution."""
    assert __version__ == "0.1.0"
    assert run([]) == 0


def test_cli_help_exits_cleanly() -> None:
    """Verify ``--help`` exits cleanly with code ``0``."""
    with pytest.raises(SystemExit) as exc_info:
        run(["--help"])
    assert exc_info.value.code == 0


def test_catalog_manifest_and_float_guard() -> None:
    """Verify catalog manifest loading and floating-point prohibition guard."""
    entries = load_catalog_manifest()
    assert isinstance(entries, list)
    for item in entries:
        assert isinstance(item, CatalogEntrySpec)

    assert_no_floats(42)
    with pytest.raises(TypeError):
        assert_no_floats(1.618)


def test_richmond_heptadecagon_symbolic_identities(tmp_path: Path) -> None:
    """Verify Richmond (1893) milestones, 17 vertices, Gauss periods, chords, and JSON."""
    model, milestones, vertices = construct_richmond_heptadecagon(
        quiet=True, add_sides=True
    )

    assert milestones["O"].x == 0 and milestones["O"].y == 0
    assert milestones["V0"].x == 1 and milestones["V0"].y == 0
    assert milestones["A"].x == 0 and milestones["A"].y == 1
    assert milestones["B"].x == 0 and milestones["B"].y == sp.Rational(1, 4)
    assert milestones["S"].x == (-1 + SQRT17) / 16
    assert milestones["C"].x == (-1 - SQRT17 + A_PLUS) / 16
    assert milestones["D"].x == (-1 + SQRT17 - A_MINUS) / 16
    assert canonicalize_17(milestones["E"].y ** 2 + milestones["D"].x) == 0
    assert milestones["F"].x == (-1 - SQRT17 + A_PLUS + 2 * R3) / 16
    assert milestones["G"].x == (-1 - SQRT17 + A_PLUS - 2 * R3) / 16

    assert len(vertices) == 17
    assert vertices[1].x == (-1 + SQRT17 + A_MINUS + 2 * R1) / 16

    for k, v in enumerate(vertices):
        assert canonicalize_17(v.x**2 + v.y**2) == 1
        ang = 2 * math.pi * k / 17
        assert math.isclose(float(v.x.evalf()), math.cos(ang), abs_tol=1e-14)
        assert math.isclose(float(v.y.evalf()), math.sin(ang), abs_tol=1e-14)

    for k in range(1, 9):
        assert vertices[17 - k].x == vertices[k].x
        assert vertices[17 - k].y == -vertices[k].y

    qr_sum = canonicalize_17(sum(vertices[k].x for k in QUAD_RESIDUES_17))
    nr_sum = canonicalize_17(
        sum(vertices[k].x for k in range(1, 17) if k not in QUAD_RESIDUES_17)
    )
    assert qr_sum == (-1 + SQRT17) / 2
    assert nr_sum == (-1 - SQRT17) / 2
    assert canonicalize_17(sum(v.x for v in vertices)) == 0

    side_sq = canonicalize_17(2 - 2 * vertices[1].x)
    for k in range(17):
        va, vb = vertices[k], vertices[(k + 1) % 17]
        d_sq = canonicalize_17((va.x - vb.x) ** 2 + (va.y - vb.y) ** 2)
        assert d_sq == side_sq

    chord_sqs = [canonicalize_17(2 - 2 * vertices[m].x) for m in range(1, 9)]
    assert canonicalize_17(sum(chord_sqs)) == 17
    prod_sq = sp.Integer(1)
    for csq in chord_sqs:
        prod_sq = canonicalize_17(prod_sq * csq)
    assert prod_sq == 17

    json_file = tmp_path / "heptadecagon.json"
    model.save(str(json_file))
    reloaded = load_model(str(json_file))
    assert len(reloaded) == len(model)
    for k in range(17):
        assert reloaded.get_element_by_ID(f"V{k}") == vertices[k]


def test_carlyle_and_mascheroni_constructions(tmp_path: Path) -> None:
    """Verify DeTemple's Carlyle-circle model and Mohr-Mascheroni compass-only model."""
    m_carl, mile_carl, v_carl = construct_carlyle_heptadecagon(
        quiet=True, add_sides=True
    )
    m_masch, mile_masch, v_masch = construct_mascheroni_heptadecagon(
        quiet=True, add_sides=False
    )

    assert len(v_carl) == 17
    assert v_carl == v_masch
    assert v_carl[1].x == (-1 + SQRT17 + A_MINUS + 2 * R1) / 16
    assert v_carl[4].x == (-1 + SQRT17 + A_MINUS - 2 * R1) / 16

    assert mile_carl["M1"].x == sp.Rational(-1, 4)
    assert mile_carl["H1"].x == (-1 + SQRT17) / 4
    assert mile_carl["H2"].x == (-1 - SQRT17) / 4
    assert mile_carl["W1"].x == (-1 + SQRT17 + A_MINUS) / 4
    assert mile_carl["W2"].x == (-1 + SQRT17 - A_MINUS) / 4
    assert mile_carl["W3"].x == (-1 - SQRT17 + A_PLUS) / 4
    assert mile_carl["W4"].x == (-1 - SQRT17 - A_PLUS) / 4
    assert mile_carl["Z1"].x == 2 * v_carl[1].x
    assert mile_carl["Z4"].x == 2 * v_carl[4].x

    assert len(m_masch.lines) == 0
    assert all(isinstance(s, spg.Circle) for s in m_masch.structs)
    assert not any(isinstance(el, (spg.Line, spg.Segment)) for el in m_masch)

    assert mile_masch["R_up"] == spg.Point(0, sp.sqrt(3))
    assert mile_masch["N_up"] == spg.Point(0, sp.sqrt(2))
    assert mile_masch["H0"].x == sp.Rational(-3, 4)
    assert mile_masch["H1_hat"].x == 3 * mile_carl["H1"].x
    assert mile_masch["W1_hat"].x == 3 * mile_carl["W1"].x
    assert mile_masch["W3_hat"].x == 3 * mile_carl["W3"].x
    assert mile_masch["Z1_hat"].x == 6 * v_masch[1].x
    assert mile_masch["P1"].x == (
        4 + 2 * SQRT17 + A_MINUS + A_PLUS - 2 * R2 - 2 * R3
    ) / 8
    assert canonicalize_17(2 * mile_masch["P1"].x * v_masch[1].x) == 1

    for name, mdl in [("carlyle", m_carl), ("mascheroni", m_masch)]:
        jpath = tmp_path / f"heptadecagon_{name}.json"
        mdl.save(str(jpath))
        rel = load_model(str(jpath))
        assert len(rel) == len(mdl)
        assert len(rel.lines) == len(mdl.lines)


def test_projected_chords_golden_scan() -> None:
    """Verify all 136 projected chord lines, 100 pts/line, 0 exact phi, and K_8 near-phi."""
    _, _, verts = construct_carlyle_heptadecagon(quiet=True, add_sides=False)
    analysis = analyze_projected_chords(verts)
    assert analysis.num_lines == 136
    assert analysis.points_per_line == 100
    assert analysis.exact_phi_count == 0
    expected_int = (11 - SQRT17 - 2 * A_MINUS + A_PLUS + 2 * R3 + 4 * R4) / 8
    assert analysis.best_interior.ratio_exact == expected_int
    assert analysis.best_exterior.error_float < 2e-5
    divine_cnt, divine_secs = verify_chord_line_with_divine(verts, 2)
    assert divine_cnt == 100
    assert divine_secs == []

