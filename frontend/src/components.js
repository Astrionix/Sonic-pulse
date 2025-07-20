import React, { useState } from "react";
import { Link, useNavigate } from "react-router-dom";

// Mock data for the Spotify clone
const mockTracks = [
  {
    id: 1,
    title: "Blinding Lights",
    artist: "The Weeknd",
    album: "After Hours",
    duration: "3:20",
    image: "https://images.unsplash.com/photo-1653579657403-25b2695601d4?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2NzR8MHwxfHNlYXJjaHwxfHxhbGJ1bSUyMGNvdmVyc3xlbnwwfHx8YmxhY2t8MTc1Mjk4NzgxMnww&ixlib=rb-4.1.0&q=85"
  },
  {
    id: 2,
    title: "Shape of You",
    artist: "Ed Sheeran",
    album: "÷ (Divide)",
    duration: "3:53",
    image: "https://images.unsplash.com/photo-1653579656823-307797687591?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2NzR8MHwxfHNlYXJjaHwyfHxhbGJ1bSUyMGNvdmVyc3xlbnwwfHx8YmxhY2t8MTc1Mjk4NzgxMnww&ixlib=rb-4.1.0&q=85"
  },
  {
    id: 3,
    title: "Don't Start Now",
    artist: "Dua Lipa",
    album: "Future Nostalgia",
    duration: "3:03",
    image: "https://images.unsplash.com/photo-1653579656806-b290ca2efd83?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2NzR8MHwxfHNlYXJjaHwzfHxhbGJ1bSUyMGNvdmVyc3xlbnwwfHx8YmxhY2t8MTc1Mjk4NzgxMnww&ixlib=rb-4.1.0&q=85"
  },
  {
    id: 4,
    title: "Watermelon Sugar",
    artist: "Harry Styles",
    album: "Fine Line",
    duration: "2:54",
    image: "https://images.unsplash.com/photo-1533174072545-7a4b6ad7a6c3?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2Nzd8MHwxfHNlYXJjaHwxfHxtdXNpYyUyMGFydGlzdHxlbnwwfHx8YmxhY2t8MTc1Mjk0NjkxMXww&ixlib=rb-4.1.0&q=85"
  },
  {
    id: 5,
    title: "Good 4 U",
    artist: "Olivia Rodrigo",
    album: "SOUR",
    duration: "2:58",
    image: "https://images.unsplash.com/photo-1521417531039-75e91486cc40?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2Nzd8MHwxfHNlYXJjaHwyfHxtdXNpYyUyMGFydGlzdHxlbnwwfHx8YmxhY2t8MTc1Mjk0NjkxMXww&ixlib=rb-4.1.0&q=85"
  },
  {
    id: 6,
    title: "Levitating",
    artist: "Dua Lipa",
    album: "Future Nostalgia",
    duration: "3:23",
    image: "https://images.unsplash.com/photo-1543510616-a4025b9c1434?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2Nzd8MHwxfHNlYXJjaHwzfHxtdXNpYyUyMGFydGlzdHxlbnwwfHx8YmxhY2t8MTc1Mjk0NjkxMXww&ixlib=rb-4.1.0&q=85"
  }
];

const mockPlaylists = [
  {
    id: 1,
    name: "Today's Top Hits",
    description: "The most played songs right now.",
    image: "https://images.unsplash.com/photo-1653579657403-25b2695601d4?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2NzR8MHwxfHNlYXJjaHwxfHxhbGJ1bSUyMGNvdmVyc3xlbnwwfHx8YmxhY2t8MTc1Mjk4NzgxMnww&ixlib=rb-4.1.0&q=85",
    tracks: mockTracks.slice(0, 4)
  },
  {
    id: 2,
    name: "Chill Vibes",
    description: "Relax and unwind with these chill tracks.",
    image: "https://images.unsplash.com/photo-1653579656823-307797687591?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2NzR8MHwxfHNlYXJjaHwyfHxhbGJ1bSUyMGNvdmVyc3xlbnwwfHx8YmxhY2t8MTc1Mjk4NzgxMnww&ixlib=rb-4.1.0&q=85",
    tracks: mockTracks.slice(2, 6)
  },
  {
    id: 3,
    name: "Workout Mix",
    description: "High energy tracks for your workout.",
    image: "https://images.unsplash.com/photo-1533174072545-7a4b6ad7a6c3?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2Nzd8MHwxfHNlYXJjaHwxfHxtdXNpYyUyMGFydGlzdHxlbnwwfHx8YmxhY2t8MTc1Mjk0NjkxMXww&ixlib=rb-4.1.0&q=85",
    tracks: mockTracks.slice(1, 5)
  }
];

