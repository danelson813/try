from helpers.utils import get_soup, first_parse, second_parse
from helpers.dataframes import quack, form_df
from helpers.duckdb_viewer import test_duck, explore_duckdb
from pathlib import Path

url = "https://www.worldofbooks.com/collections/fiction-books"
soup = get_soup(url)
# print(soup)
books = first_parse(soup)

results = second_parse(books)

df2 = form_df(results)
quack(df2)

explore_duckdb(Path.cwd() / "helpers/try.db", 5)
db_path = Path.cwd() / "helpers/try.db"
test_duck(db_path)
