from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[1]))

from ReportDbfunc import BaseDBfunc


def test_exec_allows_insert_and_persists(tmp_path):
    db_path = tmp_path / "report.db"
    db = BaseDBfunc(str(db_path))

    try:
        db.CreateTaskTB()
        result = db.Exec("insert into Task(taskid) values('test-task')")
        assert result is True
        rows = db.Query("select taskid from Task")
        assert rows == [('test-task',)]
    finally:
        del db


def test_get_report_uses_parameterized_query(tmp_path):
    db_path = tmp_path / "report_report.db"
    db = BaseDBfunc(str(db_path))

    try:
        db.CreateResultTB()
        db.InsertResult('123', 'ISSUE-001', 'ACCT-001', '03', 1, 'OK')

        matches = db.getReport('taskid', '123')
        assert matches is not None
        assert matches[0][0] == '123'

        injection_attempt = db.getReport('taskid', "123' OR '1'='1")
        assert injection_attempt is None

        assert db.getReport('invalid', 'anything') is None
    finally:
        del db
