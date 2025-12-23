import urllib.request
from urllib.error import URLError, HTTPError
import os

def fetch_text_from_url(url: str, timeout: int = 10) -> str:
    try:
        with urllib.request.urlopen(url, timeout=timeout) as resp:
            raw = resp.read()
            text = raw.decode('utf-8', errors='replace')
            return text
    except HTTPError as e:
        raise RuntimeError(f"HTTP error {e.code}: {e.reason}")
    except URLError as e:
        raise RuntimeError(f"Network error: {e.reason}")
    except Exception as e:
        raise RuntimeError(f"Ошибка при загрузке: {e}")

def is_probably_python(filename: str, content: str) -> bool:
    ext = os.path.splitext(filename)[1].lower()
    if ext == '.py':
        return True
    if any(k in content for k in ('def ', 'import ', 'class ', '__init__', 'if __name__')):
        return True
    return False
