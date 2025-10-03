import pandas as pd
import duckdb as dd
from pathlib import Path


def form_df(results_: list) -> pd.DataFrame:
    df_books = pd.DataFrame(results_)
    return df_books


def quack(df: pd.DataFrame) -> None:
    db_path = Path("data") / "try.db"

    conn = dd.connect(db_path)
    q = """
        CREATE OR REPLACE TABLE books 
        AS SELECT * FROM df;
    """
    conn.sql(q)
    conn.commit()

    # to check it
    q2 = """
        SELECT * FROM books;
    """
    df2 = conn.sql(q2).to_df()
    print(df2.head())
