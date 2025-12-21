# Instagram Username Claimer/Checker

## Project Overview

This project is an advanced, automated tool meticulously engineered to check the availability of Instagram usernames. It combines the power of **Flask** for robust backend logic, **Gradio** for an intuitive and interactive user interface, and a sophisticated, dynamic proxy rotation engine. This architecture is specifically designed to effectively bypass Instagram's stringent rate limits and anti-bot protections, enabling continuous and reliable username availability checks.

## Core Features

Our tool is equipped with a suite of powerful features designed for efficiency and flexibility:

*   **Infinite Generation**: Utilizes Python generator functions to enable continuous username checking without exhausting system memory, ensuring an uninterrupted operation.
*   **Multi-Mode Generation**:
    *   **Random**: Generates alphanumeric strings of customizable lengths, perfect for exploring a wide range of short, random usernames.
    *   **Word-Based**: Leverages dictionary-accurate words for "OG" (Original Gangster) username hunting, allowing users to discover meaningful and desirable handles.
*   **Visual Status**: Provides real-time, color-coded results directly in the UI. Green indicates an "Available" username, while Red signifies a "Taken" username, offering immediate visual feedback.
*   **Proxy Resilience**: Features an automated system for scraping and rotating free proxies, enhancing the tool's ability to withstand and adapt to Instagram's bot detection mechanisms.

## Technical Architecture

The system is thoughtfully divided into several interconnected components to ensure robust performance and maintainability:

### A. The Backend (Flask & Logic)

The Flask backend is the operational core, managing the application's state and its interactions with the external web.

*   **Generation Engine**: Employs `itertools` and `random` to efficiently yield strings, preventing memory exhaustion even during prolonged operations.
*   **Request Handler**: Meticulously mimics legitimate browser behavior by using custom HTTP headers (including diverse User-Agents) and session cookies to appear as a regular user.
*   **The Proxy Manager**: An intelligent module that scrapes proxy lists from popular sources like `free-proxy-list.net` or `sslproxies.org`. It then maintains a rigorously validated queue of IP addresses, ready for rotation.

### B. The Frontend (Gradio)

Gradio serves as the intuitive control panel, providing an easy-to-use interface for all functionalities.

*   **Inputs**: Features `gr.Slider` for adjusting username length, `gr.Radio` for selecting generation modes (Random or Word-Based), and a `gr.Button` to effortlessly start or stop the checking loop.
*   **Output**: Utilizes `gr.HTML` to display a dynamic, scrolling feed of real-time, color-coded results, offering a clear overview of username availability.

## Proxy Rotation & Anti-Detection

Instagram's sophisticated bot detection systems are a significant challenge. Our tool implements a multi-layered strategy to circumvent these measures:

*   **Scraping**: Automatically fetches a fresh list of HTTPS-enabled proxies from reputable sources.
*   **Validation**: Each scraped proxy is rigorously tested against `https://httpbin.org/ip` to confirm its functionality and anonymity before being added to the active pool.
*   **Rotation**: Every single request to Instagram utilizes a new proxy from an `itertools.cycle` pool, ensuring no single IP address is overused.
*   **Error Handling (429)**: If a proxy encounters a "Too Many Requests" (HTTP 429) status code, it is immediately flagged, discarded from the current session, and the check is retried with the next available proxy.

### Request Masking

To avoid "Shadow-blocks" and maintain stealth, the tool employs advanced request masking techniques:

*   **User-Agent Rotation**: A dynamic list of over 50 real-world browser User-Agent strings is rotated with each request, making it difficult for Instagram to identify automated traffic.
*   **Referer Spoofing**: HTTP headers are configured to include `Referer: https://www.google.com/`, simulating traffic originating from a legitimate search engine.
*   **Randomized Jitter**: Small, randomized sleep intervals (e.g., `random.uniform(0.5, 2.0)` seconds) are introduced between requests. This simulates human browsing patterns, preventing algorithmic detection based on predictable request timing.

## Logical Implementation (Plain Text Logic)

The core logic for checking username availability is as follows:

