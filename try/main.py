from helpers.utils import get_soup, first_parse, second_parse
from helpers.dataframes import quack, form_df

url = "https://www.worldofbooks.com/collections/fiction-books"
soup = get_soup(url)
# print(soup)
books = first_parse(soup)

results = []
results = second_parse(books)

df2 = form_df(results)
quack(df2)
