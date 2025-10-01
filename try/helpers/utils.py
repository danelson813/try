import requests
from pathlib import Path
from fake_useragent import UserAgent
from bs4 import BeautifulSoup as bs
import requests
import pandas as pd
import duckdb

def get_soup(url):
    ua = UserAgent()
    headers = {'user-agent': ua.random}

    page = requests.get(url, headers=headers)
    if page.status_code == 200:
        soup = bs(page.text, "html.parser")

    else:
        soup = "error"
    return soup



def first_parse(soup):
    books = soup.find_all('div', class_='product')
    return books


def second_parse(books_: list):
    results = []
    for item in books_:
        result = {
            'title': item.find('img')['alt'],
            'author': item.find('p').text[8:],
            'link': 'https:'+item.find('img')['src']
        }
        results.append(result)
    return results


def form_df(results_: list) -> pd.DataFrame:
    df_books = pd.DataFrame(results_)
    return df_books


def quack(df: pd.DataFrame) -> None:
    db_path = Path('data') / "try.db"

    conn = duckdb.connect(db_path)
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
