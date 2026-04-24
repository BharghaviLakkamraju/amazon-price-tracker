from bs4 import BeautifulSoup
from products import Products

import requests
import smtplib

import os
from dotenv import load_dotenv
load_dotenv()

my_email = os.getenv('my_email')
password = os.getenv('password')


products = Products.products
headers = Products.headers

def get_product_details(product):
    response = requests.get(product['url'],headers=headers)
    soup = response.text
    price_soup = BeautifulSoup(soup, "html.parser")
    title = price_soup.find(id="productTitle")
    if title:
        title = title.get_text().strip()
    else:
        title = product['name']
    price = price_soup.find("span",class_="a-price-whole")
    if price:
        price_text = price.get_text().replace(",", "").strip()
        price_int = int(price_text)
    else:
        price_int = None
    return title, price_int
        
def send_mail(title,price_int, my_email, password, product):
    with smtplib.SMTP("smtp.gmail.com", 587) as connection:
        msg = f"Subject:Price Drop!\n\n{title} is now ₹{price_int}\nBuy here: {product['url']}"
        connection.starttls()
        connection.login(user= my_email, password= password)
        connection.sendmail(from_addr=my_email, to_addrs=my_email,msg=msg.encode("utf-8"))


for product in products:
    title, price_int = get_product_details(product)

    if price_int:
        if price_int <= product['target']:
            send_mail(title, price_int, my_email,password, product)
    else:
        print("Price not found. Amazon structure might have changed.")

