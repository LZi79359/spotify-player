# code the spotify interactions
import spotipy
from spotipy.oauth2 import SpotifyOAuth
import os

# setting up spotipy with app created from spotify developer dashboard
spotify = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id=os.environ.get("SPOTIFY_CLIENT_ID"),
    client_secret=os.environ.get("SPOTIFY_CLIENT_SECRET"),
    redirect_uri=os.environ.get("SPOTIFY_REDIRECT_URI"),
    scope="user-read-playback-state,user-modify-playback-state,user-read-currently-playing"
))

#gets information on the song that is currently playing
def UpdateTrack():
        # getting currently playing song
        track = spotify.current_user_playing_track()['item'];

        # distributing information about returned track if a track is currently playing
        if track:   
            song_name = track['name']
            song_artist_list = track['artists']
            song_artists = ', '.join(artist['name'] for artist in song_artist_list)
            song_album_image = track['album']['images'][0]['url']

            return song_name, song_artists, song_album_image

# playback controls
def pause_play():
    if spotify.current_playback()['is_playing']:
        spotify.pause_playback()
    else:
        spotify.start_playback()

def play_next():
    spotify.next_track()

def play_prev():
    spotify.previous_track()

def volume_change(volume_percent):
    spotify.volume(volume_percent)

