from fastapi import FastAPI, APIRouter, Depends, HTTPException, status, UploadFile, File
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase
import os
import logging
from pathlib import Path
from datetime import datetime, timedelta
from typing import List, Optional, Dict, Any
import uuid

# Import our models and services
from models import (
    User, UserCreate, UserLogin, UserResponse, Token,
    Track, TrackCreate, TrackResponse,
    Album, AlbumCreate, AlbumResponse,
    Artist, ArtistCreate, ArtistResponse,
    Playlist, PlaylistCreate, PlaylistUpdate, PlaylistResponse, PlaylistWithTracks,
    PlayHistory, PlayHistoryCreate,
    SearchResult, PlayerState, PlayerStateUpdate,
    MessageResponse, StatusCheck, StatusCheckCreate
)
from auth import (
    authenticate_user, create_access_token, get_current_user,
    get_password_hash, verify_password
)
from music_service import music_service

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Create the main app
app = FastAPI(title="SonicPulse API", description="Complete Music Streaming Backend", version="1.0.0")

# Create router
api_router = APIRouter(prefix="/api")

# Dependency to get database
async def get_database() -> AsyncIOMotorDatabase:
    return db

# Update auth dependency to use proper database injection
async def get_current_user_with_db(
    credentials: HTTPAuthorizationCredentials = Depends(HTTPBearer()),
    database: AsyncIOMotorDatabase = Depends(get_database)
) -> User:
    """Get current authenticated user with proper database injection."""
    from auth import get_current_user
    import auth
    # Temporarily inject the database into auth module
    return await auth.get_current_user(credentials, database)

# ========== AUTHENTICATION ENDPOINTS ==========
@api_router.post("/auth/register", response_model=Token)
async def register(user_data: UserCreate, db: AsyncIOMotorDatabase = Depends(get_database)):
    """Register a new user."""
    # Check if user already exists
    existing_user = await db.users.find_one({"email": user_data.email})
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    existing_username = await db.users.find_one({"username": user_data.username})
    if existing_username:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already taken"
        )
    
    # Create new user
    hashed_password = get_password_hash(user_data.password)
    user = User(
        username=user_data.username,
        email=user_data.email,
        display_name=user_data.display_name,
        hashed_password=hashed_password
    )
    
    # Insert user to database
    await db.users.insert_one(user.dict())
    
    # Create access token
    access_token = create_access_token(data={"sub": user.id})
    
    # Create liked songs playlist for new user
    liked_playlist = Playlist(
        name="Liked Songs",
        description="Your liked songs",
        owner_id=user.id,
        owner_name=user.display_name,
        type="liked_songs",
        public=False
    )
    await db.playlists.insert_one(liked_playlist.dict())
    
    return Token(access_token=access_token)

