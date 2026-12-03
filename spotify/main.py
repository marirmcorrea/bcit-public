from spotify import add_song, record_listen, generate_wrapped


def main():
    songs = [
        {
            "title": "Blinding Lights",
            "artist": "The Weeknd",
            "duration": 200,
            "plays": 5
        },
        {
            "title": "Numb",
            "artist": "Linkin Park",
            "duration": 187,
            "plays": 8
        },
        {
            "title": "Shape of You",
            "artist": "Ed Sheeran",
            "duration": 234,
            "plays": 3
        }
    ]

    while True:
        print("====== SPOTIFY WRAPPED ======\n")
        print("1. Add a song")
        print("2. Record a listen")
        print("3. Generate Spotify Wrapped")
        print("4. Exit\n")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_song(songs)
        elif choice == "2":
            record_listen(songs)
        elif choice == "3":
            generate_wrapped(songs)
        elif choice == "4":
            print("Thanks for using Spotify Wrapped Generator. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 4.\n")


if __name__ == "__main__":
    main()