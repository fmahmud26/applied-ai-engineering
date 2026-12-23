from pathlib import Path

import pytest

PROJECTS = Path(__file__).resolve().parent.parent / "projects"
REQUIRED_SECTIONS = ["Problem", "Architecture", "Evaluation", "Cost", "Trade-offs"]

# Includes _template, so there is always at least one case.
PROJECT_DIRS = sorted(path for path in PROJECTS.iterdir() if path.is_dir())


@pytest.mark.parametrize("project", PROJECT_DIRS, ids=lambda path: path.name)
def test_readme_has_required_sections(project: Path) -> None:
    readme = project / "README.md"
    assert readme.is_file(), f"{project.name} has no README.md"

    lines = readme.read_text(encoding="utf-8").splitlines()
    headings = {line.removeprefix("## ").strip() for line in lines if line.startswith("## ")}
    missing = [section for section in REQUIRED_SECTIONS if section not in headings]
    assert not missing, f"{project.name}/README.md is missing sections: {missing}"
