import React, { useState, useEffect } from "react";
import { BrowserRouter, Routes, Route } from "react-router-dom";
import "./App.css";
import { 
  Home, 
  Search, 
  Library, 
  Playlist, 
  Sidebar, 
  MusicPlayer, 
  TopBar 
} from "./components.js";

function App() {
  const [currentTrack, setCurrentTrack] = useState(null);
  const [isPlaying, setIsPlaying] = useState(false);
  const [currentTime, setCurrentTime] = useState(0);
  const [duration, setDuration] = useState(0);
  const [volume, setVolume] = useState(0.7);
  const [playlist, setPlaylist] = useState([]);
  const [currentPlaylistIndex, setCurrentPlaylistIndex] = useState(0);

  const playTrack = (track, playlistTracks = []) => {
    setCurrentTrack(track);
    setIsPlaying(true);
    if (playlistTracks.length > 0) {
      setPlaylist(playlistTracks);
      setCurrentPlaylistIndex(playlistTracks.findIndex(t => t.id === track.id));
    }
  };

  const togglePlay = () => {
    setIsPlaying(!isPlaying);
  };

  const nextTrack = () => {
    if (playlist.length > 0 && currentPlaylistIndex < playlist.length - 1) {
      const nextIndex = currentPlaylistIndex + 1;
      setCurrentPlaylistIndex(nextIndex);
      setCurrentTrack(playlist[nextIndex]);
    }
  };

  const prevTrack = () => {
    if (playlist.length > 0 && currentPlaylistIndex > 0) {
      const prevIndex = currentPlaylistIndex - 1;
      setCurrentPlaylistIndex(prevIndex);
      setCurrentTrack(playlist[prevIndex]);
    }
  };

  return (
    <div className="App">
      <BrowserRouter>
        <div className="flex h-screen bg-black text-white">
          <Sidebar />
          <div className="flex-1 flex flex-col">
            <TopBar />
            <div className="flex-1 overflow-y-auto">
              <Routes>
                <Route path="/" element={<Home playTrack={playTrack} />} />
                <Route path="/search" element={<Search playTrack={playTrack} />} />
                <Route path="/collection" element={<Library playTrack={playTrack} />} />
                <Route path="/playlist/:id" element={<Playlist playTrack={playTrack} />} />
              </Routes>
            </div>
          </div>
        </div>
        {currentTrack && (
          <MusicPlayer 
            track={currentTrack}
            isPlaying={isPlaying}
            currentTime={currentTime}
            duration={duration}
            volume={volume}
            onTogglePlay={togglePlay}
            onNextTrack={nextTrack}
            onPrevTrack={prevTrack}
            onSeek={setCurrentTime}
            onVolumeChange={setVolume}
          />
        )}
      </BrowserRouter>
    </div>
  );
}

export default App;