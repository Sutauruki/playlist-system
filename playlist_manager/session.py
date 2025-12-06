import json
import time
from pathlib import Path

SESSION_FILE = Path('playlist_manager/.session/session.json')

def load_session (path: Path = SESSION_FILE) :
    if not path.exists() :
        return {"failed_attempts": 0, "lock_until": None}
    try :
        with open(path, "r", encoding="utf-8") as f :
            return json.load(f)
    except Exception :
        return {"failed_attempts": 0, "lock_until": None}

def save_session(data: dict, path: Path = SESSION_FILE) :
    with open(path, "w", encoding="utf-8") as f :
        json.dump(data, f, indent=4, ensure_ascii=False)

def is_locked(sess: dict) :
    lock_until = sess.get("lock_until")
    if lock_until is None :
        return False
    return time.time() < lock_until

def remaining_lock_seconds(sess: dict) :
    lock_until = sess.get("lock_until")
    if lock_until is None:
        return 0
    rem = lock_until - time.time()
    return int(rem) if rem > 0 else 0

def register_failed_attempt(sess: dict, max_attempts=3, lock_seconds=300):
    sess["failed_attempts"] = sess.get("failed_attempts", 0) + 1
    if sess["failed_attempts"] >= max_attempts:
        sess["lock_until"] = time.time() + lock_seconds
        sess["failed_attempts"] = 0
    save_session(sess)
    return sess

def reset_session(sess: dict):
    sess["failed_attempts"] = 0
    sess["lock_until"] = None
    save_session(sess)
    return sess