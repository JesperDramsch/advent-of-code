import re
import pytest
from pathlib import Path

from advent_of_code.errorlog import crash_message, log_error

YEAR_DIR = Path(__file__).resolve().parent.parent


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # execute all other hooks to obtain the report object
    outcome = yield
    rep = outcome.get_result()
    _test_reports = getattr(item.module, '_test_reports', {})
    _test_reports[(item.nodeid, rep.when)] = rep
    item.module._test_reports = _test_reports

    year = YEAR_DIR.name

    # search, not match: node ids start with the year folder when pytest runs from the repo root
    m = re.search(r"tests/test_day([0-9]{2})\.py::test_part([0-9])", item.nodeid)
    if m:
        day, part = m.groups()
        if rep.when == 'call' and rep.outcome == 'passed':
            with open(Path(YEAR_DIR.parent, "README.md"), "r+") as f:

                readme = f.read()

                f.seek(0)
                f.write(readme.replace(f"<!--{year}.{day}.{part}-->", "⭐"))


def pytest_runtest_logreport(report):
    """Log failing and erroring tests to the Runtime Error Log."""
    if report.failed:
        message = crash_message(report)
        if message:
            log_error(YEAR_DIR, message)


def pytest_collectreport(report):
    """Log errors that stop a day from importing at all, such as a SyntaxError."""
    if report.failed:
        message = crash_message(report)
        if message:
            log_error(YEAR_DIR, message)