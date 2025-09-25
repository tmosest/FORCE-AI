"""
Hybrid ASVAB→AI Career Matching (single‑file scaffold)

This module captures the Step 1 matrix in code so we can:
- Ingest subtest percentiles (0–100)
- Compute composite indices
- Compute aptitude fits per career track (weight vectors over composites/subtests)
- Compute preference fit via cosine similarity
- Blend to Final Fit and rank tracks

Usage:
    python hybrid_career_tool.py

Dependencies: none (pure stdlib)
"""
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Dict, List, Tuple, Optional
import math

# -----------------------------
# 1) Canonical Subtests (percentiles 0–100)
# -----------------------------
SUBTESTS = (
    "GS",  # General Science
    "AR",  # Arithmetic Reasoning
    "MK",  # Mathematics Knowledge
    "WK",  # Word Knowledge
    "PC",  # Paragraph Comprehension
    "EI",  # Electronics Information
    "MC",  # Mechanical Comprehension
    "AS",  # Auto & Shop
    "AO",  # Assembling Objects (spatial)
    "CS",  # Coding & Symbolic Speed (modern supplement)
)

# -----------------------------
# 2) Composite index formulas (weights must sum to 1)
# Values are dicts {subtest: weight}
# -----------------------------
COMPOSITES: Dict[str, Dict[str, float]] = {
    # STEM‑Core (SC) = 0.30·MK + 0.25·AR + 0.20·EI + 0.15·MC + 0.10·AO
    "SC": {"MK": 0.30, "AR": 0.25, "EI": 0.20, "MC": 0.15, "AO": 0.10},
    # Data/Compute (DC) = 0.35·MK + 0.25·AR + 0.25·CS + 0.10·PC + 0.05·WK
    "DC": {"MK": 0.35, "AR": 0.25, "CS": 0.25, "PC": 0.10, "WK": 0.05},
    # Systems/Mech (SM) = 0.30·MC + 0.25·AS + 0.20·EI + 0.15·AO + 0.10·AR
    "SM": {"MC": 0.30, "AS": 0.25, "EI": 0.20, "AO": 0.15, "AR": 0.10},
    # Health/Science (HS) = 0.30·GS + 0.25·PC + 0.20·MK + 0.15·AR + 0.10·WK
    "HS": {"GS": 0.30, "PC": 0.25, "MK": 0.20, "AR": 0.15, "WK": 0.10},
    # Language/Comms (LC) = 0.40·PC + 0.35·WK + 0.15·AR + 0.10·GS
    "LC": {"PC": 0.40, "WK": 0.35, "AR": 0.15, "GS": 0.10},
    # Operations/Logistics (OL) = 0.35·AR + 0.25·PC + 0.20·MC + 0.10·AS + 0.10·AO
    "OL": {"AR": 0.35, "PC": 0.25, "MC": 0.20, "AS": 0.10, "AO": 0.10},
}

# -----------------------------
# 3) Career track registry
# A weight vector can reference composites (e.g., "DC") and/or raw subtests (e.g., "MK")
# Each track also has a threshold (for rough guidance) and some metadata
# -----------------------------
@dataclass
class Track:
    key: str
    name: str
    weights: Dict[str, float]  # keys are composite or subtest names, values sum to 1
    threshold: int
    family: str
    sample_roles: List[str]


TRACKS: Dict[str, Track] = {}


def add_track(key: str, name: str, weights: Dict[str, float], threshold: int, family: str, roles: List[str]):
    # Normalize weights to sum to 1 for safety
    s = sum(weights.values())
    if s <= 0:
        raise ValueError(f"Track {key} has non‑positive weight sum")
    norm = {k: v / s for k, v in weights.items()}
    TRACKS[key] = Track(key, name, norm, threshold, family, roles)


