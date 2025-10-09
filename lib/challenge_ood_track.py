class Track():
    
    def __init__(self, name, artist):
        self.name = name
        self.artist = artist
        self.noof_listen = 1
    def get_details(self):
        return f'Name: {self.name} - Artist: {self.artist}'
    
    def update_song(self, song):
        self.name = song

    def update_artist(self, artist):
        self.artist = artist

    