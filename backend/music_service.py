import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
from youtubesearchpython import VideosSearch
import requests
import json
from typing import List, Optional, Dict, Any
import asyncio
import httpx
import logging
from .models import Track, Album, Artist, TrackCreate, AlbumCreate, ArtistCreate

logger = logging.getLogger(__name__)

class MusicService:
    def __init__(self):
        # Initialize Spotify client (you'll need to set these environment variables)
        self.spotify_client_id = None  # Set via environment variables
        self.spotify_client_secret = None  # Set via environment variables
        self.spotify = None
        
        # Initialize if credentials are available
        if self.spotify_client_id and self.spotify_client_secret:
            try:
                client_credentials_manager = SpotifyClientCredentials(
                    client_id=self.spotify_client_id,
                    client_secret=self.spotify_client_secret
                )
                self.spotify = spotipy.Spotify(client_credentials_manager=client_credentials_manager)
            except Exception as e:
                logger.warning(f"Failed to initialize Spotify client: {e}")
                
        # YouTube API (optional, for fallback)
        self.youtube_api_key = None  # Set via environment variables

    async def search_tracks(self, query: str, limit: int = 20) -> List[Dict[str, Any]]:
        """Search for tracks using available services."""
        results = []
        
        # If Spotify is available, use it first
        if self.spotify:
            try:
                spotify_results = self.spotify.search(q=query, type='track', limit=limit)
                for track in spotify_results['tracks']['items']:
                    results.append(self._convert_spotify_track(track))
            except Exception as e:
                logger.error(f"Spotify search error: {e}")
        
        # If no Spotify results, use mock data or other services
        if not results:
            results = await self._get_mock_search_results(query, limit)
            
        return results

    async def search_albums(self, query: str, limit: int = 20) -> List[Dict[str, Any]]:
        """Search for albums."""
        results = []
        
        if self.spotify:
            try:
                spotify_results = self.spotify.search(q=query, type='album', limit=limit)
                for album in spotify_results['albums']['items']:
                    results.append(self._convert_spotify_album(album))
            except Exception as e:
                logger.error(f"Spotify album search error: {e}")
        
        if not results:
            results = await self._get_mock_album_results(query, limit)
            
        return results

    async def search_artists(self, query: str, limit: int = 20) -> List[Dict[str, Any]]:
        """Search for artists."""
        results = []
        
        if self.spotify:
            try:
                spotify_results = self.spotify.search(q=query, type='artist', limit=limit)
                for artist in spotify_results['artists']['items']:
                    results.append(self._convert_spotify_artist(artist))
            except Exception as e:
                logger.error(f"Spotify artist search error: {e}")
        
        if not results:
            results = await self._get_mock_artist_results(query, limit)
            
        return results

    async def get_track_youtube_url(self, track_title: str, artist_name: str) -> Optional[str]:
        """Get YouTube URL for a track."""
        try:
            search_query = f"{track_title} {artist_name} audio"
            videos_search = VideosSearch(search_query, limit=1)
            results = videos_search.result()
            
            if results['result']:
                video_id = results['result'][0]['id']
                return f"https://www.youtube.com/watch?v={video_id}"
                
        except Exception as e:
            logger.error(f"YouTube search error: {e}")
            
        return None

    async def get_popular_tracks(self, limit: int = 50) -> List[Dict[str, Any]]:
        """Get popular tracks."""
        if self.spotify:
            try:
                # Get featured playlists and extract tracks
                playlists = self.spotify.featured_playlists(limit=1)
                if playlists['playlists']['items']:
                    playlist_id = playlists['playlists']['items'][0]['id']
                    tracks = self.spotify.playlist_tracks(playlist_id, limit=limit)
                    
                    results = []
                    for item in tracks['items']:
                        if item['track']:
                            results.append(self._convert_spotify_track(item['track']))
                    return results
                    
            except Exception as e:
                logger.error(f"Error getting popular tracks: {e}")
        
        # Return mock popular tracks
        return await self._get_mock_popular_tracks(limit)

    def _convert_spotify_track(self, spotify_track: Dict[str, Any]) -> Dict[str, Any]:
        """Convert Spotify track format to our format."""
        artists = [artist['name'] for artist in spotify_track['artists']]
        artist_name = ', '.join(artists)
        
        return {
            'id': spotify_track['id'],
            'title': spotify_track['name'],
            'artist_name': artist_name,
            'album_name': spotify_track['album']['name'] if spotify_track.get('album') else None,
            'duration': spotify_track['duration_ms'] // 1000,  # Convert to seconds
            'image': spotify_track['album']['images'][0]['url'] if spotify_track.get('album', {}).get('images') else None,
            'preview_url': spotify_track.get('preview_url'),
            'spotify_id': spotify_track['id'],
            'explicit': spotify_track.get('explicit', False),
            'popularity': spotify_track.get('popularity', 0)
        }

    def _convert_spotify_album(self, spotify_album: Dict[str, Any]) -> Dict[str, Any]:
        """Convert Spotify album format to our format."""
        artists = [artist['name'] for artist in spotify_album['artists']]
        artist_name = ', '.join(artists)
        
        return {
            'id': spotify_album['id'],
            'title': spotify_album['name'],
            'artist_name': artist_name,
            'image': spotify_album['images'][0]['url'] if spotify_album.get('images') else None,
            'release_date': spotify_album.get('release_date'),
            'total_tracks': spotify_album.get('total_tracks', 0),
            'spotify_id': spotify_album['id']
        }

    def _convert_spotify_artist(self, spotify_artist: Dict[str, Any]) -> Dict[str, Any]:
        """Convert Spotify artist format to our format."""
        return {
            'id': spotify_artist['id'],
            'name': spotify_artist['name'],
            'image': spotify_artist['images'][0]['url'] if spotify_artist.get('images') else None,
            'genres': spotify_artist.get('genres', []),
            'followers': spotify_artist.get('followers', {}).get('total', 0),
            'spotify_id': spotify_artist['id']
        }

    async def _get_mock_search_results(self, query: str, limit: int) -> List[Dict[str, Any]]:
        """Return mock search results when real APIs are not available."""
        mock_tracks = [
            {
                'id': f'mock_track_{i}',
                'title': f'Mock Track {i} - {query}',
                'artist_name': f'Mock Artist {i}',
                'album_name': f'Mock Album {i}',
                'duration': 180 + (i * 10),
                'image': 'https://images.unsplash.com/photo-1653579657403-25b2695601d4?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2NzR8MHwxfHNlYXJjaHwxfHxhbGJ1bSUyMGNvdmVyc3xlbnwwfHx8YmxhY2t8MTc1Mjk4NzgxMnww&ixlib=rb-4.1.0&q=85',
                'preview_url': None,
                'youtube_url': None,
                'explicit': False,
                'popularity': 70 + i
            }
            for i in range(1, min(limit + 1, 6))
        ]
        return mock_tracks

    async def _get_mock_album_results(self, query: str, limit: int) -> List[Dict[str, Any]]:
        """Return mock album results."""
        mock_albums = [
            {
                'id': f'mock_album_{i}',
                'title': f'Mock Album {i} - {query}',
                'artist_name': f'Mock Artist {i}',
                'image': 'https://images.unsplash.com/photo-1653579656823-307797687591?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2NzR8MHwxfHNlYXJjaHwyfHxhbGJ1bSUyMGNvdmVyc3xlbnwwfHx8YmxhY2t8MTc1Mjk4NzgxMnww&ixlib=rb-4.1.0&q=85',
                'release_date': '2023-01-01',
                'total_tracks': 12 + i,
                'spotify_id': None
            }
            for i in range(1, min(limit + 1, 4))
        ]
        return mock_albums

    async def _get_mock_artist_results(self, query: str, limit: int) -> List[Dict[str, Any]]:
        """Return mock artist results."""
        mock_artists = [
            {
                'id': f'mock_artist_{i}',
                'name': f'Mock Artist {i} - {query}',
                'image': 'https://images.unsplash.com/photo-1521417531039-75e91486cc40?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2Nzd8MHwxfHNlYXJjaHwyfHxtdXNpYyUyMGFydGlzdHxlbnwwfHx8YmxhY2t8MTc1Mjk0NjkxMXww&ixlib=rb-4.1.0&q=85',
                'genres': ['Pop', 'Rock'],
                'followers': 10000 + (i * 1000),
                'spotify_id': None
            }
            for i in range(1, min(limit + 1, 4))
        ]
        return mock_artists

    async def _get_mock_popular_tracks(self, limit: int) -> List[Dict[str, Any]]:
        """Return mock popular tracks."""
        popular_tracks = [
            {
                'id': 'popular_1',
                'title': 'Blinding Lights',
                'artist_name': 'The Weeknd',
                'album_name': 'After Hours',
                'duration': 200,
                'image': 'https://images.unsplash.com/photo-1653579657403-25b2695601d4?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2NzR8MHwxfHNlYXJjaHwxfHxhbGJ1bSUyMGNvdmVyc3xlbnwwfHx8YmxhY2t8MTc1Mjk4NzgxMnww&ixlib=rb-4.1.0&q=85',
                'preview_url': None,
                'youtube_url': None,
                'explicit': False,
                'popularity': 95
            },
            {
                'id': 'popular_2',
                'title': 'Shape of You',
                'artist_name': 'Ed Sheeran',
                'album_name': '÷ (Divide)',
                'duration': 233,
                'image': 'https://images.unsplash.com/photo-1653579656823-307797687591?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2NzR8MHwxfHNlYXJjaHwyfHxhbGJ1bSUyMGNvdmVyc3xlbnwwfHx8YmxhY2t8MTc1Mjk4NzgxMnww&ixlib=rb-4.1.0&q=85',
                'preview_url': None,
                'youtube_url': None,
                'explicit': False,
                'popularity': 92
            },
            {
                'id': 'popular_3',
                'title': 'Don\'t Start Now',
                'artist_name': 'Dua Lipa',
                'album_name': 'Future Nostalgia',
                'duration': 183,
                'image': 'https://images.unsplash.com/photo-1653579656806-b290ca2efd83?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2NzR8MHwxfHNlYXJjaHwzfHxhbGJ1bSUyMGNvdmVyc3xlbnwwfHx8YmxhY2t8MTc1Mjk4NzgxMnww&ixlib=rb-4.1.0&q=85',
                'preview_url': None,
                'youtube_url': None,
                'explicit': False,
                'popularity': 88
            }
        ]
        
        return popular_tracks[:limit]

# Global instance
music_service = MusicService()