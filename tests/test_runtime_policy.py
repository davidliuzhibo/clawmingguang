import unittest

from clawmingguang.models import RuntimePolicy, SecurityReview
from clawmingguang.review import summarize_review
from clawmingguang.runtime_policy import is_domain_allowed, is_path_allowed


class RuntimePolicyTests(unittest.TestCase):
    def test_domain_allowed(self) -> None:
        policy = RuntimePolicy(skill_id='demo', allowed_domains=['github.com'])
        self.assertTrue(is_domain_allowed(policy, 'https://github.com/openclaw/openclaw'))
        self.assertFalse(is_domain_allowed(policy, 'https://example.com'))

    def test_path_allowed(self) -> None:
        policy = RuntimePolicy(skill_id='demo', writable_roots=['C:/tmp/demo'])
        self.assertTrue(is_path_allowed(policy, 'C:/tmp/demo/output.txt'))

    def test_summarize_review(self) -> None:
        review = SecurityReview(
            skill_id='demo',
            risk_level='medium',
            risk_score=0.62,
            findings=['shell_exec declared'],
            permission_scope=['shell_exec'],
        )
        text = summarize_review(review)
        self.assertIn('demo', text)
        self.assertIn('medium', text)


if __name__ == '__main__':
    unittest.main()
