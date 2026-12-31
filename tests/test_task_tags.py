from click.testing import CliRunner

from docsible.cli import doc_the_role

TASKS = """
- name: A block
  block:
    - name: Task in block
      debug:
        msg: inner
      tags: [inner_tag]
    - name: String tag
      debug:
        msg: one
      tags: string_tag
"""


def test_tags_of_tasks_inside_block_are_listed(tmp_path):
    (tmp_path / "tasks").mkdir()
    (tmp_path / "tasks" / "main.yml").write_text(TASKS, encoding="utf-8")

    result = CliRunner().invoke(
        doc_the_role, ["--role", str(tmp_path), "--no-backup", "--no-docsible"])

    assert result.exit_code == 0, result.output
    readme = (tmp_path / "README.md").read_text(encoding="utf-8")
    assert "| Task in block | debug | False | inner_tag |" in readme
    assert "| String tag | debug | False | string_tag |" in readme
