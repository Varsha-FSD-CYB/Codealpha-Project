import requests
import re

main_url = input("Enter a webpage URL: ").strip()

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
}

try:
    response = requests.get(main_url, headers=headers, timeout=10)
    response.raise_for_status()
    html = response.text

    links = re.findall(r'href=["\'](.*?)["\']', html, re.IGNORECASE)
    links = list(set(links))

    print("Total links found:", len(links))

    results = []
    count = 0

    for link in links:
        if count == 10:   # ✅ limit to first 10 valid links
            break

        if link == "" or link.startswith("#") or link.startswith("javascript"):
            continue

        # Convert relative to full link
        if link.startswith("/"):
            full_link = main_url.rstrip("/") + link
        elif link.startswith("http"):
            full_link = link
        else:
            continue

        try:
            page = requests.get(full_link, headers=headers, timeout=10)
            page.raise_for_status()

            match = re.search(r"<title>(.*?)</title>", page.text, re.IGNORECASE | re.DOTALL)

            if match:
                title = match.group(1).strip()
            else:
                title = "Title not found"

            results.append(f"{title} --> {full_link}")
            print("Scraped:", full_link)

        except:
            results.append(f"Failed to scrape --> {full_link}")
            print("Failed:", full_link)

        count += 1

    with open("all_link_titles.txt", "w", encoding="utf-8") as file:
        for line in results:
            file.write(line + "\n")

    print("\nSaved output in all_link_titles.txt")

except Exception as e:
    print("Main page error:", e)
