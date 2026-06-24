from dataclasses import dataclass
from typing import List, Dict

@dataclass
class AnalysisResult:
    ats_score: int
    match_score: int
    missing_skills: List[str]
    matching_skills: List[str]
    resume_feedback: List[str]
    improvement_suggestions: List[str]
    keywords: List[str]
    section_presence: Dict[str, bool]
    semantic_similarity: float
