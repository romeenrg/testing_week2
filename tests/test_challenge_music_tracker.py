from lib.challenge_music_tracker import *
from lib.challenge_ood_track import *

## As a user I want to add tracks to the music tracker
def test_add_multiple_tracks_to_tracker():
    MP3_player = MusicTracker()
    track1 = Track('Espresso', 'Sabrina Carpenter')
    track2 = Track('Manchild', 'Sabrina Carpenter')
    track3 = Track('wgft', 'Gunna')
    MP3_player.add(track1)
    MP3_player.add(track2)
    MP3_player.add(track3)

    assert MP3_player.list_tracks() == f'You have listened to [(\'Espresso\', \'Sabrina Carpenter\'), (\'Manchild\', \'Sabrina Carpenter\'), (\'wgft\', \'Gunna\')]'

# #As a user I want to remove tracks from the music tracker

def test_remove_track_from_tracker():
    MP3_player = MusicTracker()
    track1 = Track('Espresso', 'Sabrina Carpenter')
    track2 = Track('Manchild', 'Sabrina Carpenter')
    track3 = Track('wgft', 'Gunna')
    MP3_player.add(track1)
    MP3_player.add(track2)
    MP3_player.add(track3)
    MP3_player.remove(track2)
    assert MP3_player.list_tracks() == f'You have listened to [(\'Espresso\', \'Sabrina Carpenter\'), (\'wgft\', \'Gunna\')]'

def test_remove_track_not_on_tracker():
    MP3_player = MusicTracker()
    track1 = Track('Espresso', 'Sabrina Carpenter')
    track2 = Track('Manchild', 'Sabrina Carpenter')
    track3 = Track('wgft', 'Gunna')
    MP3_player.add(track1)
    MP3_player.add(track2)
    MP3_player.add(track3)
    MP3_player.remove(track1)
    assert MP3_player.remove(track1) == 'Track not found'

# # As a user I want to clear the history of the music I have tracked

def test_clear_hist():
    MP3_player = MusicTracker()
    track1 = Track('Espresso', 'Sabrina Carpenter')
    track2 = Track('Manchild', 'Sabrina Carpenter')
    track3 = Track('wgft', 'Gunna')
    MP3_player.add(track1)
    MP3_player.add(track2)
    MP3_player.add(track3)
    MP3_player.clear_hist()
    assert MP3_player.list_tracks() == None

# # As a user I want to know how many tracks I have listened to 

def test_how_many_tracks():
    MP3_player = MusicTracker()
    track1 = Track('Espresso', 'Sabrina Carpenter')
    track2 = Track('Manchild', 'Sabrina Carpenter')
    track3 = Track('wgft', 'Gunna')
    MP3_player.add(track1)
    MP3_player.add(track2)
    MP3_player.add(track3)
    assert MP3_player.track_count() == f'You have listened to 3 song/s'

def test_how_many_tracks_after_removing():
    MP3_player = MusicTracker()
    track1 = Track('Espresso', 'Sabrina Carpenter')
    track2 = Track('Manchild', 'Sabrina Carpenter')
    track3 = Track('wgft', 'Gunna')
    MP3_player.add(track1)
    MP3_player.add(track2)
    MP3_player.add(track3)
    MP3_player.remove(track1)
    assert MP3_player.track_count() == f'You have listened to 2 song/s'

# # As a user I want to know how many times I have listened to a single track

# def test_listened_to_track(): #songname is the key so song name will be replaced if assigned to a new value
    # MP3_player = MusicTracker()
    # track1 = Track('Espresso', 'Sabrina Carpenter')
    # track1 = Track('Espresso', 'Sabrina Carpenter')

    # MP3_player.add(track1)
    # MP3_player.add(track1)

    # assert MP3_player.listened_to(track1) == f'You have listened to this song 2 times'

# # As a user, I want to display the list of tracks in alphabetical order (or reverse) - by their artist or song