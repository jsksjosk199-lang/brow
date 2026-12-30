from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def commands(path):
    text = path.read_text(encoding="utf-8")
    _, heading, tail = text.partition("\n## Commands\n")
    assert heading, f"{path} needs a Commands section"
    reference = tail.partition("\n## ")[0]
    lines = [line.strip() for line in reference.splitlines() if line.strip().startswith("brow ")]
    assert lines, f"{path} has an empty command reference"
    return lines


def test_packaged_command_reference_matches_readme():
    assert commands(ROOT / "brow/README.md") == commands(ROOT / "README.md")
