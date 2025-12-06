import json
import os
import tempfile
from pathlib import Path

DB_FILE = Path('playlist_manager/.playlist/playlists.json')

def load_store(path: Path = DB_FILE):
    if not path.exists() :
        return {"playlists": {}}
    with open(path, 'r', encoding='utf-8') as f:
        try :
            return json.load(f)
        except Exception :
            #corrupted file
            return {"playlists": {}}

def atomic_write_store(data: str, path: Path) :
    dirpath = path.parent
    fd, tmp = tempfile.mkstemp(dir=dirpath, suffix='.json')
    try :
        with os.fdopen(fd, 'w', encoding='utf-8') as f :
            f.write(data)
        os.replace(tmp, path)
    finally :
        if os.path.exists(tmp) :
            try : 
                os.remove(tmp)
            except OSError :
                pass

def save_store(data: dict, path: Path = DB_FILE) :
    data = json.dumps(data, indent=4, ensure_ascii=False)
    atomic_write_store(data, path)