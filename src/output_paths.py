"""Centralized locations for every runtime artifact of the pipeline.

All scripts write their artifacts under ``outputs/`` at the repository root,
and every script that consumes an artifact produced by another phase reads it
from the same folder. Paths are resolved relative to this file, so the scripts
can be launched from any working directory.
"""
import os

SRC_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SRC_DIR)

OUTPUTS_DIR = os.path.join(PROJECT_ROOT, "outputs")
METRICS_DIR = os.path.join(OUTPUTS_DIR, "metrics")
AUDITS_DIR = os.path.join(OUTPUTS_DIR, "audits")
FIGURES_DIR = os.path.join(OUTPUTS_DIR, "figures")
DATA_DIR = os.path.join(OUTPUTS_DIR, "data")
LOGS_DIR = os.path.join(OUTPUTS_DIR, "logs")

CATBOOST_LOG_DIR = os.path.join(LOGS_DIR, "catboost_info")


def ensure_output_dirs():
    """Create the output tree if it does not exist yet."""
    for directory in (METRICS_DIR, AUDITS_DIR, FIGURES_DIR, DATA_DIR, LOGS_DIR):
        os.makedirs(directory, exist_ok=True)


def output_path(directory, filename):
    """Return the full path for *filename* inside *directory*.

    The directory is created on demand, which keeps hot-saved artifacts
    (e.g. incremental HTML reports) working even on a fresh checkout.
    """
    os.makedirs(directory, exist_ok=True)
    return os.path.join(directory, filename)
