import os
import urllib.request

os.makedirs('data/raw', exist_ok=True)
os.makedirs('data/cleaned', exist_ok=True)
os.makedirs('notebooks', exist_ok=True)
os.makedirs('sql', exist_ok=True)
os.makedirs('visuals', exist_ok=True)

url = 'https://raw.githubusercontent.com/Abhijeet107/Electric-Vehicle-Sales-by-State-in-India/main/Electric%20Vehicle%20Sales%20by%20State%20in%20India.csv'
dest = 'data/raw/ev_market_raw.csv'

print(f"Downloading dataset from {url} ...")
urllib.request.urlretrieve(url, dest)
print(f"Successfully downloaded raw dataset to {dest}")
