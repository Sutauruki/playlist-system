"""Song entity representing a single track and its metadata."""

class Song:
    """Simple data holder for song name, singer, and genre."""

    def __init__(self, name, singer, genre):
        """Initialize a song with its name, singer, and genre."""
        self.name = name
        self.singer = singer
        self.genre = genre

    def __str__(self):
        """Human-readable representation of the song."""
        return f"{self.name} by {self.singer} ({self.genre})"

    def to_dict(self) :
        """Convert the song object to a dictionary."""
        return {
            "name": self.name, 
            "singer": self.singer, 
            "genre": self.genre
        }

    @classmethod
    def from_dict(cls, d) :
        return cls(name=d.get("name", "").strip(), 
                singer=d.get("singer", "").strip(), 
                genre=d.get("genre", "").strip())
