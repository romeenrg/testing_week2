class MusicTracker():

    def __init__(self):
        self.tracks = {}
        self.count = 0

    def add(self, track):
        self.tracks[track.name] = track.artist       
        self.count = self.count + 1
    def remove(self, track):
        if track.name in self.tracks:
            self.tracks.pop(track.name) 
            self.count = self.count - 1 
        else: 
            return 'Track not found'

    def list_tracks(self):
        if self.tracks:
            return f'You have listened to {list(self.tracks.items())}'
        return None
    

    def clear_hist(self):
        self.tracks = {}

    def track_count(self):
        return f'You have listened to {self.count} song/s'
    
    def sort_tracks(self, keyvalue, option = 'default'):
        pass