# --- A) Software, Data, & AI ---
add_track(
    key="SWE",
    name="Software Engineering (General)",
    weights={"DC": 0.30, "SC": 0.25, "PC": 0.15, "WK": 0.15, "AO": 0.15},
    threshold=70,
    family="Software, Data, & AI",
    roles=["Software Engineer", "Full‑stack Developer"],
)
add_track(
    key="DATA_ENG",
    name="Data Engineering",
    weights={"DC": 0.40, "SC": 0.25, "OL": 0.20, "PC": 0.15},
    threshold=68,
    family="Software, Data, & AI",
    roles=["Data Engineer", "ETL/Platform Engineer"],
)
add_track(
    key="DS_ML",
    name="Data Science / Machine Learning",
    weights={"DC": 0.45, "SC": 0.25, "HS": 0.15, "LC": 0.15},
    threshold=72,
    family="Software, Data, & AI",
    roles=["Data Scientist", "ML Engineer"],
)
add_track(
    key="CYBER",
    name="Cybersecurity",
    weights={"DC": 0.35, "SC": 0.25, "OL": 0.20, "EI": 0.20},
    threshold=65,
    family="Software, Data, & AI",
    roles=["SecOps", "AppSec", "Blue/Red Team"],
)

# --- B) Hardware, Robotics, & Embedded ---
add_track(
    key="EMBEDDED",
    name="Embedded Firmware",
    weights={"SC": 0.30, "EI": 0.25, "SM": 0.20, "DC": 0.15, "AO": 0.10},
    threshold=68,
    family="Hardware, Robotics, & Embedded",
    roles=["Embedded Engineer", "IoT Firmware"],
)
add_track(
    key="ROBOTICS_TECH",
    name="Robotics Technician",
    weights={"SM": 0.30, "SC": 0.25, "DC": 0.20, "OL": 0.15, "AO": 0.10},
    threshold=65,
    family="Hardware, Robotics, & Embedded",
    roles=["Robotics Tech", "Integration Tech"],
)
add_track(
    key="AVIONICS",
    name="Avionics / Aero Technician",
    weights={"EI": 0.30, "MC": 0.25, "AO": 0.20, "SC": 0.15, "OL": 0.10},
    threshold=66,
    family="Hardware, Robotics, & Embedded",
    roles=["Avionics Technician", "UAS Maintenance"],
)

# --- C) Trades & Advanced Manufacturing ---
add_track(
    key="MECH_INDUST",
    name="Mechanical / Industrial",
    weights={"SM": 0.35, "OL": 0.25, "SC": 0.20, "LC": 0.10, "GS": 0.10},
    threshold=60,
    family="Trades & Advanced Manufacturing",
    roles=["Millwright", "Industrial Tech"],
)
add_track(
    key="ELECTRICAL_TRADES",
    name="Electrical Trades",
    weights={"EI": 0.40, "SM": 0.25, "OL": 0.20, "SC": 0.15},
    threshold=62,
    family="Trades & Advanced Manufacturing",
    roles=["Electrician", "Controls Tech"],
)
add_track(
    key="PRECISION_CNC",
    name="Precision / CNC",
    weights={"AO": 0.35, "SM": 0.25, "SC": 0.20, "OL": 0.20},
    threshold=60,
    family="Trades & Advanced Manufacturing",
    roles=["CNC Machinist", "Tool & Die"],
)

# --- D) Health, Bio, & Lab ---
add_track(
    key="CLINICAL_TECH",
    name="Clinical Technician",
    weights={"HS": 0.35, "PC": 0.25, "OL": 0.20, "SC": 0.10, "LC": 0.10},
    threshold=60,
    family="Health, Bio, & Lab",
    roles=["Rad Tech", "Lab Tech", "EMT"],
)
add_track(
    key="BIOTECH_LAB",
    name="Biotech / Lab",
    weights={"HS": 0.40, "SC": 0.25, "DC": 0.20, "LC": 0.15},
    threshold=65,
    family="Health, Bio, & Lab",
    roles=["Lab Associate", "QA", "Bioprocess"],
)

# --- E) Business, Ops, & Public Sector ---
add_track(
    key="PMO",
    name="Project / Program Management",
    weights={"OL": 0.35, "LC": 0.25, "SC": 0.20, "PC": 0.20},
    threshold=60,
    family="Business, Ops, & Public Sector",
    roles=["Project Manager", "Program Coordinator"],
)
add_track(
    key="SUPPLY_LOG",
    name="Supply / Logistics",
    weights={"OL": 0.40, "SM": 0.25, "PC": 0.20, "LC": 0.15},
    threshold=60,
    family="Business, Ops, & Public Sector",
    roles=["Ops Analyst", "Planner"],
)
add_track(
    key="INTEL_ANALYST",
    name="Intelligence / Research Analyst",
    weights={"LC": 0.35, "DC": 0.30, "OL": 0.20, "HS": 0.15},
    threshold=64,
    family="Business, Ops, & Public Sector",
    roles=["Research Analyst", "Intel Analyst", "Policy"],
)

