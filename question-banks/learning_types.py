#!/usr/bin/env python3
"""
The canonical CHEM 8C learning types (Python side).

The Elixir registry is oli-torus/lib/oli/question_bank/learning_types.ex; both
use the same ten snake_case ids. validate_learning_types.py checks they agree.
"""

LEARNING_TYPES = [
    "visual_spatial",        # Visual & Spatial Mapper
    "arrow_mechanism",       # Arrow-Pushing Mechanist
    "worked_example",        # Worked-Example Learner
    "analogy_intuition",     # Analogy & Intuition Thinker
    "error_spotter",         # Error-Spotter & Contrastive
    "scaffolded_steps",      # Step-by-Step Scaffolder
    "pattern_recognition",   # Pattern & Reagent Matcher
    "synthesis_strategist",  # Retrosynthesis Strategist
    "rule_theory",           # First-Principles & Rule Analyst
    "exam_application",      # Exam-Style Integrator
]

# Two-letter codes used by the tag tables.
CODES = {
    "VS": "visual_spatial", "AM": "arrow_mechanism", "WE": "worked_example",
    "AI": "analogy_intuition", "ES": "error_spotter", "SS": "scaffolded_steps",
    "PR": "pattern_recognition", "SY": "synthesis_strategist", "RT": "rule_theory",
    "EX": "exam_application",
}

# Legacy kind -> default learning types (mirrors LearningTypes.infer_from_kind/1).
KIND_DEFAULTS = {
    "mechanism": ["arrow_mechanism", "scaffolded_steps"],
    "synthesis": ["synthesis_strategist", "pattern_recognition"],
    "exam": ["exam_application", "pattern_recognition"],
    "concept": ["rule_theory", "analogy_intuition"],
}

KINDS = ("mechanism", "synthesis", "exam", "concept")
DIFFICULTIES = ("intro", "core", "challenge")
UNITS = tuple(range(1, 8))
