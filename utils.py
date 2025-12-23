def detect_filename_from_url(url: str) -> str:
    import urllib.parse
    path = urllib.parse.urlparse(url).path
    if not path:
        return "file.txt"
    name = path.split('/')[-1]
    return name or "file.txt"