# --- F) Creative, Legal, & Education ---
add_track(
    key="TECH_WRITING",
    name="Technical Writing / Comms",
    weights={"LC": 0.45, "PC": 0.20, "DC": 0.20, "SC": 0.15},
    threshold=62,
    family="Creative, Legal, & Education",
    roles=["Technical Writer", "Content Engineer"],
)
add_track(
    key="PARALEGAL",
    name="Legal / Paralegal",
    weights={"LC": 0.45, "PC": 0.30, "OL": 0.15, "SC": 0.10},
    threshold=65,
    family="Creative, Legal, & Education",
    roles=["Paralegal", "Compliance"],
)
add_track(
    key="EDU_TRAINING",
    name="Education / Training",
    weights={"LC": 0.50, "PC": 0.25, "HS": 0.15, "OL": 0.10},
    threshold=60,
    family="Creative, Legal, & Education",
    roles=["Instructor", "Trainer"],
)

# -----------------------------
# Helper functions
# -----------------------------

def dot(a: Dict[str, float], b: Dict[str, float]) -> float:
    return sum(a.get(k, 0.0) * b.get(k, 0.0) for k in set(a) | set(b))


def cosine(a: Dict[str, float], b: Dict[str, float]) -> float:
    na = math.sqrt(sum(v * v for v in a.values()))
    nb = math.sqrt(sum(v * v for v in b.values()))
    if na == 0 or nb == 0:
        return 0.0
    return dot(a, b) / (na * nb)


# -----------------------------
# 4) Preference centroids (0–1 scaled features)
# Keep this small and editable; expand later
# -----------------------------
PREF_DIMENSIONS = (
    # Work context
    "hands_on", "analytical", "indoor", "field", "individual", "team", "travel", "home",
    # Values
    "impact", "pay", "stability", "creativity", "service", "prestige", "autonomy",
)

# Example centroids per track (very rough priors). Values in [0,1]
PREF_CENTROIDS: Dict[str, Dict[str, float]] = {
    "SWE": {"analytical": 0.9, "indoor": 0.9, "individual": 0.6, "team": 0.8, "pay": 0.8, "autonomy": 0.6, "creativity": 0.6},
    "DATA_ENG": {"analytical": 0.9, "indoor": 0.9, "team": 0.8, "pay": 0.8, "stability": 0.7},
    "DS_ML": {"analytical": 1.0, "indoor": 0.9, "creativity": 0.7, "prestige": 0.7, "pay": 0.8},
    "CYBER": {"analytical": 0.9, "indoor": 0.8, "impact": 0.7, "stability": 0.8},
    "EMBEDDED": {"hands_on": 0.6, "analytical": 0.8, "indoor": 0.8, "team": 0.7, "creativity": 0.5},
    "ROBOTICS_TECH": {"hands_on": 0.8, "field": 0.6, "team": 0.7, "impact": 0.6},
    "AVIONICS": {"hands_on": 0.8, "field": 0.6, "stability": 0.7, "impact": 0.6},
    "MECH_INDUST": {"hands_on": 0.8, "field": 0.6, "stability": 0.7},
    "ELECTRICAL_TRADES": {"hands_on": 0.9, "field": 0.7, "pay": 0.7, "stability": 0.7},
    "PRECISION_CNC": {"hands_on": 0.8, "indoor": 0.7, "individual": 0.7},
    "CLINICAL_TECH": {"service": 0.8, "impact": 0.8, "stability": 0.8, "team": 0.7},
    "BIOTECH_LAB": {"analytical": 0.8, "indoor": 0.9, "service": 0.6, "impact": 0.7},
    "PMO": {"team": 0.9, "indoor": 0.8, "impact": 0.6, "prestige": 0.6},
    "SUPPLY_LOG": {"team": 0.7, "stability": 0.8, "impact": 0.6},
    "INTEL_ANALYST": {"analytical": 0.9, "indoor": 0.9, "impact": 0.7, "prestige": 0.6},
    "TECH_WRITING": {"indoor": 0.9, "individual": 0.7, "creativity": 0.7, "autonomy": 0.7},
    "PARALEGAL": {"indoor": 0.9, "analytical": 0.8, "stability": 0.8, "prestige": 0.6},
    "EDU_TRAINING": {"service": 0.8, "impact": 0.8, "team": 0.8},
}

