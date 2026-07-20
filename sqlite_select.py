import sqlite3
import pandas as pd

def select_spans(db_path="traces.db"):
    conn = sqlite3.connect(db_path)

    return conn.execute("""
        SELECT
            name,
            (end_time - start_time) / 1000000 as duration
        FROM spans
        ORDER BY name
    """).fetchall()

def select_duration(db_path="traces.db"):
    conn = sqlite3.connect(db_path)

    return conn.execute("""
        SELECT
            name,
            AVG(end_time - start_time) / 1000000 as duration
        FROM spans
        GROUP BY name
    """).fetchall()


def select_token_usage(db_path="traces.db"):
    conn = sqlite3.connect(db_path)

    return pd.read_sql_query("""
        SELECT
            name,
            input_tokens
        FROM spans
        ORDER BY name
    """, conn)



if __name__ == "__main__":
    print("traces.db:")
    print(select_spans())
    print()

    print("durations:")
    print(select_duration())
    print()

    print("token_usage:")
    print(select_token_usage())
    print()
