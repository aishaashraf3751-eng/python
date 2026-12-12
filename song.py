class playlist:
    def __init__(self, name, genre):
        self.name = name
        self.genre = genre
        self.songs = []
        print(f"Playlist '{self.name}' of genre '{self.genre}' created.")   

    def add_song(self, song):
        if song == "":
            print("Cannot add an empty song.")
        else:
            self.songs.append(song)
            print(f"Song '{song}' added to playlist '{self.name}'.")

    def remove_song(self, song):
        if song in self.songs:
            self.songs.remove(song)
            print(f"Song '{song}' removed from playlist '{self.name}'.")
        else:
            print(f"Song '{song}' not found in playlist '{self.name}'.")

    def display_songs(self):
        print(f"---{self.name} ({self.genre}),songs: {len(self.songs)}---")
        number = 1
        for song in self.songs:
            print(f"{number}. {song}")
            number += 1

    def __del__(self):
        print(f"Playlist '{self.name}' deleted.")

my_playlist = playlist("Chill Vibes", "Lo-fi")
while True:
    print("\n1. add 2. remove 3. display 4. exit")
    choice = input("Enter your choice: ").strip()
    if choice == "1":
        song = input("Enter the song name to add: ").strip()
        my_playlist.add_song(song)
    elif choice == "2":
        song = input("Enter the song name to remove: ").strip()
        my_playlist.remove_song(song)
    elif choice == "3":
        my_playlist.display_songs()
    elif choice == "4":
        print("Exiting the playlist manager.")
        break
    else:
        print("Invalid choice. Please try again.")

        del my_playlist
        break
else:
        print("please type 1,2,3,4,")
print("program finshed")
