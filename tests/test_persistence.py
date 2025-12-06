import os
import shutil
import unittest
import tempfile
from pathlib import Path
from playlist_manager.system import PlaylistSystem
from playlist_manager import storage

class TestPersistence(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.mkdtemp()
        self.original_cwd = os.getcwd()
        os.chdir(self.test_dir)

    def tearDown(self):
        os.chdir(self.original_cwd)
        shutil.rmtree(self.test_dir)

    def test_persistence(self):
        # 1. Add Song
        sys = PlaylistSystem()
        sys.add_song("P1", "S1", "A1", "G1")
        
        # Verify file exists
        self.assertTrue(Path("playlists.json").exists())
        
        # Reload
        sys2 = PlaylistSystem()
        self.assertIn("P1", sys2.playlists)
        self.assertEqual(len(sys2.playlists["P1"].songs), 1)
        
        # 2. Rename Playlist
        sys2.rename_playlist("P1", "P2")
        
        sys3 = PlaylistSystem()
        self.assertNotIn("P1", sys3.playlists)
        self.assertIn("P2", sys3.playlists)
        
        # 3. Edit Song
        sys3.edit_song("P2", "S1", "S1_New", "A1", "G1")
        
        sys4 = PlaylistSystem()
        self.assertEqual(sys4.playlists["P2"].songs[0].name, "S1_New")
        
        # 4. Remove Song
        sys4.remove_song("P2", "S1_New")
        
        sys5 = PlaylistSystem()
        self.assertEqual(len(sys5.playlists["P2"].songs), 0)
        
        # 5. Delete Playlist
        sys5.delete_playlist("P2")
        
        sys6 = PlaylistSystem()
        self.assertNotIn("P2", sys6.playlists)

if __name__ == "__main__":
    unittest.main()
