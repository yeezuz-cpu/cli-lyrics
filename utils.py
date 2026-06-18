import json
import os
import hashlib

CACHE_DIR = os.path.join(os.path.expanduser("~"), ".cli_lyrics_cache")

def _get_cache_path(key):
    if not os.path.exists(CACHE_DIR):
        os.makedirs(CACHE_DIR)
    hash_key = hashlib.md5(key.encode('utf-8')).hexdigest()
    return os.path.join(CACHE_DIR, f"{hash_key}.json")

def cache_get(key):
    path = _get_cache_path(key)
    if os.path.exists(path):
        try:
            with open(path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception:
            return None
    return None

def cache_set(key, data):
    path = _get_cache_path(key)
    try:
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(data, f)
    except Exception:
        pass
