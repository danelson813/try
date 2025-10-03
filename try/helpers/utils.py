import requests
from fake_useragent import UserAgent
from bs4 import BeautifulSoup as bs


def get_soup(url):
    ua = UserAgent()
    headers = {"user-agent": ua.random}

    page = requests.get(url, headers=headers)
    if page.status_code == 200:
        soup = bs(page.text, "html.parser")

    else:
        soup = "error"
    return soup


def first_parse(soup):
    books = soup.find_all("div", class_="product")
    return books


def second_parse(books_: list):
    results = []
    for item in books_:
        result = {
            "title": item.find("img")["alt"],
            "author": item.find("p").text[8:],
            "link": "https:" + item.find("img")["src"],
        }
        results.append(result)
    return results
