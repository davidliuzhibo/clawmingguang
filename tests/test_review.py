from clawmingguang.models import SecurityReview
from clawmingguang.review import summarize_review


def test_summarize_review_uses_clean_chinese_joiners() -> None:
    review = SecurityReview(
        skill_id="demo-skill",
        risk_level="medium",
        risk_score=0.42,
        findings=["发现一", "发现二"],
        permission_scope=["shell_exec", "credential_access"],
    )

    text = summarize_review(review)

    assert "发现一；发现二" in text
    assert "shell_exec、credential_access" in text


def test_summarize_review_handles_empty_lists() -> None:
    review = SecurityReview(
        skill_id="demo-skill",
        risk_level="low",
        risk_score=0.10,
    )

    text = summarize_review(review)

    assert "无敏感权限" in text
    assert "未记录发现" in text
