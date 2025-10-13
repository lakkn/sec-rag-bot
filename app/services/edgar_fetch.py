"""EDGAR fetch utilities (stub).

Per spec, we only define signatures and TODOs. No live network calls.
"""

from __future__ import annotations
import requests
from bs4 import BeautifulSoup


def get_latest_10k_html(ticker: str) -> tuple[str, str]:
    """Return (raw_html, source_url) for the latest 10-K for `ticker`.

    TODO: Implement EDGAR primary 10-K HTML discovery and respectful fetching
    using a custom User-Agent per SEC guidelines.
    """
    
    EDGAR_URL = f"https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK={ticker}&type=10-K&dateb=&owner=exclude&count=10"

    headers = {
        'User-Agent': "Lakshay lakshay@gmail.com",
        'Host': 'www.sec.gov'
    }
    
    try: 
        response = requests.get(EDGAR_URL, headers=headers)
        response.raise_for_status()
        print("Request successful")
    except requests.exceptions.RequestException as e:
        print(f"Request failed: {e}")
        raise e
    
    # Extract the HTML for the latest 10-K using BeautifulSoup

    soup = BeautifulSoup(response.text, 'html.parser')
    table =soup.find('table', {'class': 'tableFile2'})
    try:
        row = table.find_all('tr')[1]
        ref = row.find('a', {'id': 'documentsbutton'})
        href = ref['href']
    except IndexError:
        print("Nout Found")

    # Use href to get the HTML for the latest 10-K
    sec_url = "https://www.sec.gov"
    response = requests.get(sec_url + href, headers=headers)
    response.raise_for_status()
    
    soup = BeautifulSoup(response.text, 'html.parser')
    table = soup.find('table', {'class': 'tableFile'})
    try:
        row = table.find_all('tr')[1]
        td = row.find_all('td')[2]
        href = td.find('a')['href']
        href_cleaned = href[8:]
    except IndexError:
        print("Not Found")

    response = requests.get(sec_url + href_cleaned, headers=headers)
    response.raise_for_status()
    
    return response.text, sec_url + href_cleaned

if __name__ == "__main__":
    get_latest_10k_html("HOOD")