1.  **Construct URL**: For each username, the function constructs a direct URL: `https://www.instagram.com/{username}/`.
2.  **Initiate GET Request**: A `GET` request is sent to this URL via the **Proxy Manager**, ensuring it goes through a validated, rotated proxy.
3.  **Interpret Response**:
    *   If the server responds with a **404 Status Code (Not Found)**, the function interprets this as an "Available" result. The output string is then formatted in **Green HTML**.
    *   If the server responds with a **200 Status Code (OK)**, it indicates that a profile exists at that URL, meaning the username is "Taken". The result is formatted in **Red HTML**.
    *   If the server returns a **429 Status Code (Too Many Requests)**, the system identifies a rate limit enforcement. The current proxy is immediately discarded, and the username check is retried with the next proxy in the rotation queue to minimize downtime.

## Technology Stack & Dependency Documentation

### 1. Core Frameworks

*   **Flask (Python)**: Serves as the robust backend server, handling API routing, managing the proxy pool's lifecycle, and maintaining the state of generator threads.
*   **Gradio**: Used for building the high-level web interface, enabling "Blocks" layouts, real-time HTML rendering for status updates, and providing event listeners for "Start/Stop" functionality.

### 2. Networking & Automation

*   **Requests Library**: The primary engine for sending HTTP GET requests to Instagram, configured with custom timeouts and session handling for browser-like behavior.
*   **BeautifulSoup4**: Essential for the "Scraper" module, parsing HTML from public proxy directories to dynamically extract IP addresses and port numbers.
*   **Urllib3**: A lower-level library used to manage connection pools and suppress SSL warnings often encountered with low-quality free proxies.

### 3. Concurrency & Logic

*   **Itertools (Cycle)**: A built-in Python module creating an infinite iterator for the proxy list, ensuring a continuous supply of IP addresses.
*   **Concurrent.Futures (ThreadPoolExecutor)**: Facilitates multi-threading, allowing simultaneous username verification without blocking the main Gradio UI thread.
*   **Random & String**: Core libraries for the "Random Mode" generator, used to create unique alphanumeric combinations based on user-defined length constraints.

### 4. Linguistic Assets (Word Mode)

*   **Wonderwords**: A Python library generating real English dictionary words, supporting filtering by "Parts of Speech" (e.g., nouns) for more aesthetic "OG" usernames.
*   **NLTK (Optional)**: The Natural Language Toolkit for advanced filtering by word lengths or syllable counts, aiding in finding "cleaner" names.

### 5. Security & Bypass Tools

*   **Fake-UserAgent**: A helper library providing an updated database of real-world browser headers, crucial for masquerading Python script requests as legitimate browser traffic.
*   **HTTP/S Proxies**: The system's lifeblood, requiring proxies supporting SSL/TLS (Port 443) as Instagram is exclusively served over HTTPS.

### 6. Development Environment

*   **Python 3.10+**: Required for modern type hinting and asynchronous support.
*   **Virtualenv**: Highly recommended for isolating dependencies and preventing version conflicts.

## Installation

To set up and run the Instagram Username Claimer/Checker, follow these steps:

1.  **Clone the Repository**:
    ```bash
    git clone https://github.com/your-username/instagram-claimer-checker.git
    cd instagram-claimer-checker
    ```

2.  **Create a Virtual Environment** (Recommended):
    ```bash
    python3 -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **NLTK Data Download** (if using NLTK for advanced word mode):
    If you plan to use the NLTK features in "Word Mode," you might need to download specific NLTK data. You can do this within a Python interpreter:
    ```python
    import nltk
    nltk.download('words')
    nltk.download('punkt')
    # You might need other NLTK data depending on specific features used by 'Wonderwords' or custom NLTK usage.
    ```

## Usage

After installation, you can start the application:

```bash
python app.py
```

This will launch the Gradio interface, typically accessible via a local URL (e.g., `http://127.0.0.1:7860`). Open this URL in your web browser to interact with the tool.

### Interface Controls:

*   **Username Length Slider**: Adjust the desired length for randomly generated usernames.
*   **Mode Selection**: Choose between "Random" or "Word-Based" generation.
*   **Start/Stop Button**: Initiate or halt the username checking process.
*   **Results Feed**: Observe the real-time, color-coded output of available (Green) and taken (Red) usernames.

## Contributing

We welcome contributions! If you have suggestions for improvements, new features, or bug fixes, please follow these steps:

1.  Fork the repository.
2.  Create a new branch (`git checkout -b feature/your-feature-name`).
3.  Make your changes.
4.  Commit your changes (`git commit -m 'Add new feature'`).
5.  Push to the branch (`git push origin feature/your-feature-name`).
6.  Open a Pull Request.

## License

This project is open-source and available under the MIT License. See the `LICENSE` file for more details.