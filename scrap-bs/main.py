import requests
from bs4 import BeautifulSoup
import csv
import time
import re


domain = 'https://atlas.herzen.spb.ru'
all_persons = []


def get_persons(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    cells = soup.find_all('td', class_='border-t-0 px-6 align-middle border-l-0 border-r-0 text-sm whitespace-nowrap p-4')
    
    results = []
    for cell in cells:
        if cell.a:
            name = cell.a.text.strip()
            url = cell.a['href']
            results.append({
                'name': name,
                'url': url
            })
    return results

def get_person_details(profile_url):
    response = requests.get(profile_url)
    soup = BeautifulSoup(response.text, 'html.parser')
    
    email = ""
    phone = ""
    
    data = soup.find_all('h1', class_="text-m")
    for info in data:
        info_text = info.text.strip()
        if "@" in info_text:
            email = info_text
        else:
            phone = info_text

    return {"email": email, "phone": phone}

def write_csv(data, path="some_csv"):
    with open(path, 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ["FullName", "Email", "Phone-number", "Profile"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for row in data:
            writer.writerow(row)


for i in range(1, 11):
    url = f'{domain}/teachers?page={i}'
    results = get_persons(url)
    print(f"Страница {i}: {len(results)}")
    for person in results:
        res = get_person_details(person["url"])
        row = {
            "FullName": person["name"],
            "Email": res["email"],
            "Phone-number": res["phone"],
            "Profile": person["url"]
        }
        all_persons.append(row)


write_csv(data=all_persons)