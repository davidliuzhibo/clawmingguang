from __future__ import annotations

from pathlib import Path
from urllib.parse import urlparse

from .models import RuntimePolicy


def is_domain_allowed(policy: RuntimePolicy, url: str) -> bool:
    hostname = (urlparse(url).hostname or "").lower()
    return any(hostname == domain.lower() for domain in policy.allowed_domains)


def is_path_allowed(policy: RuntimePolicy, path: str) -> bool:
    candidate = Path(path).resolve()
    for root in policy.writable_roots:
        try:
            candidate.relative_to(Path(root).resolve())
            return True
        except ValueError:
            continue
    return False

