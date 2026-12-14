"""Automated repository governance and documentation integrity tests (Track B)."""

from pathlib import Path
import re

REPO_ROOT = Path(__file__).resolve().parent.parent


def test_required_repository_layout_exists():
    """Verify core repository directories and governance files exist."""
    required_paths = [
        REPO_ROOT / "README.md",
        REPO_ROOT / ".gitignore",
        REPO_ROOT / "docs",
        REPO_ROOT / "src",
        REPO_ROOT / "tests",
        REPO_ROOT / ".github" / "pull_request_template.md",
        REPO_ROOT / ".github" / "workflows" / "governance-ci.yml",
        REPO_ROOT / "docs" / "QA_CHECKLIST.md",
    ]
    missing = [str(p.relative_to(REPO_ROOT)) for p in required_paths if not p.exists()]
    assert not missing, f"Missing required repository paths: {missing}"


def test_no_broken_local_markdown_links():
    """Ensure all local relative links and image paths in Markdown files resolve."""
    md_files = [REPO_ROOT / "README.md", *sorted((REPO_ROOT / "docs").glob("*.md"))]
    link_pattern = re.compile(r"!\[[^\]]*\]\(([^)]+)\)|\[[^\]]+\]\(([^)]+)\)")
    broken = []

    for md_file in md_files:
        content = md_file.read_text(encoding="utf-8")
        for match in link_pattern.finditer(content):
            target = match.group(1) or match.group(2)
            if not target or target.startswith(("http://", "https://", "#", "mailto:")):
                continue
            clean_target = target.split("#", 1)[0]
            if not clean_target:
                continue
            resolved = (md_file.parent / clean_target).resolve()
            if not resolved.exists():
                broken.append(f"{md_file.relative_to(REPO_ROOT)} -> {target}")

    assert not broken, f"Broken local markdown links found: {broken}"


def test_no_secret_or_env_files_in_repo():
    """Ensure no .env or credential files are present in the repository tree."""
    forbidden_names = {".env", ".env.local", "credentials.json", "token.json"}
    found = [
        str(p.relative_to(REPO_ROOT))
        for p in REPO_ROOT.rglob("*")
        if ".git" not in p.parts and p.name in forbidden_names
    ]
    assert not found, f"Forbidden secret/env files found in repository: {found}"
