"""Compare an offline SQLite aggregation against the Python report."""
import json
import sqlite3
from csv_analysis import DEFAULT_DATA, load, summarize


def analyze(rows):
    connection = sqlite3.connect(':memory:')
    try:
        connection.execute('CREATE TABLE sessions (session_id TEXT PRIMARY KEY, cohort TEXT NOT NULL, minutes REAL CHECK(minutes >= 0))')
        connection.executemany('INSERT INTO sessions VALUES (?, ?, ?)',
            [(row['session_id'],row['cohort'],row['minutes']) for row in rows])
        result = connection.execute('''SELECT cohort, COUNT(*), COUNT(minutes), AVG(minutes)
            FROM sessions GROUP BY cohort ORDER BY cohort''').fetchall()
        return {cohort: {'rows':total,'observed':observed,'missing':total-observed,'mean_minutes':mean}
                for cohort,total,observed,mean in result}
    finally:
        connection.close()


if __name__ == '__main__':
    data = load(DEFAULT_DATA)
    report = analyze(data)
    assert report == summarize(data)
    print(json.dumps(report, indent=2, allow_nan=False))
