from pathlib import Path

from regllm.cli import main


def test_provision_template_builds(tmp_path):
    guide = Path(__file__).resolve().parents[1] / "docs" / "your-own-files.md"
    page = guide.read_text(encoding="utf-8")
    _, opening, rest = page.partition("```markdown\n")
    template, closing, _ = rest.partition("\n```")
    assert opening and closing, "Expected a fenced Markdown example"
    (tmp_path / "p.md").write_text(template + "\n", encoding="utf-8")

    out = tmp_path / "out"
    assert main(["build", str(tmp_path), "-o", str(out)]) == 0
    assert main(["validate", str(out)]) == 0
    assert main(["stats", str(out)]) == 0
