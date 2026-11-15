"""Test steps behind the scenarios in specs/features/.

They use the mapper exactly as a learner would: as a command in a terminal, each command in its own
process, with a fresh datastore for every scenario. They never look inside the mapper's code.
"""

import shutil
import subprocess
from pathlib import Path

import pytest
from pytest_bdd import given, parsers, then, when

PROGRAM = "information-to-knowledge-schema-mapper"
FIXTURES = Path(__file__).resolve().parents[2] / "fixtures"


def run_program(*arguments: str) -> subprocess.CompletedProcess:
    if shutil.which(PROGRAM) is None:
        pytest.fail(f"The command '{PROGRAM}' does not exist yet: the factory has not built the mapper.")
    return subprocess.run([PROGRAM, *arguments], capture_output=True, text=True, timeout=180)


def import_diagram(diagram: str, datastore_path: Path) -> subprocess.CompletedProcess:
    return run_program("import-concept-graph", str(FIXTURES / diagram), "--datastore-path", str(datastore_path))


def printed_rows(text: str) -> set[tuple[str, str, str]]:
    rows = set()
    for line in text.splitlines():
        if line.strip():
            fields = [field.strip() for field in line.split("\t")] + ["", ""]
            rows.add((fields[0], fields[1], fields[2]))
    return rows


def answered_metrics(text: str) -> list[tuple[str, str, set[str]]]:
    answers = []
    for line in text.splitlines():
        if line.strip():
            fields = [field.strip() for field in line.split("\t")] + ["", ""]
            items = {item.strip() for item in fields[2].split(";") if item.strip()}
            answers.append((fields[0], fields[1], items))
    return answers


@pytest.fixture
def datastore_path(tmp_path: Path) -> Path:
    return tmp_path / "datastore"


@given(parsers.parse('I imported the diagram "{diagram}"'))
def imported_diagram(diagram: str, datastore_path: Path) -> None:
    result = import_diagram(diagram, datastore_path)
    assert result.returncode == 0, f"import failed: {result.stderr}"


@when(parsers.parse('I import the diagram "{diagram}"'), target_fixture="import_result")
def import_the_diagram(diagram: str, datastore_path: Path) -> subprocess.CompletedProcess:
    return import_diagram(diagram, datastore_path)


@when("I ask the metric questions in a separate run", target_fixture="metric_result")
def ask_metric_questions(datastore_path: Path) -> subprocess.CompletedProcess:
    return run_program("answer-metric-questions", "--datastore-path", str(datastore_path))


@then("the import succeeds")
def import_succeeds(import_result: subprocess.CompletedProcess) -> None:
    assert import_result.returncode == 0, f"import failed: {import_result.stderr}"


@then("the printed schema contains exactly:")
def printed_schema_contains_exactly(import_result: subprocess.CompletedProcess, datatable: list[list[str]]) -> None:
    expected = {(row[0].strip(), row[1].strip(), row[2].strip()) for row in datatable[1:]}
    actual = printed_rows(import_result.stdout)
    assert actual == expected, f"missing: {expected - actual}; unexpected: {actual - expected}"


@then(parsers.parse('the answer to "{metric}" is "{answer}"'))
def answer_to_metric_is(metric_result: subprocess.CompletedProcess, metric: str, answer: str) -> None:
    assert metric_result.returncode == 0, f"answer-metric-questions failed: {metric_result.stderr}"
    answers = {name: given_answer for name, given_answer, _ in answered_metrics(metric_result.stdout)}
    assert answers.get(metric) == answer, f"{metric} answered {answers.get(metric)!r}, expected {answer!r}"


@then("the answers are exactly:")
def answers_are_exactly(metric_result: subprocess.CompletedProcess, datatable: list[list[str]]) -> None:
    assert metric_result.returncode == 0, f"answer-metric-questions failed: {metric_result.stderr}"
    expected = [
        (row[0].strip(), row[1].strip(), {item.strip() for item in row[2].split(";") if item.strip()})
        for row in datatable[1:]
    ]
    actual = answered_metrics(metric_result.stdout)
    assert [name for name, _, _ in actual] == [name for name, _, _ in expected], "metrics missing or out of order"
    assert actual == expected, f"answers differ: {actual} versus {expected}"
