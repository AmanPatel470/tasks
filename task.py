import requests
from bs4 import BeautifulSoup
import json

def scrape_olx_car_covers():
    url = "https://www.olx.in/items/q-car-cover"
    
    response = requests.get(url)
    
    if response.status_code == 200:
        soup = BeautifulSoup(response.content, 'html.parser')
        
        results = soup.find_all('div', class_='_3b3o3')
        
        scraped_data = []
        for result in results:
            try:
                title = result.find('span', class_='_2tW6z').text.strip()
                price = result.find('span', class_='_89yzn').text.strip()
                link = result.find('a')['href']
                
                scraped_data.append({
                    'title': title,
                    'price': price,
                    'link': f"https://www.olx.in{link}"
                })
            except AttributeError:
                continue
        
        print(json.dumps(scraped_data, indent=4))
        
        with open('olx_car_covers.json', 'w') as f:
            json.dump(scraped_data, f, indent=4)

    else:
        print(f"Failed to retrieve the page. Status code: {response.status_code}")

if __name__ == "__main__":
    scrape_olx_car_covers()