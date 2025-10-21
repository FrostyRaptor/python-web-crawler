from urllib.parse import urlparse

def normalize_url(url):
    if url[-1] == "/":
        url = url[:-1]
    parsed_url = urlparse(url)
    return f"{parsed_url.netloc}{parsed_url.path}"