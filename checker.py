import requests

def get_status_meaning(code):
    if code == 200:
        return "OK (Site is up)"
    elif code == 301 or code == 302:
        return "Redirected"
    elif code == 403:
        return "Forbidden"
    elif code == 404:
        return "Not Found"
    elif code >= 500:
        return "Server Error"
    else:
        return "Unknown Status"

def check_url(url):
    try:
        response = requests.get(url, timeout=5)
        meaning = get_status_meaning(response.status_code)
        print(f"[UP] {url} -> {response.status_code} ({meaning})")
        return True
    except requests.exceptions.RequestException:
        print(f"[DOWN] {url} -> Not reachable")
        return False

def main():
    up_count = 0
    down_count = 0

    with open("./urls.txt", "r") as file:
        urls = file.readlines()

    print("\nStarting URL Status Check...\n")

    for url in urls:
        url = url.strip()
        if not url:
            continue

        if check_url(url):
            up_count += 1
        else:
            down_count += 1

    print("\nSummary")
    print("-------")
    print(f"Total URLs checked : {len(urls)}")
    print(f"Sites UP           : {up_count}")
    print(f"Sites DOWN         : {down_count}")

if __name__ == "__main__":
    main()
