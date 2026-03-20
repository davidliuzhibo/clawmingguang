from __future__ import annotations

from .models import SecurityReview


def summarize_review(review: SecurityReview) -> str:
    findings = "；".join(review.findings[:3]) or "未记录发现"
    scope = "、".join(review.permission_scope) or "无敏感权限"
    return (
        f"{review.skill_id} | 风险={review.risk_level}({review.risk_score:.2f}) | "
        f"权限={scope} | 发现={findings}"
    )
