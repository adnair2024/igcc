import requests
from bs4 import BeautifulSoup

def scrape_proxies():
    """
    Scrapes proxies from a list of URLs.

    Returns:
        A list of proxies in the format "ip:port".
    """
    proxy_sources = [
        "https://www.sslproxies.org/",
        "http://free-proxy-list.net/"
    ]
    
    all_proxies = []
    for url in proxy_sources:
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
        except requests.exceptions.RequestException as e:
            print(f"Error fetching proxy page {url}: {e}")
            continue

        soup = BeautifulSoup(response.content, "html.parser")
        table = soup.find("table", class_="table-striped")
        if not table:
            continue
        
        tbody = table.find("tbody")
        if not tbody:
            continue

        for row in tbody.find_all("tr"):
            cols = row.find_all("td")
            if len(cols) >= 2:
                ip = cols[0].text.strip()
                port = cols[1].text.strip()
                all_proxies.append(f"{ip}:{port}")
                
    return list(set(all_proxies)) # Return unique proxies

if __name__ == "__main__":
    proxies = scrape_proxies()
    if proxies:
        print(f"Successfully scraped {len(proxies)} unique proxies.")
        # Print a small sample
        for proxy in proxies[:10]:
            print(proxy)
    else:
        print("Failed to scrape any proxies.")
