import itertools
import threading
import time
from .scraper import scrape_proxies
from .validator import validate_proxies

class ProxyEngine:
    def __init__(self, refresh_interval_minutes=15):
        self.proxies = []
        self.proxy_cycler = itertools.cycle(self.proxies)
        self.lock = threading.Lock()
        self.refresh_interval = refresh_interval_minutes * 60
        self._populate_proxies()

        self.refresh_thread = threading.Thread(target=self._refresh_proxies_periodically, daemon=True)
        self.refresh_thread.start()

    def _populate_proxies(self):
        print("Scraping and validating proxies...")
        scraped_proxies = scrape_proxies()
        if not scraped_proxies:
            print("Failed to scrape any proxies.")
            return

        print(f"Scraped {len(scraped_proxies)} proxies. Now validating...")
        valid_proxies = validate_proxies(scraped_proxies)
        
        with self.lock:
            if valid_proxies:
                self.proxies = valid_proxies
                self.proxy_cycler = itertools.cycle(self.proxies)
                print(f"Successfully populated with {len(self.proxies)} valid proxies.")
            else:
                print("No valid proxies found after validation.")


    def get_proxy(self):
        """
        Returns the next available proxy from the list.
        """
        with self.lock:
            try:
                return next(self.proxy_cycler)
            except StopIteration:
                return None

    def _refresh_proxies_periodically(self):
        """
        Periodically refreshes the list of proxies.
        """
        while True:
            time.sleep(self.refresh_interval)
            print("Refreshing proxy list...")
            self._populate_proxies()

if __name__ == "__main__":
    engine = ProxyEngine(refresh_interval_minutes=0.2) # Refresh every 12 seconds for testing
    
    try:
        for i in range(20):
            proxy = engine.get_proxy()
            if proxy:
                print(f"Request {i+1}: Using proxy {proxy}")
            else:
                print(f"Request {i+1}: No proxy available.")
            time.sleep(1)
            
    except KeyboardInterrupt:
        print("Stopping test.")

    # The script will hang here if the main thread is done but the daemon is not stopped
    # In a real app, the main thread would keep running (e.g., the Flask server)
    print("Main application finished.")
