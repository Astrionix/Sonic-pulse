#!/usr/bin/env python3
"""
Seed script to populate the SonicPulse database with initial data.
"""
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv
from pathlib import Path
from datetime import datetime
from models import Track, Album, Artist, Playlist, User, PlaylistType

# Load environment
ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

async def seed_database():
    """Seed the database with initial data."""
    # Connect to MongoDB
    mongo_url = os.environ['MONGO_URL']
    client = AsyncIOMotorClient(mongo_url)
    db = client[os.environ['DB_NAME']]
    
    print("🎵 Seeding SonicPulse database...")
    
    # Clear existing data
    print("🗑️  Clearing existing data...")
    await db.tracks.delete_many({})
    await db.albums.delete_many({})
    await db.artists.delete_many({})
    await db.playlists.delete_many({})
    
    # Create artists
    print("🎤 Creating artists...")
    artists_data = [
        {
            "id": "artist_1",
            "name": "The Weeknd",
            "bio": "Canadian singer, songwriter, and record producer",
            "image": "https://images.unsplash.com/photo-1521417531039-75e91486cc40?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2Nzd8MHwxfHNlYXJjaHwyfHxtdXNpYyUyMGFydGlzdHxlbnwwfHx8YmxhY2t8MTc1Mjk0NjkxMXww&ixlib=rb-4.1.0&q=85",
            "genres": ["Pop", "R&B", "Electronic"],
            "followers": 85000000,
            "verified": True
        },
        {
            "id": "artist_2",
            "name": "Ed Sheeran",
            "bio": "English singer-songwriter and guitarist",
            "image": "https://images.unsplash.com/photo-1543510616-a4025b9c1434?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2Nzd8MHwxfHNlYXJjaHwzfHxtdXNpYyUyMGFydGlzdHxlbnwwfHx8YmxhY2t8MTc1Mjk0NjkxMXww&ixlib=rb-4.1.0&q=85",
            "genres": ["Pop", "Folk", "Acoustic"],
            "followers": 78000000,
            "verified": True
        },
        {
            "id": "artist_3",
            "name": "Dua Lipa",
            "bio": "English singer and songwriter",
            "image": "https://images.unsplash.com/photo-1521417531039-75e91486cc40?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2Nzd8MHwxfHNlYXJjaHwyfHxtdXNpYyUyMGFydGlzdHxlbnwwfHx8YmxhY2t8MTc1Mjk0NjkxMXww&ixlib=rb-4.1.0&q=85",
            "genres": ["Pop", "Dance", "Electronic"],
            "followers": 65000000,
            "verified": True
        },
        {
            "id": "artist_4",
            "name": "Harry Styles",
            "bio": "English singer, songwriter, and actor",
            "image": "https://images.unsplash.com/photo-1533174072545-7a4b6ad7a6c3?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2Nzd8MHwxfHNlYXJjaHwxfHxtdXNpYyUyMGFydGlzdHxlbnwwfHx8YmxhY2t8MTc1Mjk0NjkxMXww&ixlib=rb-4.1.0&q=85",
            "genres": ["Pop", "Rock", "Folk"],
            "followers": 45000000,
            "verified": True
        },
        {
            "id": "artist_5",
            "name": "Olivia Rodrigo",
            "bio": "American singer-songwriter and actress",
            "image": "https://images.unsplash.com/photo-1521417531039-75e91486cc40?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2Nzd8MHwxfHNlYXJjaHwyfHxtdXNpYyUyMGFydGlzdHxlbnwwfHx8YmxhY2t8MTc1Mjk0NjkxMXww&ixlib=rb-4.1.0&q=85",
            "genres": ["Pop", "Alternative", "Rock"],
            "followers": 35000000,
            "verified": True
        },
        {
            "id": "artist_6",
            "name": "Billie Eilish",
            "bio": "American singer and songwriter",
            "image": "https://images.unsplash.com/photo-1543510616-a4025b9c1434?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2Nzd8MHwxfHNlYXJjaHwzfHxtdXNpYyUyMGFydGlzdHxlbnwwfHx8YmxhY2t8MTc1Mjk0NjkxMXww&ixlib=rb-4.1.0&q=85",
            "genres": ["Pop", "Electronic", "Alternative"],
            "followers": 70000000,
            "verified": True
        }
    ]
    
    for artist_data in artists_data:
        artist = Artist(**artist_data)
        await db.artists.insert_one(artist.dict())
    
    # Create albums
    print("💿 Creating albums...")
    albums_data = [
        {
            "id": "album_1",
            "title": "After Hours",
            "artist_id": "artist_1",
            "artist_name": "The Weeknd",
            "image": "https://images.unsplash.com/photo-1653579657403-25b2695601d4?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2NzR8MHwxfHNlYXJjaHwxfHxhbGJ1bSUyMGNvdmVyc3xlbnwwfHx8YmxhY2t8MTc1Mjk4NzgxMnww&ixlib=rb-4.1.0&q=85",
            "release_date": datetime(2020, 3, 20),
            "genres": ["Pop", "R&B"],
            "total_tracks": 14
        },
        {
            "id": "album_2",
            "title": "÷ (Divide)",
            "artist_id": "artist_2",
            "artist_name": "Ed Sheeran",
            "image": "https://images.unsplash.com/photo-1653579656823-307797687591?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2NzR8MHwxfHNlYXJjaHwyfHxhbGJ1bSUyMGNvdmVyc3xlbnwwfHx8YmxhY2t8MTc1Mjk4NzgxMnww&ixlib=rb-4.1.0&q=85",
            "release_date": datetime(2017, 3, 3),
            "genres": ["Pop", "Folk"],
            "total_tracks": 16
        },
        {
            "id": "album_3",
            "title": "Future Nostalgia",
            "artist_id": "artist_3",
            "artist_name": "Dua Lipa",
            "image": "https://images.unsplash.com/photo-1653579656806-b290ca2efd83?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2NzR8MHwxfHNlYXJjaHwzfHxhbGJ1bSUyMGNvdmVyc3xlbnwwfHx8YmxhY2t8MTc1Mjk4NzgxMnww&ixlib=rb-4.1.0&q=85",
            "release_date": datetime(2020, 3, 27),
            "genres": ["Pop", "Dance"],
            "total_tracks": 11
        },
        {
            "id": "album_4",
            "title": "Fine Line",
            "artist_id": "artist_4",
            "artist_name": "Harry Styles",
            "image": "https://images.unsplash.com/photo-1533174072545-7a4b6ad7a6c3?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2Nzd8MHwxfHNlYXJjaHwxfHxtdXNpYyUyMGFydGlzdHxlbnwwfHx8YmxhY2t8MTc1Mjk0NjkxMXww&ixlib=rb-4.1.0&q=85",
            "release_date": datetime(2019, 12, 13),
            "genres": ["Pop", "Rock"],
            "total_tracks": 12
        },
        {
            "id": "album_5",
            "title": "SOUR",
            "artist_id": "artist_5",
            "artist_name": "Olivia Rodrigo",
            "image": "https://images.unsplash.com/photo-1521417531039-75e91486cc40?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2Nzd8MHwxfHNlYXJjaHwyfHxtdXNpYyUyMGFydGlzdHxlbnwwfHx8YmxhY2t8MTc1Mjk0NjkxMXww&ixlib=rb-4.1.0&q=85",
            "release_date": datetime(2021, 5, 21),
            "genres": ["Pop", "Alternative"],
            "total_tracks": 11
        },
        {
            "id": "album_6",
            "title": "Happier Than Ever",
            "artist_id": "artist_6",
            "artist_name": "Billie Eilish",
            "image": "https://images.unsplash.com/photo-1543510616-a4025b9c1434?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2Nzd8MHwxfHNlYXJjaHwzfHxtdXNpYyUyMGFydGlzdHxlbnwwfHx8YmxhY2t8MTc1Mjk0NjkxMXww&ixlib=rb-4.1.0&q=85",
            "release_date": datetime(2021, 7, 30),
            "genres": ["Pop", "Electronic"],
            "total_tracks": 16
        }
    ]
    
    for album_data in albums_data:
        album = Album(**album_data)
        await db.albums.insert_one(album.dict())
    
    # Create tracks
    print("🎵 Creating tracks...")
    tracks_data = [
        {
            "id": "track_1",
            "title": "Blinding Lights",
            "artist_id": "artist_1",
            "artist_name": "The Weeknd",
            "album_id": "album_1",
            "album_name": "After Hours",
            "duration": 200,
            "image": "https://images.unsplash.com/photo-1653579657403-25b2695601d4?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2NzR8MHwxfHNlYXJjaHwxfHxhbGJ1bSUyMGNvdmVyc3xlbnwwfHx8YmxhY2t8MTc1Mjk4NzgxMnww&ixlib=rb-4.1.0&q=85",
            "genres": ["Pop", "R&B"],
            "popularity": 95,
            "track_number": 2
        },
        {
            "id": "track_2",
            "title": "Shape of You",
            "artist_id": "artist_2",
            "artist_name": "Ed Sheeran",
            "album_id": "album_2",
            "album_name": "÷ (Divide)",
            "duration": 233,
            "image": "https://images.unsplash.com/photo-1653579656823-307797687591?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2NzR8MHwxfHNlYXJjaHwyfHxhbGJ1bSUyMGNvdmVyc3xlbnwwfHx8YmxhY2t8MTc1Mjk4NzgxMnww&ixlib=rb-4.1.0&q=85",
            "genres": ["Pop", "Folk"],
            "popularity": 92,
            "track_number": 4
        },
        {
            "id": "track_3",
            "title": "Don't Start Now",
            "artist_id": "artist_3",
            "artist_name": "Dua Lipa",
            "album_id": "album_3",
            "album_name": "Future Nostalgia",
            "duration": 183,
            "image": "https://images.unsplash.com/photo-1653579656806-b290ca2efd83?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2NzR8MHwxfHNlYXJjaHwzfHxhbGJ1bSUyMGNvdmVyc3xlbnwwfHx8YmxhY2t8MTc1Mjk4NzgxMnww&ixlib=rb-4.1.0&q=85",
            "genres": ["Pop", "Dance"],
            "popularity": 88,
            "track_number": 1
        },
        {
            "id": "track_4",
            "title": "Watermelon Sugar",
            "artist_id": "artist_4",
            "artist_name": "Harry Styles",
            "album_id": "album_4",
            "album_name": "Fine Line",
            "duration": 174,
            "image": "https://images.unsplash.com/photo-1533174072545-7a4b6ad7a6c3?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2Nzd8MHwxfHNlYXJjaHwxfHxtdXNpYyUyMGFydGlzdHxlbnwwfHx8YmxhY2t8MTc1Mjk0NjkxMXww&ixlib=rb-4.1.0&q=85",
            "genres": ["Pop", "Rock"],
            "popularity": 85,
            "track_number": 3
        },
        {
            "id": "track_5",
            "title": "Good 4 U",
            "artist_id": "artist_5",
            "artist_name": "Olivia Rodrigo",
            "album_id": "album_5",
            "album_name": "SOUR",
            "duration": 178,
            "image": "https://images.unsplash.com/photo-1521417531039-75e91486cc40?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2Nzd8MHwxfHNlYXJjaHwyfHxtdXNpYyUyMGFydGlzdHxlbnwwfHx8YmxhY2t8MTc1Mjk0NjkxMXww&ixlib=rb-4.1.0&q=85",
            "genres": ["Pop", "Alternative"],
            "popularity": 90,
            "track_number": 2
        },
        {
            "id": "track_6",
            "title": "Levitating",
            "artist_id": "artist_3",
            "artist_name": "Dua Lipa",
            "album_id": "album_3",
            "album_name": "Future Nostalgia",
            "duration": 203,
            "image": "https://images.unsplash.com/photo-1653579656806-b290ca2efd83?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2NzR8MHwxfHNlYXJjaHwzfHxhbGJ1bSUyMGNvdmVyc3xlbnwwfHx8YmxhY2t8MTc1Mjk4NzgxMnww&ixlib=rb-4.1.0&q=85",
            "genres": ["Pop", "Dance"],
            "popularity": 87,
            "track_number": 5
        },
        {
            "id": "track_7",
            "title": "Therefore I Am",
            "artist_id": "artist_6",
            "artist_name": "Billie Eilish",
            "album_id": "album_6",
            "album_name": "Happier Than Ever",
            "duration": 174,
            "image": "https://images.unsplash.com/photo-1543510616-a4025b9c1434?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2Nzd8MHwxfHNlYXJjaHwzfHxtdXNpYyUyMGFydGlzdHxlbnwwfHx8YmxhY2t8MTc1Mjk0NjkxMXww&ixlib=rb-4.1.0&q=85",
            "genres": ["Pop", "Electronic"],
            "popularity": 82,
            "track_number": 8
        },
        {
            "id": "track_8",
            "title": "Save Your Tears",
            "artist_id": "artist_1",
            "artist_name": "The Weeknd",
            "album_id": "album_1",
            "album_name": "After Hours",
            "duration": 215,
            "image": "https://images.unsplash.com/photo-1653579657403-25b2695601d4?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2NzR8MHwxfHNlYXJjaHwxfHxhbGJ1bSUyMGNvdmVyc3xlbnwwfHx8YmxhY2t8MTc1Mjk4NzgxMnww&ixlib=rb-4.1.0&q=85",
            "genres": ["Pop", "R&B"],
            "popularity": 89,
            "track_number": 5
        },
        {
            "id": "track_9",
            "title": "drivers license",
            "artist_id": "artist_5",
            "artist_name": "Olivia Rodrigo",
            "album_id": "album_5",
            "album_name": "SOUR",
            "duration": 242,
            "image": "https://images.unsplash.com/photo-1521417531039-75e91486cc40?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2Nzd8MHwxfHNlYXJjaHwyfHxtdXNpYyUyMGFydGlzdHxlbnwwfHx8YmxhY2t8MTc1Mjk0NjkxMXww&ixlib=rb-4.1.0&q=85",
            "genres": ["Pop", "Alternative"],
            "popularity": 94,
            "track_number": 1
        },
        {
            "id": "track_10",
            "title": "As It Was",
            "artist_id": "artist_4",
            "artist_name": "Harry Styles",
            "album_id": "album_4",
            "album_name": "Fine Line",
            "duration": 167,
            "image": "https://images.unsplash.com/photo-1533174072545-7a4b6ad7a6c3?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2Nzd8MHwxfHNlYXJjaHwxfHxtdXNpYyUyMGFydGlzdHxlbnwwfHx8YmxhY2t8MTc1Mjk0NjkxMXww&ixlib=rb-4.1.0&q=85",
            "genres": ["Pop", "Rock"],
            "popularity": 91,
            "track_number": 1
        }
    ]
    
    for track_data in tracks_data:
        track = Track(**track_data)
        await db.tracks.insert_one(track.dict())
    
    # Create curated playlists
    print("📝 Creating curated playlists...")
    playlists_data = [
        {
            "id": "playlist_1",
            "name": "Today's Top Hits",
            "description": "The most played songs right now.",
            "owner_id": "system",
            "owner_name": "SonicPulse",
            "image": "https://images.unsplash.com/photo-1653579657403-25b2695601d4?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2NzR8MHwxfHNlYXJjaHwxfHxhbGJ1bSUyMGNvdmVyc3xlbnwwfHx8YmxhY2t8MTc1Mjk4NzgxMnww&ixlib=rb-4.1.0&q=85",
            "public": True,
            "type": PlaylistType.CURATED,
            "track_ids": ["track_1", "track_2", "track_3", "track_4", "track_5", "track_6"],
            "followers": 15000000
        },
        {
            "id": "playlist_2",
            "name": "Chill Vibes",
            "description": "Relax and unwind with these chill tracks.",
            "owner_id": "system",
            "owner_name": "SonicPulse",
            "image": "https://images.unsplash.com/photo-1653579656823-307797687591?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2NzR8MHwxfHNlYXJjaHwyfHxhbGJ1bSUyMGNvdmVyc3xlbnwwfHx8YmxhY2t8MTc1Mjk4NzgxMnww&ixlib=rb-4.1.0&q=85",
            "public": True,
            "type": PlaylistType.CURATED,
            "track_ids": ["track_8", "track_9", "track_4", "track_10"],
            "followers": 8500000
        },
        {
            "id": "playlist_3",
            "name": "Workout Mix",
            "description": "High energy tracks for your workout.",
            "owner_id": "system",
            "owner_name": "SonicPulse",
            "image": "https://images.unsplash.com/photo-1533174072545-7a4b6ad7a6c3?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2Nzd8MHwxfHNlYXJjaHwxfHxtdXNpYyUyMGFydGlzdHxlbnwwfHx8YmxhY2t8MTc1Mjk0NjkxMXww&ixlib=rb-4.1.0&q=85",
            "public": True,
            "type": PlaylistType.CURATED,
            "track_ids": ["track_3", "track_5", "track_6", "track_1", "track_7"],
            "followers": 5200000
        },
        {
            "id": "playlist_4",
            "name": "Pop Rising",
            "description": "The next generation of pop superstars.",
            "owner_id": "system",
            "owner_name": "SonicPulse",
            "image": "https://images.unsplash.com/photo-1521417531039-75e91486cc40?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2Nzd8MHwxfHNlYXJjaHwyfHxtdXNpYyUyMGFydGlzdHxlbnwwfHx8YmxhY2t8MTc1Mjk0NjkxMXww&ixlib=rb-4.1.0&q=85",
            "public": True,
            "type": PlaylistType.CURATED,
            "track_ids": ["track_5", "track_9", "track_7", "track_10"],
            "followers": 3800000
        },
        {
            "id": "playlist_5",
            "name": "Electronic Beats",
            "description": "The best electronic and dance music.",
            "owner_id": "system",
            "owner_name": "SonicPulse",
            "image": "https://images.unsplash.com/photo-1543510616-a4025b9c1434?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2Nzd8MHwxfHNlYXJjaHwzfHxtdXNpYyUyMGFydGlzdHxlbnwwfHx8YmxhY2t8MTc1Mjk0NjkxMXww&ixlib=rb-4.1.0&q=85",
            "public": True,
            "type": PlaylistType.CURATED,
            "track_ids": ["track_6", "track_3", "track_7", "track_1"],
            "followers": 6100000
        }
    ]
    
    for playlist_data in playlists_data:
        playlist = Playlist(**playlist_data)
        await db.playlists.insert_one(playlist.dict())
    
    # Create indexes for better performance
    print("📊 Creating database indexes...")
    await db.users.create_index("email", unique=True)
    await db.users.create_index("username", unique=True)
    await db.tracks.create_index("title")
    await db.tracks.create_index("artist_name")
    await db.tracks.create_index("popularity", background=True)
    await db.playlists.create_index("owner_id")
    await db.playlists.create_index("public")
    await db.play_history.create_index("user_id")
    await db.play_history.create_index("played_at")
    
    print("✅ Database seeded successfully!")
    print(f"   - {len(artists_data)} artists")
    print(f"   - {len(albums_data)} albums") 
    print(f"   - {len(tracks_data)} tracks")
    print(f"   - {len(playlists_data)} playlists")
    
    # Close connection
    client.close()

if __name__ == "__main__":
    asyncio.run(seed_database())