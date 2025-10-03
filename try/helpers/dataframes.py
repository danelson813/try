import pandas as pd
import duckdb as dd
from pathlib import Path
from loguru import logger


def form_df(results_: list) -> pd.DataFrame:
    df_books = pd.DataFrame(results_)
    return df_books


def quack(df: pd.DataFrame) -> None:
    logger.info("quack has started")
    db_path = Path("helpers/try.db")

    conn = dd.connect(db_path)
    q = """
        CREATE OR REPLACE TABLE books 
        AS SELECT * FROM df;
    """
    conn.execute(q)
    conn.commit()

    # to check it
    q2 = """
        SELECT * FROM books;
    """
    logger.info("about to print the test of duck")
    df2 = conn.sql(q2).to_df()
    conn.commit()
    conn.close()
    print(df2.head())
