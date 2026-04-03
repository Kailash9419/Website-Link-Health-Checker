from playwright.sync_api import sync_playwright
from urllib.parse import urljoin
from tqdm import tqdm
from colorama import Fore, Style, init
from utils import save_report

init(autoreset=True)


def check_links(base_url):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        print(Fore.CYAN + f"\n🌐 Scanning: {base_url}\n")

        page.goto(base_url, timeout=60000)

        links = page.locator("a")
        count = links.count()

        urls = set()

        # Extract links
        for i in range(count):
            href = links.nth(i).get_attribute("href")

            if href and not href.startswith("#"):
                full_url = urljoin(base_url, href)

                if base_url in full_url:
                    urls.add(full_url)

        print(Fore.YELLOW + f"🔗 Total Unique Links Found: {len(urls)}\n")

        results = []

        # Check links with progress bar
        for link in tqdm(urls, desc="Checking links"):
            try:
                response = page.request.get(link, timeout=5000)

                status = response.status

                if status >= 400:
                    print(Fore.RED + f"❌ {link} -> {status}")
                else:
                    print(Fore.GREEN + f"✅ {link} -> {status}")

                results.append({
                    "url": link,
                    "status": status
                })

            except Exception as e:
                print(Fore.MAGENTA + f"⚠️ Error: {link}")
                results.append({
                    "url": link,
                    "status": "ERROR"
                })

        save_report(results)
        browser.close()