const mockGenres = [
  { name: "Pop", color: "bg-pink-500" },
  { name: "Hip-Hop", color: "bg-orange-500" },
  { name: "Rock", color: "bg-red-500" },
  { name: "Electronic", color: "bg-blue-500" },
  { name: "Jazz", color: "bg-purple-500" },
  { name: "Classical", color: "bg-indigo-500" },
  { name: "Country", color: "bg-yellow-500" },
  { name: "R&B", color: "bg-green-500" }
];

// Sidebar Component
export const Sidebar = () => {
  const [userPlaylists] = useState([
    "Liked Songs", "My Playlist #1", "Road Trip", "Study Music", "Party Hits"
  ]);

  return (
    <div className="w-60 bg-black flex flex-col">
      {/* Logo */}
      <div className="p-6">
        <div className="flex items-center space-x-2">
          <div className="w-8 h-8 bg-green-500 rounded-full flex items-center justify-center">
            <span className="text-black font-bold text-sm">⚡</span>
          </div>
          <span className="text-white font-bold text-xl">SonicPulse</span>
        </div>
      </div>

      {/* Navigation */}
      <nav className="px-6 space-y-4">
        <Link to="/" className="flex items-center space-x-4 text-gray-300 hover:text-white transition-colors">
          <HomeIcon />
          <span className="font-medium">Home</span>
        </Link>
        <Link to="/search" className="flex items-center space-x-4 text-gray-300 hover:text-white transition-colors">
          <SearchIcon />
          <span className="font-medium">Search</span>
        </Link>
        <Link to="/collection" className="flex items-center space-x-4 text-gray-300 hover:text-white transition-colors">
          <LibraryIcon />
          <span className="font-medium">Your Library</span>
        </Link>
      </nav>

      {/* Create Playlist */}
      <div className="px-6 mt-8 space-y-4">
        <button className="flex items-center space-x-4 text-gray-300 hover:text-white transition-colors">
          <PlusIcon />
          <span className="font-medium">Create Playlist</span>
        </button>
        <button className="flex items-center space-x-4 text-gray-300 hover:text-white transition-colors">
          <HeartIcon />
          <span className="font-medium">Liked Songs</span>
        </button>
      </div>

      {/* Playlist List */}
      <div className="flex-1 px-6 mt-8">
        <div className="border-t border-gray-800 pt-4">
          {userPlaylists.map((playlist, index) => (
            <div key={index} className="py-2">
              <button className="text-gray-300 hover:text-white transition-colors text-sm">
                {playlist}
              </button>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};

// Top Bar Component
export const TopBar = () => {
  const navigate = useNavigate();

  return (
    <div className="bg-gradient-to-b from-gray-800 to-transparent h-16 flex items-center justify-between px-8">
      <div className="flex items-center space-x-4">
        <button 
          onClick={() => navigate(-1)}
          className="w-8 h-8 bg-black bg-opacity-50 rounded-full flex items-center justify-center hover:bg-opacity-75 transition-colors"
        >
          <ChevronLeftIcon />
        </button>
        <button 
          onClick={() => navigate(1)}
          className="w-8 h-8 bg-black bg-opacity-50 rounded-full flex items-center justify-center hover:bg-opacity-75 transition-colors"
        >
          <ChevronRightIcon />
        </button>
      </div>

      <div className="flex items-center space-x-4">
        <button className="bg-black text-white px-4 py-2 rounded-full text-sm font-medium hover:bg-gray-800 transition-colors">
          Upgrade
        </button>
        <div className="w-8 h-8 bg-gray-600 rounded-full flex items-center justify-center">
          <UserIcon />
        </div>
      </div>
    </div>
  );
};

// Home Page Component
export const Home = ({ playTrack }) => {
  return (
    <div className="bg-gradient-to-b from-gray-800 to-black min-h-full">
      <div className="px-8 py-4">
        <h1 className="text-3xl font-bold mb-8">Good evening</h1>
        
        {/* Quick Access */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4 mb-8">
          {mockPlaylists.slice(0, 6).map((playlist) => (
            <Link 
              key={playlist.id}
              to={`/playlist/${playlist.id}`}
              className="bg-gray-800 bg-opacity-50 hover:bg-opacity-75 rounded-lg flex items-center transition-colors group"
            >
              <img 
                src={playlist.image} 
                alt={playlist.name}
                className="w-20 h-20 rounded-l-lg object-cover"
              />
              <div className="p-4 flex-1">
                <h3 className="font-medium">{playlist.name}</h3>
              </div>
              <div className="pr-4 opacity-0 group-hover:opacity-100 transition-opacity">
                <button 
                  onClick={(e) => {
                    e.preventDefault();
                    playTrack(playlist.tracks[0], playlist.tracks);
                  }}
                  className="w-12 h-12 bg-green-500 rounded-full flex items-center justify-center hover:bg-green-400 transition-colors"
                >
                  <PlayIcon />
                </button>
              </div>
            </Link>
          ))}
        </div>

        {/* Made for You */}
        <SectionHeader title="Made for you" />
        <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 xl:grid-cols-5 gap-4 mb-8">
          {mockPlaylists.map((playlist) => (
            <PlaylistCard 
              key={playlist.id} 
              playlist={playlist} 
              playTrack={playTrack}
            />
          ))}
        </div>

        {/* Recently Played */}
        <SectionHeader title="Recently played" />
        <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 xl:grid-cols-5 gap-4">
          {mockTracks.slice(0, 5).map((track) => (
            <TrackCard 
              key={track.id} 
              track={track} 
              playTrack={playTrack}
            />
          ))}
        </div>
      </div>
    </div>
  );
};

// Search Page Component
export const Search = ({ playTrack }) => {
  const [searchQuery, setSearchQuery] = useState("");
  const [searchResults, setSearchResults] = useState([]);

  const handleSearch = (query) => {
    setSearchQuery(query);
    if (query.trim()) {
      const results = mockTracks.filter(track => 
        track.title.toLowerCase().includes(query.toLowerCase()) ||
        track.artist.toLowerCase().includes(query.toLowerCase()) ||
        track.album.toLowerCase().includes(query.toLowerCase())
      );
      setSearchResults(results);
    } else {
      setSearchResults([]);
    }
  };

  return (
    <div className="bg-gradient-to-b from-gray-800 to-black min-h-full">
      <div className="px-8 py-4">
        {/* Search Bar */}
        <div className="max-w-md mb-8">
          <div className="relative">
            <SearchIcon className="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400" />
            <input
              type="text"
              placeholder="What do you want to listen to?"
              value={searchQuery}
              onChange={(e) => handleSearch(e.target.value)}
              className="w-full bg-white text-black pl-12 pr-4 py-3 rounded-full text-sm font-medium focus:outline-none"
            />
          </div>
        </div>

        {searchResults.length > 0 ? (
          <div>
            <h2 className="text-2xl font-bold mb-6">Search Results</h2>
            <div className="space-y-2">
              {searchResults.map((track) => (
                <div 
                  key={track.id}
                  className="flex items-center space-x-4 p-2 hover:bg-gray-800 hover:bg-opacity-50 rounded-lg cursor-pointer group"
                  onClick={() => playTrack(track)}
                >
                  <img 
                    src={track.image} 
                    alt={track.title}
                    className="w-12 h-12 rounded object-cover"
                  />
                  <div className="flex-1">
                    <h4 className="font-medium">{track.title}</h4>
                    <p className="text-sm text-gray-400">{track.artist}</p>
                  </div>
                  <span className="text-sm text-gray-400">{track.duration}</span>
                  <div className="opacity-0 group-hover:opacity-100 transition-opacity">
                    <button className="w-8 h-8 text-green-500">
                      <PlayIcon />
                    </button>
                  </div>
                </div>
              ))}
            </div>
          </div>
        ) : (
          <div>
            <h2 className="text-2xl font-bold mb-6">Browse all</h2>
            <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-4">
              {mockGenres.map((genre, index) => (
                <div 
                  key={index}
                  className={`${genre.color} rounded-lg p-6 relative overflow-hidden cursor-pointer hover:scale-105 transition-transform`}
                >
                  <h3 className="text-white font-bold text-xl">{genre.name}</h3>
                </div>
              ))}
            </div>
          </div>
        )}
      </div>
    </div>
  );
};

// Library Component
export const Library = ({ playTrack }) => {
  const [filter, setFilter] = useState("all");

  return (
    <div className="bg-gradient-to-b from-gray-800 to-black min-h-full">
      <div className="px-8 py-4">
        <div className="flex items-center justify-between mb-6">
          <h1 className="text-3xl font-bold">Your Library</h1>
          <button className="text-gray-400 hover:text-white">
            <PlusIcon />
          </button>
        </div>

        {/* Filter Buttons */}
        <div className="flex space-x-2 mb-6">
          {["all", "playlists", "artists", "albums"].map((filterType) => (
            <button
              key={filterType}
              onClick={() => setFilter(filterType)}
              className={`px-4 py-2 rounded-full text-sm font-medium transition-colors ${
                filter === filterType 
                  ? "bg-green-500 text-black" 
                  : "bg-gray-800 text-white hover:bg-gray-700"
              }`}
            >
              {filterType.charAt(0).toUpperCase() + filterType.slice(1)}
            </button>
          ))}
        </div>

        {/* Library Items */}
        <div className="space-y-4">
          {/* Liked Songs */}
          <div className="flex items-center space-x-4 p-2 hover:bg-gray-800 hover:bg-opacity-50 rounded-lg cursor-pointer">
            <div className="w-12 h-12 bg-gradient-to-br from-purple-600 to-blue-600 rounded flex items-center justify-center">
              <HeartIcon className="text-white" />
            </div>
            <div>
              <h4 className="font-medium text-white">Liked Songs</h4>
              <p className="text-sm text-gray-400">{mockTracks.length} liked songs</p>
            </div>
          </div>

          {/* Playlists */}
          {mockPlaylists.map((playlist) => (
            <Link
              key={playlist.id}
              to={`/playlist/${playlist.id}`}
              className="flex items-center space-x-4 p-2 hover:bg-gray-800 hover:bg-opacity-50 rounded-lg"
            >
              <img 
                src={playlist.image} 
                alt={playlist.name}
                className="w-12 h-12 rounded object-cover"
              />
              <div>
                <h4 className="font-medium text-white">{playlist.name}</h4>
                <p className="text-sm text-gray-400">Playlist • {playlist.tracks.length} songs</p>
              </div>
            </Link>
          ))}
        </div>
      </div>
    </div>
  );
};

// Playlist Component
export const Playlist = ({ playTrack }) => {
  const playlist = mockPlaylists[0]; // Using first playlist as example

  return (
    <div className="bg-gradient-to-b from-green-900 via-green-800 to-black min-h-full">
      <div className="px-8 py-8">
        {/* Playlist Header */}
        <div className="flex items-end space-x-6 mb-8">
          <img 
            src={playlist.image} 
            alt={playlist.name}
            className="w-60 h-60 shadow-2xl object-cover"
          />
          <div className="flex-1">
            <p className="text-sm font-medium uppercase tracking-wide">Playlist</p>
            <h1 className="text-6xl font-bold mb-4">{playlist.name}</h1>
            <p className="text-gray-300 mb-4">{playlist.description}</p>
            <div className="flex items-center space-x-2 text-sm text-gray-300">
              <span className="font-medium">SonicPulse</span>
              <span>•</span>
              <span>{playlist.tracks.length} songs</span>
            </div>
          </div>
        </div>

        {/* Play Button */}
        <div className="flex items-center space-x-6 mb-8">
          <button 
            onClick={() => playTrack(playlist.tracks[0], playlist.tracks)}
            className="w-14 h-14 bg-green-500 rounded-full flex items-center justify-center hover:bg-green-400 transition-colors hover:scale-105"
          >
            <PlayIcon className="ml-1" />
          </button>
          <button className="text-gray-400 hover:text-white">
            <HeartIcon className="w-8 h-8" />
          </button>
          <button className="text-gray-400 hover:text-white">
            <MoreIcon className="w-8 h-8" />
          </button>
        </div>

        {/* Track List */}
        <div className="bg-black bg-opacity-20 rounded-lg">
          <div className="grid grid-cols-12 gap-4 px-6 py-2 text-sm text-gray-400 border-b border-gray-800">
            <div className="col-span-1">#</div>
            <div className="col-span-6">Title</div>
            <div className="col-span-3">Album</div>
            <div className="col-span-2 text-right">Duration</div>
          </div>
          {playlist.tracks.map((track, index) => (
            <div 
              key={track.id}
              className="grid grid-cols-12 gap-4 px-6 py-3 hover:bg-gray-800 hover:bg-opacity-50 cursor-pointer group"
              onClick={() => playTrack(track, playlist.tracks)}
            >
              <div className="col-span-1 flex items-center text-gray-400 group-hover:hidden">
                {index + 1}
              </div>
              <div className="col-span-1 hidden group-hover:flex items-center">
                <PlayIcon className="w-4 h-4 text-white" />
              </div>
              <div className="col-span-6 flex items-center space-x-3">
                <img 
                  src={track.image} 
                  alt={track.title}
                  className="w-10 h-10 object-cover"
                />
                <div>
                  <h4 className="font-medium text-white">{track.title}</h4>
                  <p className="text-sm text-gray-400">{track.artist}</p>
                </div>
              </div>
              <div className="col-span-3 flex items-center text-gray-400">
                {track.album}
              </div>
              <div className="col-span-2 flex items-center justify-end text-gray-400">
                {track.duration}
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};

// Music Player Component
export const MusicPlayer = ({ 
  track, 
  isPlaying, 
  currentTime, 
  duration, 
  volume, 
  onTogglePlay, 
  onNextTrack, 
  onPrevTrack, 
  onSeek, 
  onVolumeChange 
}) => {
  if (!track) return null;

  return (
    <div className="fixed bottom-0 left-0 right-0 bg-gray-900 border-t border-gray-800 px-4 py-3">
      <div className="flex items-center justify-between">
        {/* Track Info */}
        <div className="flex items-center space-x-3 w-1/4">
          <img 
            src={track.image} 
            alt={track.title}
            className="w-14 h-14 object-cover"
          />
          <div>
            <h4 className="font-medium text-white text-sm">{track.title}</h4>
            <p className="text-xs text-gray-400">{track.artist}</p>
          </div>
          <button className="text-gray-400 hover:text-white ml-4">
            <HeartIcon className="w-4 h-4" />
          </button>
        </div>

        {/* Player Controls */}
        <div className="flex flex-col items-center w-2/4">
          <div className="flex items-center space-x-4 mb-2">
            <button className="text-gray-400 hover:text-white">
              <ShuffleIcon className="w-4 h-4" />
            </button>
            <button 
              onClick={onPrevTrack}
              className="text-gray-400 hover:text-white"
            >
              <SkipBackIcon className="w-5 h-5" />
            </button>
            <button 
              onClick={onTogglePlay}
              className="w-8 h-8 bg-white rounded-full flex items-center justify-center hover:scale-105 transition-transform"
            >
              {isPlaying ? (
                <PauseIcon className="w-4 h-4 text-black" />
              ) : (
                <PlayIcon className="w-4 h-4 text-black ml-0.5" />
              )}
            </button>
            <button 
              onClick={onNextTrack}
              className="text-gray-400 hover:text-white"
            >
              <SkipForwardIcon className="w-5 h-5" />
            </button>
            <button className="text-gray-400 hover:text-white">
              <RepeatIcon className="w-4 h-4" />
            </button>
          </div>
          
          {/* Progress Bar */}
          <div className="flex items-center space-x-2 w-full">
            <span className="text-xs text-gray-400">1:23</span>
            <div className="flex-1 bg-gray-600 h-1 rounded-full">
              <div className="bg-white h-1 rounded-full" style={{ width: '30%' }}></div>
            </div>
            <span className="text-xs text-gray-400">{track.duration}</span>
          </div>
        </div>

        {/* Volume Controls */}
        <div className="flex items-center space-x-2 w-1/4 justify-end">
          <button className="text-gray-400 hover:text-white">
            <DevicesIcon className="w-4 h-4" />
          </button>
          <button className="text-gray-400 hover:text-white">
            <VolumeIcon className="w-4 h-4" />
          </button>
          <div className="w-20 bg-gray-600 h-1 rounded-full">
            <div 
              className="bg-white h-1 rounded-full" 
              style={{ width: `${volume * 100}%` }}
            ></div>
          </div>
        </div>
      </div>
    </div>
  );
};

// Helper Components
const SectionHeader = ({ title, showAll = true }) => (
  <div className="flex items-center justify-between mb-6">
    <h2 className="text-2xl font-bold">{title}</h2>
    {showAll && (
      <button className="text-gray-400 hover:text-white text-sm font-medium uppercase tracking-wide">
        Show all
      </button>
    )}
  </div>
);

const PlaylistCard = ({ playlist, playTrack }) => (
  <div className="bg-gray-800 bg-opacity-50 p-4 rounded-lg hover:bg-opacity-75 transition-all cursor-pointer group">
    <div className="relative mb-4">
      <img 
        src={playlist.image} 
        alt={playlist.name}
        className="w-full aspect-square object-cover rounded-lg shadow-lg"
      />
      <button 
        onClick={(e) => {
          e.stopPropagation();
          playTrack(playlist.tracks[0], playlist.tracks);
        }}
        className="absolute bottom-2 right-2 w-12 h-12 bg-green-500 rounded-full flex items-center justify-center opacity-0 group-hover:opacity-100 transform translate-y-2 group-hover:translate-y-0 transition-all hover:bg-green-400"
      >
        <PlayIcon />
      </button>
    </div>
    <h3 className="font-medium mb-2 truncate">{playlist.name}</h3>
    <p className="text-sm text-gray-400 line-clamp-2">{playlist.description}</p>
  </div>
);

const TrackCard = ({ track, playTrack }) => (
  <div className="bg-gray-800 bg-opacity-50 p-4 rounded-lg hover:bg-opacity-75 transition-all cursor-pointer group">
    <div className="relative mb-4">
      <img 
        src={track.image} 
        alt={track.title}
        className="w-full aspect-square object-cover rounded-lg shadow-lg"
      />
      <button 
        onClick={(e) => {
          e.stopPropagation();
          playTrack(track);
        }}
        className="absolute bottom-2 right-2 w-12 h-12 bg-green-500 rounded-full flex items-center justify-center opacity-0 group-hover:opacity-100 transform translate-y-2 group-hover:translate-y-0 transition-all hover:bg-green-400"
      >
        <PlayIcon />
      </button>
    </div>
    <h3 className="font-medium mb-1 truncate">{track.title}</h3>
    <p className="text-sm text-gray-400 truncate">{track.artist}</p>
  </div>
);

// Icon Components (using simple SVG)
const HomeIcon = () => (
  <svg className="w-6 h-6" fill="currentColor" viewBox="0 0 20 20">
    <path d="M10.707 2.293a1 1 0 00-1.414 0l-7 7a1 1 0 001.414 1.414L4 10.414V17a1 1 0 001 1h2a1 1 0 001-1v-2a1 1 0 011-1h2a1 1 0 011 1v2a1 1 0 001 1h2a1 1 0 001-1v-6.586l.293.293a1 1 0 001.414-1.414l-7-7z" />
  </svg>
);

const SearchIcon = () => (
  <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
  </svg>
);

const LibraryIcon = () => (
  <svg className="w-6 h-6" fill="currentColor" viewBox="0 0 20 20">
    <path fillRule="evenodd" d="M3 4a1 1 0 011-1h4a1 1 0 010 2H6.414l2.293 2.293a1 1 0 01-1.414 1.414L5 6.414V8a1 1 0 01-2 0V4zm9 1a1 1 0 010-2h4a1 1 0 011 1v4a1 1 0 01-2 0V6.414l-2.293 2.293a1 1 0 11-1.414-1.414L13.586 5H12zm-9 7a1 1 0 012 0v1.586l2.293-2.293a1 1 0 111.414 1.414L6.414 15H8a1 1 0 010 2H4a1 1 0 01-1-1v-4zm13-1a1 1 0 011 1v4a1 1 0 01-1 1h-4a1 1 0 010-2h1.586l-2.293-2.293a1 1 0 111.414-1.414L15.586 13H14a1 1 0 01-1-1z" clipRule="evenodd" />
  </svg>
);

const PlusIcon = () => (
  <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 6v6m0 0v6m0-6h6m-6 0H6" />
  </svg>
);

const HeartIcon = () => (
  <svg className="w-6 h-6" fill="currentColor" viewBox="0 0 20 20">
    <path fillRule="evenodd" d="M3.172 5.172a4 4 0 015.656 0L10 6.343l1.172-1.171a4 4 0 115.656 5.656L10 17.657l-6.828-6.829a4 4 0 010-5.656z" clipRule="evenodd" />
  </svg>
);

const PlayIcon = () => (
  <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 20 20">
    <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM9.555 7.168A1 1 0 008 8v4a1 1 0 001.555.832l3-2a1 1 0 000-1.664l-3-2z" clipRule="evenodd" />
  </svg>
);

const PauseIcon = () => (
  <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 20 20">
    <path fillRule="evenodd" d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zM7 8a1 1 0 012 0v4a1 1 0 11-2 0V8zm5-1a1 1 0 00-1 1v4a1 1 0 102 0V8a1 1 0 00-1-1z" clipRule="evenodd" />
  </svg>
);

const SkipBackIcon = () => (
  <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 20 20">
    <path d="M8.445 14.832A1 1 0 0010 14v-2.798l5.445 3.63A1 1 0 0017 14V6a1 1 0 00-1.555-.832L10 8.798V6a1 1 0 00-1.555-.832l-6 4a1 1 0 000 1.664l6 4z" />
  </svg>
);

const SkipForwardIcon = () => (
  <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 20 20">
    <path d="M4.555 5.168A1 1 0 003 6v8a1 1 0 001.555.832L10 11.202V14a1 1 0 001.555.832l6-4a1 1 0 000-1.664l-6-4A1 1 0 0010 6v2.798L4.555 5.168z" />
  </svg>
);

const ShuffleIcon = () => (
  <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M7 16V4m0 0L3 8m4-4l4 4m6 0v12m0 0l4-4m-4 4l-4-4" />
  </svg>
);

const RepeatIcon = () => (
  <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15" />
  </svg>
);

const VolumeIcon = () => (
  <svg className="w-4 h-4" fill="currentColor" viewBox="0 0 20 20">
    <path fillRule="evenodd" d="M9.383 3.076A1 1 0 0110 4v12a1 1 0 01-1.617.793L4.1 13.1H2a1 1 0 01-1-1V8a1 1 0 011-1h2.1l4.283-3.693z" clipRule="evenodd" />
  </svg>
);

const DevicesIcon = () => (
  <svg className="w-4 h-4" fill="currentColor" viewBox="0 0 20 20">
    <path fillRule="evenodd" d="M3 5a2 2 0 012-2h10a2 2 0 012 2v8a2 2 0 01-2 2h-2.22l.123.489.804.804A1 1 0 0113 18H7a1 1 0 01-.707-1.707l.804-.804L7.22 15H5a2 2 0 01-2-2V5zm5.771 7H5V5h10v7H8.771z" clipRule="evenodd" />
  </svg>
);

const ChevronLeftIcon = () => (
  <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 20 20">
    <path fillRule="evenodd" d="M12.707 5.293a1 1 0 010 1.414L9.414 10l3.293 3.293a1 1 0 01-1.414 1.414l-4-4a1 1 0 010-1.414l4-4a1 1 0 011.414 0z" clipRule="evenodd" />
  </svg>
);

const ChevronRightIcon = () => (
  <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 20 20">
    <path fillRule="evenodd" d="M7.293 14.707a1 1 0 010-1.414L10.586 10 7.293 6.707a1 1 0 011.414-1.414l4 4a1 1 0 010 1.414l-4 4a1 1 0 01-1.414 0z" clipRule="evenodd" />
  </svg>
);

const UserIcon = () => (
  <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 20 20">
    <path fillRule="evenodd" d="M10 9a3 3 0 100-6 3 3 0 000 6zm-7 9a7 7 0 1114 0H3z" clipRule="evenodd" />
  </svg>
);

const MoreIcon = () => (
  <svg className="w-6 h-6" fill="currentColor" viewBox="0 0 20 20">
    <path d="M10 6a2 2 0 110-4 2 2 0 010 4zM10 12a2 2 0 110-4 2 2 0 010 4zM10 18a2 2 0 110-4 2 2 0 010 4z" />
  </svg>
);