# This imports requests, that is used to get webpages
import requests

# This goes to the webpage and gets it
page = requests.get("https://www.bbc.com/")

# Prints the HTML status code, 200=GOOD, 404=NOT FOUND, 500=ERROR
# print(page.status_code)

# Then we print the CONTENT of the page, that is, the HTML
print(page.content)