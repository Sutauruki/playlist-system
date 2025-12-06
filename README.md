# Playlist System

Welcome to your personal Playlist System! This application helps you organize your music collection just like you would with physical binders or digital folders, but with some smart features to keep everything tidy.

## How It Works (The Big Picture)

Imagine this system as a smart library for your music. You start the application, log in with your secure credentials, and then you have full control to create "binders" (playlists) and add "index cards" (songs) to them. The system automatically saves every change you make, so you never lose your work.

## Key Components

### 1. The Manager (System)
Think of this as the librarian. It's the first thing you interact with.
- **Login**: It checks your ID (username and password) to make sure it's really you. You have 3 tries to get it right!
- **Menu**: Once you're in, it gives you a list of options—like adding a song, sorting your lists, or finding duplicates. It directs your request to the right place.

### 2. The Collections (Playlists)
These are your binders. You can have as many as you want, and each one has a name (like "Road Trip" or "Chill Vibes").
- **Organization**: You can rename them, delete them, or sort them alphabetically.
- **Smart Checks**: The system watches out for you. If you try to add a song that's already there, it will warn you so you don't have duplicates cluttering your list.

### 3. The Tracks (Songs)
These are the individual index cards inside your binders.
- **Details**: Each card holds the Song Name, the Singer, and the Genre.
- **Editing**: Made a typo? You can pull out a card and update the details anytime.

### 4. The Vault (Storage)
This is the automatic filing cabinet in the back room.
- **Auto-Save**: Every time you add a song, rename a playlist, or make any change, the system immediately writes it down in a permanent record (`playlists.json`).
- **Safety**: If you close the program and come back later, everything will be exactly where you left it.

## Features at a Glance

- **Add & Edit**: Create new playlists and add songs with artist and genre info.
- **Sort & Shuffle**: Organize your lists alphabetically or mix them up for a random order.
- **Find Duplicates**: The system can scan all your binders to see if you have the same song in multiple places or twice in the same list.
- **Export/Import**: You can save your list to a text file to share with friends, or load a list from a file they sent you.

## How to Run

To start the system, simply run the main application file. Follow the prompts on the screen to log in and start managing your music!
