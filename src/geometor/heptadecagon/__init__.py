"""Public package interface for ``geometor.heptadecagon``."""

from __future__ import annotations

from .algebra import (
    A_MINUS,
    A_PLUS,
    B8_EXPRS,
    B8_NAMES,
    R1,
    R2,
    R3,
    R4,
    SQRT17,
    canonicalize_17,
    decompose_k8,
)
from .app import main, run
from .carlyle import construct_carlyle_heptadecagon
from .catalog import CatalogEntrySpec, assert_no_floats, load_catalog_manifest
from .mascheroni import construct_mascheroni_heptadecagon
from .report import QUAD_RESIDUES_17, run_report
from .richmond import construct_richmond_heptadecagon

__version__ = "0.1.0"

__all__ = [
    "A_MINUS",
    "A_PLUS",
    "B8_EXPRS",
    "B8_NAMES",
    "QUAD_RESIDUES_17",
    "R1",
    "R2",
    "R3",
    "R4",
    "SQRT17",
    "CatalogEntrySpec",
    "__version__",
    "assert_no_floats",
    "canonicalize_17",
    "construct_carlyle_heptadecagon",
    "construct_mascheroni_heptadecagon",
    "construct_richmond_heptadecagon",
    "decompose_k8",
    "load_catalog_manifest",
    "main",
    "run",
    "run_report",
]
