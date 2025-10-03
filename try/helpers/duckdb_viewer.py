import duckdb as dd

# import pandas as pd
from pathlib import Path
from loguru import logger

db_path = Path.cwd() / "helpers/try.db"
logger.info(f"db_path is {db_path}")


def explore_duckdb(db_path_: Path, preview_rows: int = 5):
    logger.info("explore_duckdb has started")
    """Connect to a DuckDB database and preview all tables."""
    con = dd.connect(db_path_)

    # List tables
    tables = con.execute("SHOW TABLES").fetchall()
    if not tables:
        print("No tables found in the database.")
        return

    print(f"\n📂 Found {len(tables)} tables in {db_path_}:\n")

    # Preview each table
    for (table_name,) in tables:
        print(f"=== {table_name} ===")
        df = con.execute(f"SELECT * FROM {table_name} LIMIT {preview_rows}").fetchdf()
        print(df)
        print("*" * 50)


def test_duck(db_path_: Path) -> None:
    conn = dd.connect(db_path_)
    df3 = conn.execute("SELECT * FROM books").fetchdf()
    print(df3.head())


# Example usage
if __name__ == "__main__":
    explore_duckdb(db_path, 6)
