from lib.challenge_ood_track import *

## As a user, i want to add a track with the song name
def test_track_add():
    track1 = Track('Dancing Queen', 'ABBA')
    track2 = Track('Espresso', 'Sabrina Carpenter')

    assert track2.get_details() == f'Name: {track2.name} - Artist: {track2.artist}'

## As a user, i want to change the name of the song/artist

def test_change_song():
    track1 = Track('Dancing Queen', 'ABBA')
    track1.update_song('Winner Takes It All')
    assert track1.get_details() == f'Name: {track1.name} - Artist: {track1.artist}'


def test_change_artist():
    track1 = Track('Dancing Queen', 'ABBBA')
    track1.update_artist('ABBA')
    assert track1.get_details() == f'Name: {track1.name} - Artist: {track1.artist}'
    