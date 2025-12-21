import requests
from concurrent.futures import ThreadPoolExecutor, as_completed

def validate_proxy(proxy):
    """
    Validates a single proxy.

    Args:
        proxy: The proxy to validate in the format "ip:port".

    Returns:
        The proxy if it's valid, None otherwise.
    """
    url = "https://httpbin.org/ip"
    proxies = {
        "http": f"http://{proxy}",
        "https": f"https://{proxy}",
    }
    try:
        response = requests.get(url, proxies=proxies, timeout=3)
        response.raise_for_status()
        return proxy
    except requests.exceptions.RequestException:
        return None

def validate_proxies(proxies, max_workers=10):
    """
    Validates a list of proxies in parallel.

    Args:
        proxies: A list of proxies to validate.
        max_workers: The maximum number of threads to use.

    Returns:
        A list of valid proxies.
    """
    valid_proxies = []
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        future_to_proxy = {executor.submit(validate_proxy, proxy): proxy for proxy in proxies}
        for future in as_completed(future_to_proxy):
            result = future.result()
            print(".", end="", flush=True)
            if result:
                print(f" {result} ", end="", flush=True)
                valid_proxies.append(result)
    print() # for a new line after validation is complete
    return valid_proxies

if __name__ == "__main__":
    from .scraper import scrape_proxies
    # Example usage with the scraper
    print("Scraping proxies to test validation...")
    scraped_proxies = scrape_proxies()

    if scraped_proxies:
        print(f"Scraped {len(scraped_proxies)} proxies. Now validating...")
        valid_proxies = validate_proxies(scraped_proxies)

        if valid_proxies:
            print(f"Found {len(valid_proxies)} valid proxies:")
            for proxy in valid_proxies:
                print(proxy)
        else:
            print("No valid proxies found from the scraped list.")
    else:
        print("Failed to scrape any proxies for validation testing.")