# -----------------------------
# 5) Core engine
# -----------------------------
@dataclass
class ScoreInput:
    """Subtest percentiles and optional preference vector."""
    subtests: Dict[str, float]  # keys in SUBTESTS, values 0–100
    preferences: Optional[Dict[str, float]] = None  # 0–100 scales


@dataclass
class EngineConfig:
    aptitude_weight: float = 0.60  # blend weight
    winsor_p: float = 0.05  # not fully applied; placeholder for future


@dataclass
class EngineResult:
    composites: Dict[str, float]
    aptitude_fit: Dict[str, float]
    preference_fit: Dict[str, float]
    final_fit: Dict[str, float]


def _compute_composites(subtests: Dict[str, float]) -> Dict[str, float]:
    comp: Dict[str, float] = {}
    for c, w in COMPOSITES.items():
        comp[c] = sum(subtests.get(k, 0.0) * wt for k, wt in w.items())
    return comp


def _resolve_value(name: str, sub: Dict[str, float], comp: Dict[str, float]) -> float:
    """Return the numeric value for a name that might be subtest or composite."""
    if name in comp:
        return comp[name]
    return sub.get(name, 0.0)


def _compute_aptitude_fit(sub: Dict[str, float], comp: Dict[str, float]) -> Dict[str, float]:
    fits: Dict[str, float] = {}
    for k, t in TRACKS.items():
        score = sum(_resolve_value(n, sub, comp) * w for n, w in t.weights.items())
        fits[k] = score
    return fits


def _scale_preferences(pref01: Dict[str, float]) -> Dict[str, float]:
    # Convert 0–100 to 0–1 range and drop unknowns
    out = {}
    for k, v in pref01.items():
        try:
            out[k] = max(0.0, min(1.0, float(v) / 100.0))
        except Exception:
            pass
    return out


def _compute_preference_fit(preferences: Optional[Dict[str, float]]) -> Dict[str, float]:
    if not preferences:
        return {k: 0.0 for k in TRACKS}
    user = _scale_preferences(preferences)
    fits: Dict[str, float] = {}
    for k in TRACKS:
        centroid = PREF_CENTROIDS.get(k, {})
        fits[k] = max(0.0, min(1.0, cosine(user, centroid))) * 100.0
    return fits


def run_engine(inp: ScoreInput, cfg: EngineConfig = EngineConfig()) -> EngineResult:
    # 1) composites
    comps = _compute_composites(inp.subtests)
    # 2) aptitude fits
    apt = _compute_aptitude_fit(inp.subtests, comps)
    # 3) preference fits
    pref = _compute_preference_fit(inp.preferences)
    # 4) blend
    final: Dict[str, float] = {}
    aw = max(0.0, min(1.0, cfg.aptitude_weight))
    for k in TRACKS:
        final[k] = aw * apt.get(k, 0.0) + (1.0 - aw) * pref.get(k, 0.0)
    return EngineResult(composites=comps, aptitude_fit=apt, preference_fit=pref, final_fit=final)


def rank_tracks(res: EngineResult, top_n: int = 5) -> List[Tuple[str, float]]:
    return sorted(res.final_fit.items(), key=lambda kv: kv[1], reverse=True)[:top_n]


# -----------------------------
# 6) Example run
# -----------------------------
if __name__ == "__main__":
    # Example 1 — Engineer‑Builder profile from the doc
    subtests = {
        "MK": 78, "AR": 82, "EI": 76, "MC": 74, "AO": 65,
        "GS": 60, "PC": 55, "WK": 52, "AS": 70, "CS": 68,
    }
    preferences = {
        "hands_on": 70, "analytical": 80, "indoor": 70, "team": 65,
        "impact": 60, "pay": 70, "autonomy": 55,
    }
    res = run_engine(ScoreInput(subtests=subtests, preferences=preferences))
    print("Composites:")
    for k, v in sorted(res.composites.items()):
        print(f"  {k}: {v:.1f}")
    print("\nTop tracks:")
    for k, v in rank_tracks(res):
        t = TRACKS[k]
        threshold = t.threshold
        band = ("High" if v >= 75 else "Solid" if v >= 60 else "Emerging" if v >= 45 else "Explore")
        print(f"  {t.name:30s}  {v:5.1f}  (threshold {threshold}, band {band})")
