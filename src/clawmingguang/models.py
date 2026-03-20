from __future__ import annotations

from dataclasses import dataclass, field
from typing import List


@dataclass(slots=True)
class SkillCapability:
    name: str
    sensitivity: str = "low"
    rationale: str = ""


@dataclass(slots=True)
class SecurityReview:
    skill_id: str
    risk_level: str
    risk_score: float
    findings: List[str] = field(default_factory=list)
    permission_scope: List[str] = field(default_factory=list)
    advisory_sources: List[str] = field(default_factory=list)


@dataclass(slots=True)
class RuntimePolicy:
    skill_id: str
    allowed_domains: List[str] = field(default_factory=list)
    writable_roots: List[str] = field(default_factory=list)
    shell_exec_allowed: bool = False
    credential_access_allowed: bool = False

