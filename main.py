import requests
import csv
from bs4 import BeautifulSoup


def main():
    html_doc = requests.get("https://realpython.github.io/fake-jobs/",).text
    soup = BeautifulSoup(html_doc, "html.parser")
    cards = soup.find_all("div", class_="card-content")
    result = []
    for card in cards:
        title = card.find("h2", class_="title").get_text().strip()
        company = card.find("h3", class_="company").get_text().strip()
        location = card.find("p", class_="location").get_text().strip()
        href = card.find_all("a")[1].get("href")
        result.append((title, company, location, href))
    
    with open("jobs.csv", "w", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerows(result)


if __name__ == "__main__":
    main()
