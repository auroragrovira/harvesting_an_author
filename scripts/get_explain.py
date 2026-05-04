import requests

def get_explain():
    url = "http://sru.k10plus.de/opac-de-627"
    params = {"operation": "explain", "version": "1.1"}
    r = requests.get(url, params=params, timeout=10)
    with open('k10plus_explain.xml', 'w', encoding='utf-8') as f:
        f.write(r.text)

if __name__ == "__main__":
    get_explain()
