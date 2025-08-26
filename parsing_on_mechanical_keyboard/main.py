import requests
from bs4 import BeautifulSoup as BS
def parser():
    page = input("enter number: ")
    URL = "https://mechanicalkeyboards.com/collections/keycaps?page="
    URL += page

    html = requests.get(URL).text
    soup = BS(html, "html.parser")
    block = soup.find_all("li", class_="collection-product-card quickview--hover")
    for e in block:
        title = e.find("a", class_="full-unstyled-link").get_text(strip=True)
        price = e.find("div", class_="price").get_text(strip=True)
        image = e.find("img").get("src")
        inner_link = e.find("a", class_="link link--overlay card-wrapper__link--overlay js-color-swatches-link").get("href")
        inner_link2 = f"https://mechanicalkeyboards.com/{inner_link}"

        fina_image = image[2:]


        html2 = requests.get(inner_link2).text
        soup2 = BS(html2, "html.parser")
        block2 = soup2.find_all("div", class_="about")
        for i in block2:
            description = i.find("div", class_="about__accordion-description").get_text(strip=True)
            print(f"{title}-----{price}-----{description}------{fina_image}")




