import requests
from bs4 import BeautifulSoup
import pandas as pd

# Constants
BASE_URL = "https://books.toscrape.com/"
CATALOGUE_URL = "https://books.toscrape.com/catalogue/page-{}.html"

books_data = []

# Mapping star-rating classes to numerical values
rating_map = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

# Loop through all 50 pages
for page in range(1, 51):
    url = CATALOGUE_URL.format(page)
    print(f"Scraping Page {page}...")

    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    # Find all book containers
    books = soup.find_all("article", class_="product_pod")

    for book in books:
        # 1. Title
        title = book.h3.a["title"]

        # 2. Price (Removing the currency symbol)
        price = book.find("p", class_="price_color").text.strip()
        price = price.replace("£", "")

        # 3. Rating
        rating_class = book.find("p", class_="star-rating")["class"][1]
        rating = rating_map.get(rating_class, 0)

        # 4. Availability
        availability = book.find("p", class_="instock availability").text.strip()

        # 5. Image URL
        # We clean the relative path to create a valid absolute URL
        relative_img_url = book.find("img")["src"]
        full_img_url = BASE_URL + relative_img_url.replace("../", "")

        # Store in list
        books_data.append({
            "Title": title,
            "Price": price,
            "Rating": rating,
            "Availability": availability,
            "Image_URL": full_img_url
        })

# Create DataFrame and save to CSV
df = pd.DataFrame(books_data)
df.to_csv("books_data.csv", index=False)

print("-" * 30)
print("Scraping completed!")
print(f"Total books scraped: {len(df)}")
print("Data saved to 'books_data.csv'")