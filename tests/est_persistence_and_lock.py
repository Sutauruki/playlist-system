import time
import json
from pathlib import Path
from playlist_manager import storage, session
from playlist_manager.playlist import Playlist
from playlist_manager.song import Song

def test_save_load_tmp(tmp_path):
    db = tmp_path / "playlists.json"
    store = {"playlists": {"Demo": [{"name":"A","singer":"X","genre":"G"}]}}
    storage.save_store(store, path=db)
    loaded = storage.load_store(path=db)
    assert "Demo" in loaded["playlists"]
    assert loaded["playlists"]["Demo"][0]["name"] == "A"

def test_session_lock(tmp_path, monkeypatch):
    sess_path = tmp_path / "session.json"
    s = {"failed_attempts": 2, "lock_until": None}
    session.save_session(s, path=sess_path)
    loaded = session.load_session(path=sess_path)
    assert loaded["failed_attempts"] == 2

    # register one more failed attempt to trigger lock
    session.register_failed_attempt(loaded, max_attempts=3, lock_seconds=2)
    loaded2 = session.load_session(path=sess_path)
    assert loaded2.get("lock_until") is not None

    # wait for lock to expire
    time.sleep(3)
    assert not session.is_locked(loaded2)
