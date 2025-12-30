from gettext import install
import pip
import requests 
from bs4 import BeautifulSoup 
from requests.adapters import HTTPAdapter 
from urllib3.util.retry import Retry
import pandas as pd
from datetime import datetime
from tqdm import tqdm
import time


url = "https://www.citymall.com.mm/citymall/my/c/id05011"
    
headers = { 
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/120.0.0.0 Safari/537.36", 
    "Accept-Encoding": "identity" 
}

session = requests.Session() 
retry = Retry( 
    total=5, 
    backoff_factor=1, 
    status_forcelist=[429, 500, 502, 503, 504] 
) 

session.mount("https://", HTTPAdapter(max_retries=retry))
response = session.get(url, headers=headers, timeout=30)
print(response.status_code)

soup = BeautifulSoup(response.text, "html5lib")

page_num = 1

while True:
    page_url = url + "?q=%3Arelevance&page=" + str(page_num)
    response = session.get(page_url, headers=headers, timeout=30)

    soup = BeautifulSoup(response.text, "html5lib")
    product_tags = soup.find_all('div', class_='product-info')

    if not product_tags:
        break

    page_num += 1

last_page_num = page_num - 1


def extract_product_name(tag):
    #Extract Product Name using attribute
    product_name_tag = tag.find('a', class_='name')
    product_name = product_name_tag.text
    return product_name

def extract_product_price(tag):
    #Extract Product price using attribute
    product_price_tag = tag.find('p', class_='product-price mt-1')
    product_price = product_price_tag.text
    product_price = product_price.replace("Ks", "")
    product_price = product_price.replace(",", "")
    product_price = int(product_price.split()[0])
    return product_price

def extract_product_sale_price(tag):
    #Extract sale price using attribute
    sale_price_tag = tag.find('span', class_='product-sale-price')
    sale_price = sale_price_tag.text
    sale_price = sale_price.replace("Ks", "")
    sale_price = sale_price.replace(",", "")
    return int(sale_price.strip())

def extract_product_original_price(tag):
    #Extract original price using attribute
    original_price_tag = tag.find('span', class_='product-original-price')
    original_price = original_price_tag.text
    original_price = original_price.replace("Ks", "")
    original_price = original_price.replace(",", "")
    return int(original_price.strip())

def extract_product_seller(tag):
    #Extract Seller using attribute
    product_seller_tag = tag.find('p', class_='product-seller')
    seller = product_seller_tag.text.strip()
    return seller


product_name_list = [] #to store extract product name
product_price_list = [] #to store extract product price
product_original_price_list = [] #to store extract product original price
product_seller_list = [] #to store extract product price


for page_num in range(1, last_page_num + 1):

    url = "https://www.citymall.com.mm/citymall/my/c/id05011?q=%3Arelevance&page=" + str(page_num)
    response = session.get(url, headers=headers, timeout=30)

    soup = BeautifulSoup(response.text, "html5lib")
    product_tags = soup.find_all('div', class_='product-info')

    count = 1
    for dummy_tag in tqdm(product_tags): #tqdm is for progress meter
        #print(count)
        try:
            product_name = extract_product_name(dummy_tag)
            product_name_list.append(product_name)

            product_price = extract_product_price(dummy_tag)
            final_price = product_price
            original_price = None

            #Extract Sale Price 
            try:
                final_price = extract_product_sale_price(dummy_tag)
            except:
                pass
            
            #Extract Original Price 
            try:
                original_price = extract_product_original_price(dummy_tag)
            except:
                original_price = None                    
            
            
            #Output Prices
            product_price_list.append(final_price)
            product_original_price_list.append(original_price)
            seller = extract_product_seller(dummy_tag)
            product_seller_list.append(seller)
            #print("\n")
            #count += 1

            time.sleep(0)
        except:
            #print(dummy_tag)
            continue
#print(product_name_list)
#print(product_price_list)
#print(product_seller_list)

#Export data Excel file.
data_dic = {"Product Name": product_name_list,
            "Product Price": product_price_list,
            "Product Original Price": product_original_price_list,
            "Product Seller": product_seller_list}

#create data frame
df = pd.DataFrame(data_dic)

# Create filename version and save as excel file.
time_str = datetime.now().strftime("%H-%M-%S")
#print(time_str)
df.to_excel("Output" + time_str + ".xlsx", index=False)

print("All steps are completed!")
