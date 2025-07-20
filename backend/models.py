from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime
import uuid
from enum import Enum

# Enums
class UserRole(str, Enum):
    FREE = "free"
    PREMIUM = "premium"
    ADMIN = "admin"

class PlaylistType(str, Enum):
    USER_CREATED = "user_created"
    LIKED_SONGS = "liked_songs"
    CURATED = "curated"

# User Models
class User(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    username: str
    email: str
    hashed_password: str
    display_name: str
    role: UserRole = UserRole.FREE
    profile_image: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    is_active: bool = True
    followers: List[str] = Field(default_factory=list)
    following: List[str] = Field(default_factory=list)
    preferences: Dict[str, Any] = Field(default_factory=dict)

class UserCreate(BaseModel):
    username: str
    email: str
    password: str
    display_name: str

class UserLogin(BaseModel):
    email: str
    password: str

class UserResponse(BaseModel):
    id: str
    username: str
    email: str
    display_name: str
    role: UserRole
    profile_image: Optional[str] = None
    created_at: datetime
    followers_count: int = 0
    following_count: int = 0

# Artist Models
class Artist(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    bio: Optional[str] = None
    image: Optional[str] = None
    genres: List[str] = Field(default_factory=list)
    followers: int = 0
    verified: bool = False
    spotify_id: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)

class ArtistCreate(BaseModel):
    name: str
    bio: Optional[str] = None
    image: Optional[str] = None
    genres: List[str] = Field(default_factory=list)

class ArtistResponse(BaseModel):
    id: str
    name: str
    bio: Optional[str] = None
    image: Optional[str] = None
    genres: List[str]
    followers: int
    verified: bool

# Album Models
class Album(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    title: str
    artist_id: str
    artist_name: str
    image: Optional[str] = None
    release_date: Optional[datetime] = None
    genres: List[str] = Field(default_factory=list)
    total_tracks: int = 0
    spotify_id: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)

class AlbumCreate(BaseModel):
    title: str
    artist_id: str
    artist_name: str
    image: Optional[str] = None
    release_date: Optional[datetime] = None
    genres: List[str] = Field(default_factory=list)

class AlbumResponse(BaseModel):
    id: str
    title: str
    artist_id: str
    artist_name: str
    image: Optional[str] = None
    release_date: Optional[datetime] = None
    genres: List[str]
    total_tracks: int

# Track Models
class Track(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    title: str
    artist_id: str
    artist_name: str
    album_id: Optional[str] = None
    album_name: Optional[str] = None
    duration: int  # in seconds
    image: Optional[str] = None
    audio_url: Optional[str] = None
    preview_url: Optional[str] = None
    youtube_url: Optional[str] = None
    spotify_id: Optional[str] = None
    genres: List[str] = Field(default_factory=list)
    popularity: int = 0
    explicit: bool = False
    track_number: Optional[int] = None
    disc_number: Optional[int] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)

class TrackCreate(BaseModel):
    title: str
    artist_id: str
    artist_name: str
    album_id: Optional[str] = None
    album_name: Optional[str] = None
    duration: int
    image: Optional[str] = None
    audio_url: Optional[str] = None
    preview_url: Optional[str] = None
    youtube_url: Optional[str] = None
    genres: List[str] = Field(default_factory=list)
    explicit: bool = False
    track_number: Optional[int] = None

class TrackResponse(BaseModel):
    id: str
    title: str
    artist_id: str
    artist_name: str
    album_id: Optional[str] = None
    album_name: Optional[str] = None
    duration: int
    image: Optional[str] = None
    audio_url: Optional[str] = None
    preview_url: Optional[str] = None
    youtube_url: Optional[str] = None
    genres: List[str]
    popularity: int
    explicit: bool
    track_number: Optional[int] = None

# Playlist Models
class Playlist(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    description: Optional[str] = None
    owner_id: str
    owner_name: str
    image: Optional[str] = None
    public: bool = True
    collaborative: bool = False
    type: PlaylistType = PlaylistType.USER_CREATED
    track_ids: List[str] = Field(default_factory=list)
    followers: int = 0
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

class PlaylistCreate(BaseModel):
    name: str
    description: Optional[str] = None
    public: bool = True
    collaborative: bool = False

class PlaylistUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    image: Optional[str] = None
    public: Optional[bool] = None
    collaborative: Optional[bool] = None

class PlaylistResponse(BaseModel):
    id: str
    name: str
    description: Optional[str] = None
    owner_id: str
    owner_name: str
    image: Optional[str] = None
    public: bool
    collaborative: bool
    type: PlaylistType
    tracks_count: int
    followers: int
    created_at: datetime
    updated_at: datetime

class PlaylistWithTracks(PlaylistResponse):
    tracks: List[TrackResponse] = Field(default_factory=list)

# Play History Models
class PlayHistory(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    user_id: str
    track_id: str
    played_at: datetime = Field(default_factory=datetime.utcnow)
    duration_played: int = 0  # in seconds
    completed: bool = False

class PlayHistoryCreate(BaseModel):
    track_id: str
    duration_played: int = 0
    completed: bool = False

# Search Models
class SearchResult(BaseModel):
    tracks: List[TrackResponse] = Field(default_factory=list)
    albums: List[AlbumResponse] = Field(default_factory=list)
    artists: List[ArtistResponse] = Field(default_factory=list)
    playlists: List[PlaylistResponse] = Field(default_factory=list)

# Player Models
class PlayerState(BaseModel):
    user_id: str
    current_track_id: Optional[str] = None
    is_playing: bool = False
    position: int = 0  # in seconds
    volume: float = 0.7
    repeat_mode: str = "off"  # "off", "track", "context"
    shuffle: bool = False
    device_id: Optional[str] = None
    context_type: Optional[str] = None  # "playlist", "album", "artist"
    context_id: Optional[str] = None
    updated_at: datetime = Field(default_factory=datetime.utcnow)

class PlayerStateUpdate(BaseModel):
    current_track_id: Optional[str] = None
    is_playing: Optional[bool] = None
    position: Optional[int] = None
    volume: Optional[float] = None
    repeat_mode: Optional[str] = None
    shuffle: Optional[bool] = None

# Token Models
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class TokenData(BaseModel):
    user_id: Optional[str] = None

# Generic Response Models
class MessageResponse(BaseModel):
    message: str

class StatusCheck(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    client_name: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)

class StatusCheckCreate(BaseModel):
    client_name: str