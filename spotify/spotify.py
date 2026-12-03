def add_song(songs):
    title = input("Enter song title: ").strip()
    artist = input("Enter artist: ").strip()
    
    minutes = int(input("Enter duration (minutes): "))
    seconds = int(input("Enter duration (seconds): "))
    total_duration = (minutes * 60) + seconds

    new_song = {
        "title": title,
        "artist": artist,
        "duration": total_duration,
        "plays": 0
    }
    
    songs.append(new_song)
    print(f"'{title}' by {artist} added to your library!\n")


def record_listen(songs):
    if not songs:
        print("Your library is empty. Add a song first!\n")
        return

    search_title = input("Enter song title to record a listen: ").strip()
    
    for song in songs:
        # .lower() makes the search case-insensitive
        if song["title"].lower() == search_title.lower():
            song["plays"] += 1
            print(f"Recorded a listen for '{song['title']}'. Total plays: {song['plays']}\n")
            return
            
    print(f"Error: '{search_title}' was not found in your library.\n")


def generate_wrapped(songs):
    print("\n========== YOUR SPOTIFY WRAPPED ==========\n")
    
    # Edge case 1: Empty library
    if not songs:
        print("Your library is empty! Add some songs and start listening.")
        print("\n==========================================\n")
        return

    total_songs = len(songs)
    total_plays = 0
    total_seconds = 0
    most_played = songs[0]

    for song in songs:
        total_plays += song["plays"]
        total_seconds += song["duration"] * song["plays"]
        
        if song["plays"] > most_played["plays"]:
            most_played = song

    total_minutes = total_seconds // 60

    print(f"Total Songs: {total_songs}")
    print(f"Total Plays: {total_plays}")
    print(f"Total Listening Time: {total_minutes} minutes\n")

    if total_plays == 0:
        print("Your Most Played Song:\nNone yet — go listen to some music!")
    else:
        print("Your Most Played Song:")
        print(f"{most_played['title']} - {most_played['artist']} ({most_played['plays']} plays)")

    print("\n==========================================\n")