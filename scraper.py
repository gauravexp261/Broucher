from bs4 import BeautifulSoup
import requests
from urllib.parse import urljoin

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36"
}

def fetch_website_contents(url):
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.content, 'html.parser')
    title = soup.title.string if soup.title else 'No title found'
    if soup.body:
        for irrelevant in soup.body(['script','style','img','input']):
            irrelevant.decompose()
        text = soup.body.get_text(separator = '\n', strip = True)
    else:
        text=''
    return (title + '\n\n' + text)[:5000]


def fetch_website_links(url):
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.content,'html.parser')
    links = [urljoin(url, link.get("href"))
    for link in soup.find_all("a", href=True)
    if not link.get("href").startswith("#")]
    return links
    
