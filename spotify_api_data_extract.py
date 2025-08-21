import json
import boto3
import os
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
from datetime import datetime

def lambda_handler(event, context):

    client_id = os.environ.get('client_id')
    client_secret = os.environ.get('client_secret')

    client_credentials_manager = SpotifyClientCredentials(client_id=client_id, client_secret=client_secret)

    sp = spotipy.Spotify(client_credentials_manager = client_credentials_manager)

    playlist_link = "https://open.spotify.com/playlist/5ABHKGoOzxkaa28ttQV9sE"
    playlist_uri = playlist_link.split('/')[-1].split('?')[0]
    playlist_uri 

    playlist_tracks = sp.playlist_tracks(playlist_uri)

    client = boto3.client('s3')

    filename = "spotify_raw_" + str(datetime.now()) + ".json"

    client.put_object(
        Bucket = "spotify-etl-project-ankur",
        Key = "raw_data/to_processed/" + filename,
        Body = json.dumps(playlist_tracks)

    )
