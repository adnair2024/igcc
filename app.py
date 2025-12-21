import gradio as gr
import requests
import time
import random
import string
from wonderwords import RandomWord
from proxy_engine import ProxyEngine

# --- State Management ---
proxy_engine = ProxyEngine()
stop_checking_flag = False

# --- Username Generation ---
def random_username(length):
    """Generates a random alphanumeric username."""
    letters = string.ascii_lowercase + string.digits
    return ''.join(random.choice(letters) for i in range(length))

def word_based_username():
    """Generates a username from random words."""
    r = RandomWord()
    # You can customize this, e.g., using nouns, adjectives, etc.
    return r.word(word_min_length=5, word_max_length=8)

# --- Core Checker Logic ---
def check_username(username):
    """
    Checks the availability of a single Instagram username.
    Returns an HTML string with color-coded results.
    """
    proxy = proxy_engine.get_proxy()
    if not proxy:
        return f"<p style='color: orange;'>No proxy available. Retrying...</p>"

    try:
        with requests.Session() as s:
            s.proxies = {"http": f"http://{proxy}", "https": f"https://{proxy}"}
            s.headers = {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
                "Referer": "https://www.google.com/"
            }
            url = f"https://www.instagram.com/{username}/"
            response = s.get(url, timeout=4)

            if response.status_code == 404:
                return f"<p style='color: green;'>Username '{username}' is available!</p>"
            elif response.status_code == 200:
                return f"<p style='color: red;'>Username '{username}' is taken.</p>"
            else:
                return f"<p style='color: orange;'>Proxy limited (Status: {response.status_code}). Retrying...</p>"
    except requests.exceptions.RequestException:
        return f"<p style='color: orange;'>Proxy error. Retrying...</p>"

# --- Gradio UI and Event Handlers ---
def start_checking(mode, length, current_html):
    """The main loop for generating and checking usernames."""
    global stop_checking_flag
    stop_checking_flag = False
    
    html_accumulator = current_html
    while not stop_checking_flag:
        if mode == "Random":
            username = random_username(length)
        else: # Word-Based
            username = word_based_username()
        
        result_html = check_username(username)
        html_accumulator = result_html + html_accumulator # Prepend new results
        
        yield html_accumulator
        time.sleep(random.uniform(0.8, 1.5)) # Randomized delay

def stop_checking():
    """Stops the checking loop."""
    global stop_checking_flag
    stop_checking_flag = True
    return "Stopping..."

def create_ui():
    with gr.Blocks(title="Instagram Username Checker", theme="gradio/soft") as demo:
        gr.Markdown("# 🚀 Instagram Username Checker")
        gr.Markdown("An automated tool to find available Instagram usernames.")

        with gr.Row():
            with gr.Column(scale=1):
                mode = gr.Radio(["Random", "Word-Based"], label="Generation Mode", value="Random")
                length = gr.Slider(3, 15, value=8, step=1, label="Username Length (for Random mode)")
                start_button = gr.Button("Start Checking", variant="primary")
                stop_button = gr.Button("Stop Checking")
            
            with gr.Column(scale=3):
                output_html = gr.HTML(label="Results")

        start_event = start_button.click(
            fn=start_checking,
            inputs=[mode, length, output_html],
            outputs=output_html
        )
        stop_button.click(
            fn=stop_checking,
            cancels=[start_event] # This will stop the running event
        )
    return demo

if __name__ == "__main__":
    app_ui = create_ui()
    app_ui.launch()