@api_router.post("/auth/login", response_model=Token)
async def login(user_credentials: UserLogin, db: AsyncIOMotorDatabase = Depends(get_database)):
    """Login user."""
    user = await authenticate_user(db, user_credentials.email, user_credentials.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token = create_access_token(data={"sub": user.id})
    return Token(access_token=access_token)

@api_router.get("/auth/me", response_model=UserResponse)
async def get_current_user_info(current_user: User = Depends(get_current_user_with_db)):
    """Get current user information."""
    return UserResponse(
        id=current_user.id,
        username=current_user.username,
        email=current_user.email,
        display_name=current_user.display_name,
        role=current_user.role,
        profile_image=current_user.profile_image,
        created_at=current_user.created_at,
        followers_count=len(current_user.followers),
        following_count=len(current_user.following)
    )

# ========== SEARCH ENDPOINTS ==========
@api_router.get("/search", response_model=SearchResult)
async def search(
    q: str,
    type: Optional[str] = "track,album,artist,playlist",
    limit: int = 20,
    current_user: User = Depends(get_current_user_with_db),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Search for tracks, albums, artists, and playlists."""
    search_types = type.split(",")
    result = SearchResult()
    
    try:
        # Search tracks
        if "track" in search_types:
            # First search our database
            db_tracks = await db.tracks.find({
                "$or": [
                    {"title": {"$regex": q, "$options": "i"}},
                    {"artist_name": {"$regex": q, "$options": "i"}},
                    {"album_name": {"$regex": q, "$options": "i"}}
                ]
            }).limit(limit).to_list(length=None)
            
            for track_doc in db_tracks:
                result.tracks.append(TrackResponse(**track_doc))
            
            # If not enough results, search external services
            if len(result.tracks) < limit:
                external_tracks = await music_service.search_tracks(q, limit - len(result.tracks))
                for track_data in external_tracks:
                    # Add YouTube URL
                    if not track_data.get('youtube_url'):
                        youtube_url = await music_service.get_track_youtube_url(
                            track_data['title'], track_data['artist_name']
                        )
                        track_data['youtube_url'] = youtube_url
                    
                    result.tracks.append(TrackResponse(**track_data))
        
        # Search albums
        if "album" in search_types:
            db_albums = await db.albums.find({
                "$or": [
                    {"title": {"$regex": q, "$options": "i"}},
                    {"artist_name": {"$regex": q, "$options": "i"}}
                ]
            }).limit(limit).to_list(length=None)
            
            for album_doc in db_albums:
                result.albums.append(AlbumResponse(**album_doc))
            
            if len(result.albums) < limit:
                external_albums = await music_service.search_albums(q, limit - len(result.albums))
                for album_data in external_albums:
                    result.albums.append(AlbumResponse(**album_data))
        
        # Search artists
        if "artist" in search_types:
            db_artists = await db.artists.find({
                "name": {"$regex": q, "$options": "i"}
            }).limit(limit).to_list(length=None)
            
            for artist_doc in db_artists:
                result.artists.append(ArtistResponse(**artist_doc))
            
            if len(result.artists) < limit:
                external_artists = await music_service.search_artists(q, limit - len(result.artists))
                for artist_data in external_artists:
                    result.artists.append(ArtistResponse(**artist_data))
        
        # Search playlists
        if "playlist" in search_types:
            db_playlists = await db.playlists.find({
                "$and": [
                    {"public": True},
                    {"$or": [
                        {"name": {"$regex": q, "$options": "i"}},
                        {"description": {"$regex": q, "$options": "i"}}
                    ]}
                ]
            }).limit(limit).to_list(length=None)
            
            for playlist_doc in db_playlists:
                result.playlists.append(PlaylistResponse(
                    **playlist_doc,
                    tracks_count=len(playlist_doc.get('track_ids', []))
                ))
    
    except Exception as e:
        logging.error(f"Search error: {e}")
        # Return empty results on error
        pass
    
    return result

# ========== TRACK ENDPOINTS ==========
@api_router.get("/tracks/popular", response_model=List[TrackResponse])
async def get_popular_tracks(
    limit: int = 50,
    current_user: User = Depends(get_current_user_with_db),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Get popular tracks."""
    # Try to get from database first
    db_tracks = await db.tracks.find({}).sort("popularity", -1).limit(limit).to_list(length=None)
    
    if db_tracks:
        return [TrackResponse(**track) for track in db_tracks]
    
    # Get from external service
    popular_tracks = await music_service.get_popular_tracks(limit)
    result = []
    
    for track_data in popular_tracks:
        # Add YouTube URL if not present
        if not track_data.get('youtube_url'):
            youtube_url = await music_service.get_track_youtube_url(
                track_data['title'], track_data['artist_name']
            )
            track_data['youtube_url'] = youtube_url
        
        # Save to database for future use
        track = Track(**track_data)
        await db.tracks.replace_one({"id": track.id}, track.dict(), upsert=True)
        
        result.append(TrackResponse(**track_data))
    
    return result

@api_router.get("/tracks/{track_id}", response_model=TrackResponse)
async def get_track(
    track_id: str,
    current_user: User = Depends(get_current_user_with_db),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Get a specific track."""
    track_doc = await db.tracks.find_one({"id": track_id})
    if not track_doc:
        raise HTTPException(status_code=404, detail="Track not found")
    
    return TrackResponse(**track_doc)

# ========== PLAYLIST ENDPOINTS ==========
@api_router.get("/playlists", response_model=List[PlaylistResponse])
async def get_user_playlists(
    current_user: User = Depends(get_current_user_with_db),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Get current user's playlists."""
    playlists = await db.playlists.find({"owner_id": current_user.id}).to_list(length=None)
    
    result = []
    for playlist_doc in playlists:
        result.append(PlaylistResponse(
            **playlist_doc,
            tracks_count=len(playlist_doc.get('track_ids', []))
        ))
    
    return result

@api_router.post("/playlists", response_model=PlaylistResponse)
async def create_playlist(
    playlist_data: PlaylistCreate,
    current_user: User = Depends(get_current_user_with_db),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Create a new playlist."""
    playlist = Playlist(
        name=playlist_data.name,
        description=playlist_data.description,
        owner_id=current_user.id,
        owner_name=current_user.display_name,
        public=playlist_data.public,
        collaborative=playlist_data.collaborative
    )
    
    await db.playlists.insert_one(playlist.dict())
    
    return PlaylistResponse(
        **playlist.dict(),
        tracks_count=0
    )

@api_router.get("/playlists/{playlist_id}", response_model=PlaylistWithTracks)
async def get_playlist(
    playlist_id: str,
    current_user: User = Depends(get_current_user_with_db),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Get a specific playlist with its tracks."""
    playlist_doc = await db.playlists.find_one({"id": playlist_id})
    if not playlist_doc:
        raise HTTPException(status_code=404, detail="Playlist not found")
    
    playlist = Playlist(**playlist_doc)
    
    # Check if user has access to this playlist
    if not playlist.public and playlist.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Access denied")
    
    # Get tracks
    tracks = []
    if playlist.track_ids:
        track_docs = await db.tracks.find({"id": {"$in": playlist.track_ids}}).to_list(length=None)
        # Preserve order of tracks as in playlist
        track_map = {track['id']: track for track in track_docs}
        for track_id in playlist.track_ids:
            if track_id in track_map:
                tracks.append(TrackResponse(**track_map[track_id]))
    
    return PlaylistWithTracks(
        **playlist.dict(),
        tracks_count=len(tracks),
        tracks=tracks
    )

@api_router.post("/playlists/{playlist_id}/tracks")
async def add_track_to_playlist(
    playlist_id: str,
    track_id: str,
    current_user: User = Depends(get_current_user_with_db),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Add a track to a playlist."""
    playlist_doc = await db.playlists.find_one({"id": playlist_id})
    if not playlist_doc:
        raise HTTPException(status_code=404, detail="Playlist not found")
    
    playlist = Playlist(**playlist_doc)
    
    # Check if user owns the playlist or it's collaborative
    if playlist.owner_id != current_user.id and not playlist.collaborative:
        raise HTTPException(status_code=403, detail="Access denied")
    
    # Check if track exists
    track_doc = await db.tracks.find_one({"id": track_id})
    if not track_doc:
        raise HTTPException(status_code=404, detail="Track not found")
    
    # Add track to playlist if not already present
    if track_id not in playlist.track_ids:
        playlist.track_ids.append(track_id)
        playlist.updated_at = datetime.utcnow()
        
        await db.playlists.update_one(
            {"id": playlist_id},
            {"$set": {"track_ids": playlist.track_ids, "updated_at": playlist.updated_at}}
        )
    
    return MessageResponse(message="Track added to playlist")

@api_router.delete("/playlists/{playlist_id}/tracks/{track_id}")
async def remove_track_from_playlist(
    playlist_id: str,
    track_id: str,
    current_user: User = Depends(get_current_user_with_db),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Remove a track from a playlist."""
    playlist_doc = await db.playlists.find_one({"id": playlist_id})
    if not playlist_doc:
        raise HTTPException(status_code=404, detail="Playlist not found")
    
    playlist = Playlist(**playlist_doc)
    
    # Check if user owns the playlist
    if playlist.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Access denied")
    
    # Remove track from playlist
    if track_id in playlist.track_ids:
        playlist.track_ids.remove(track_id)
        playlist.updated_at = datetime.utcnow()
        
        await db.playlists.update_one(
            {"id": playlist_id},
            {"$set": {"track_ids": playlist.track_ids, "updated_at": playlist.updated_at}}
        )
    
    return MessageResponse(message="Track removed from playlist")

# ========== PLAYER ENDPOINTS ==========
@api_router.get("/player/state", response_model=PlayerState)
async def get_player_state(
    current_user: User = Depends(get_current_user_with_db),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Get current player state."""
    state_doc = await db.player_states.find_one({"user_id": current_user.id})
    
    if not state_doc:
        # Create default state
        default_state = PlayerState(user_id=current_user.id)
        await db.player_states.insert_one(default_state.dict())
        return default_state
    
    return PlayerState(**state_doc)

@api_router.put("/player/state")
async def update_player_state(
    state_update: PlayerStateUpdate,
    current_user: User = Depends(get_current_user_with_db),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Update player state."""
    update_data = {k: v for k, v in state_update.dict().items() if v is not None}
    update_data["updated_at"] = datetime.utcnow()
    
    await db.player_states.update_one(
        {"user_id": current_user.id},
        {"$set": update_data},
        upsert=True
    )
    
    return MessageResponse(message="Player state updated")

# ========== PLAY HISTORY ENDPOINTS ==========
@api_router.post("/play-history")
async def add_play_history(
    play_data: PlayHistoryCreate,
    current_user: User = Depends(get_current_user_with_db),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Add a track to play history."""
    play_record = PlayHistory(
        user_id=current_user.id,
        track_id=play_data.track_id,
        duration_played=play_data.duration_played,
        completed=play_data.completed
    )
    
    await db.play_history.insert_one(play_record.dict())
    return MessageResponse(message="Play history recorded")

@api_router.get("/play-history", response_model=List[TrackResponse])
async def get_play_history(
    limit: int = 50,
    current_user: User = Depends(get_current_user_with_db),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Get user's play history."""
    history_docs = await db.play_history.find({"user_id": current_user.id}).sort("played_at", -1).limit(limit).to_list(length=None)
    
    # Get unique track IDs
    track_ids = list(set([doc["track_id"] for doc in history_docs]))
    
    # Get tracks
    tracks = await db.tracks.find({"id": {"$in": track_ids}}).to_list(length=None)
    track_map = {track["id"]: TrackResponse(**track) for track in tracks}
    
    # Return tracks in play history order
    result = []
    seen_tracks = set()
    for history_doc in history_docs:
        track_id = history_doc["track_id"]
        if track_id in track_map and track_id not in seen_tracks:
            result.append(track_map[track_id])
            seen_tracks.add(track_id)
    
    return result

# ========== FEATURED CONTENT ENDPOINTS ==========
@api_router.get("/featured/playlists", response_model=List[PlaylistResponse])
async def get_featured_playlists(
    limit: int = 20,
    current_user: User = Depends(get_current_user_with_db),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Get featured playlists."""
    playlists = await db.playlists.find({
        "$and": [
            {"public": True},
            {"type": "curated"}
        ]
    }).limit(limit).to_list(length=None)
    
    result = []
    for playlist_doc in playlists:
        result.append(PlaylistResponse(
            **playlist_doc,
            tracks_count=len(playlist_doc.get('track_ids', []))
        ))
    
    # If no curated playlists, return some public playlists
    if not result:
        playlists = await db.playlists.find({"public": True}).limit(limit).to_list(length=None)
        for playlist_doc in playlists:
            result.append(PlaylistResponse(
                **playlist_doc,
                tracks_count=len(playlist_doc.get('track_ids', []))
            ))
    
    return result

# ========== LEGACY ENDPOINTS (for compatibility) ==========
@api_router.get("/")
async def root():
    return {"message": "SonicPulse API - Music streaming backend"}

@api_router.post("/status", response_model=StatusCheck)
async def create_status_check(input: StatusCheckCreate):
    status_dict = input.dict()
    status_obj = StatusCheck(**status_dict)
    _ = await db.status_checks.insert_one(status_obj.dict())
    return status_obj

@api_router.get("/status", response_model=List[StatusCheck])
async def get_status_checks():
    status_checks = await db.status_checks.find().to_list(1000)
    return [StatusCheck(**status_check) for status_check in status_checks]

# Include the router in the main app
app.include_router(api_router)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@app.on_event("startup")
async def startup_event():
    """Initialize the application on startup."""
    logger.info("SonicPulse API starting up...")
    
    # Create indexes for better performance
    await db.users.create_index("email", unique=True)
    await db.users.create_index("username", unique=True)
    await db.tracks.create_index("title")
    await db.tracks.create_index("artist_name")
    await db.tracks.create_index("popularity", background=True)
    await db.playlists.create_index("owner_id")
    await db.playlists.create_index("public")
    await db.play_history.create_index("user_id")
    await db.play_history.create_index("played_at")
    
    logger.info("SonicPulse API ready!")

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()
