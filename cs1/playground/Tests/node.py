class Node:
    def __init__(self, item, next=None):
        self.item = item 
        self.next = next

class Playlist:
    def __init__(self):
        self.head = None

    def queueSong(self, song):
        #add song to end of playlist
        if self.containsSong(song):
            return False
        new_playlist = Node(song)
        if self.head is None:
            self.head = new_playlist
        else:
            current = self.head

            while current.next is not None:
                current = current.next

            current.next = new_playlist
        return True


    def containsSong(self, song):
        #checks if the song is already in the playlist
        current = self.head
        if self.head is None:
            return False
        while current is not None:
            if current.item == song:
                return True
            current = current.next
        return False

    def removeSong(self, song):
        if not self.containsSong(song):
            return False

        if self.head.item == song:
            self.head = self.head.next
            return True

        previous = self.head
        current = self.head.next

        while current is not None:
            if current.item == song:
                previous.next = current.next
                return True

            previous = current
            current = current.next

        return False



playlist = Playlist()

playlist.queueSong("Amy")
playlist.queueSong("Ben")
playlist.queueSong("Cara")

print(playlist.removeSong("Ben"))  # True
print(playlist.containsSong("Ben"))  # False
print(playlist.containsSong("Cara"))  # True

print(playlist.removeSong("Amy"))  # True
print(playlist.removeSong("Cara"))  # True
print(playlist.removeSong("Cara"))  # False


