#!/usr/bin/env python3
"""
Comprehensive backend API tests for SonicPulse.
Tests all authentication, music data, playlist, and player endpoints.
"""
import asyncio
import httpx
import json
import os
from dotenv import load_dotenv
from pathlib import Path

# Load environment variables
load_dotenv(Path(__file__).parent / "frontend" / ".env")

# Get backend URL from environment
BACKEND_URL = os.getenv("REACT_APP_BACKEND_URL", "http://localhost:8001")
API_BASE = f"{BACKEND_URL}/api"

class SonicPulseAPITester:
    def __init__(self):
        self.client = httpx.AsyncClient(timeout=30.0)
        self.auth_token = None
        self.user_id = None
        self.test_results = []
        
    async def log_test(self, test_name: str, success: bool, details: str = ""):
        """Log test results."""
        status = "✅ PASS" if success else "❌ FAIL"
        print(f"{status} {test_name}")
        if details:
            print(f"    {details}")
        self.test_results.append({
            "test": test_name,
            "success": success,
            "details": details
        })
        
    async def test_auth_register(self):
        """Test user registration."""
        test_data = {
            "username": "musiclover2025",
            "email": "musiclover2025@sonicpulse.com",
            "password": "SecurePassword123!",
            "display_name": "Music Lover"
        }
        
        try:
            response = await self.client.post(f"{API_BASE}/auth/register", json=test_data)
            
            if response.status_code == 201 or response.status_code == 200:
                data = response.json()
                if "access_token" in data:
                    self.auth_token = data["access_token"]
                    await self.log_test("POST /api/auth/register", True, f"User registered successfully, token received")
                    return True
                else:
                    await self.log_test("POST /api/auth/register", False, "No access token in response")
                    return False
            else:
                await self.log_test("POST /api/auth/register", False, f"Status: {response.status_code}, Response: {response.text}")
                return False
                
        except Exception as e:
            await self.log_test("POST /api/auth/register", False, f"Exception: {str(e)}")
            return False
    
    async def test_auth_login(self):
        """Test user login."""
        test_data = {
            "email": "musiclover2025@sonicpulse.com",
            "password": "SecurePassword123!"
        }
        
        try:
            response = await self.client.post(f"{API_BASE}/auth/login", json=test_data)
            
            if response.status_code == 200:
                data = response.json()
                if "access_token" in data:
                    self.auth_token = data["access_token"]
                    await self.log_test("POST /api/auth/login", True, "Login successful, token received")
                    return True
                else:
                    await self.log_test("POST /api/auth/login", False, "No access token in response")
                    return False
            else:
                await self.log_test("POST /api/auth/login", False, f"Status: {response.status_code}, Response: {response.text}")
                return False
                
        except Exception as e:
            await self.log_test("POST /api/auth/login", False, f"Exception: {str(e)}")
            return False
    
    async def test_auth_me(self):
        """Test getting current user info."""
        if not self.auth_token:
            await self.log_test("GET /api/auth/me", False, "No auth token available")
            return False
            
        headers = {"Authorization": f"Bearer {self.auth_token}"}
        
        try:
            response = await self.client.get(f"{API_BASE}/auth/me", headers=headers)
            
            if response.status_code == 200:
                data = response.json()
                if "id" in data and "username" in data and "email" in data:
                    self.user_id = data["id"]
                    await self.log_test("GET /api/auth/me", True, f"User info retrieved: {data['username']} ({data['email']})")
                    return True
                else:
                    await self.log_test("GET /api/auth/me", False, "Missing required user fields in response")
                    return False
            else:
                await self.log_test("GET /api/auth/me", False, f"Status: {response.status_code}, Response: {response.text}")
                return False
                
        except Exception as e:
            await self.log_test("GET /api/auth/me", False, f"Exception: {str(e)}")
            return False
    
    async def test_tracks_popular(self):
        """Test getting popular tracks."""
        if not self.auth_token:
            await self.log_test("GET /api/tracks/popular", False, "No auth token available")
            return False
            
        headers = {"Authorization": f"Bearer {self.auth_token}"}
        
        try:
            response = await self.client.get(f"{API_BASE}/tracks/popular", headers=headers)
            
            if response.status_code == 200:
                data = response.json()
                if isinstance(data, list) and len(data) > 0:
                    track = data[0]
                    if "id" in track and "title" in track and "artist_name" in track:
                        await self.log_test("GET /api/tracks/popular", True, f"Retrieved {len(data)} popular tracks")
                        return True
                    else:
                        await self.log_test("GET /api/tracks/popular", False, "Track objects missing required fields")
                        return False
                else:
                    await self.log_test("GET /api/tracks/popular", False, "No tracks returned or invalid format")
                    return False
            else:
                await self.log_test("GET /api/tracks/popular", False, f"Status: {response.status_code}, Response: {response.text}")
                return False
                
        except Exception as e:
            await self.log_test("GET /api/tracks/popular", False, f"Exception: {str(e)}")
            return False
    
    async def test_search(self):
        """Test search functionality."""
        if not self.auth_token:
            await self.log_test("GET /api/search", False, "No auth token available")
            return False
            
        headers = {"Authorization": f"Bearer {self.auth_token}"}
        
        try:
            # Test search for "Weeknd" which should return results from seeded data
            response = await self.client.get(f"{API_BASE}/search?q=Weeknd", headers=headers)
            
            if response.status_code == 200:
                data = response.json()
                if "tracks" in data and "albums" in data and "artists" in data and "playlists" in data:
                    total_results = len(data["tracks"]) + len(data["albums"]) + len(data["artists"]) + len(data["playlists"])
                    if total_results > 0:
                        await self.log_test("GET /api/search", True, f"Search returned {total_results} total results")
                        return True
                    else:
                        await self.log_test("GET /api/search", False, "Search returned no results")
                        return False
                else:
                    await self.log_test("GET /api/search", False, "Search response missing required fields")
                    return False
            else:
                await self.log_test("GET /api/search", False, f"Status: {response.status_code}, Response: {response.text}")
                return False
                
        except Exception as e:
            await self.log_test("GET /api/search", False, f"Exception: {str(e)}")
            return False
    
    async def test_featured_playlists(self):
        """Test getting featured playlists."""
        if not self.auth_token:
            await self.log_test("GET /api/featured/playlists", False, "No auth token available")
            return False
            
        headers = {"Authorization": f"Bearer {self.auth_token}"}
        
        try:
            response = await self.client.get(f"{API_BASE}/featured/playlists", headers=headers)
            
            if response.status_code == 200:
                data = response.json()
                if isinstance(data, list) and len(data) > 0:
                    playlist = data[0]
                    if "id" in playlist and "name" in playlist and "tracks_count" in playlist:
                        await self.log_test("GET /api/featured/playlists", True, f"Retrieved {len(data)} featured playlists")
                        return True
                    else:
                        await self.log_test("GET /api/featured/playlists", False, "Playlist objects missing required fields")
                        return False
                else:
                    await self.log_test("GET /api/featured/playlists", False, "No playlists returned or invalid format")
                    return False
            else:
                await self.log_test("GET /api/featured/playlists", False, f"Status: {response.status_code}, Response: {response.text}")
                return False
                
        except Exception as e:
            await self.log_test("GET /api/featured/playlists", False, f"Exception: {str(e)}")
            return False
    
    async def test_user_playlists(self):
        """Test getting user's playlists."""
        if not self.auth_token:
            await self.log_test("GET /api/playlists", False, "No auth token available")
            return False
            
        headers = {"Authorization": f"Bearer {self.auth_token}"}
        
        try:
            response = await self.client.get(f"{API_BASE}/playlists", headers=headers)
            
            if response.status_code == 200:
                data = response.json()
                if isinstance(data, list):
                    # Should have at least the "Liked Songs" playlist created during registration
                    if len(data) >= 1:
                        playlist = data[0]
                        if "id" in playlist and "name" in playlist:
                            await self.log_test("GET /api/playlists", True, f"Retrieved {len(data)} user playlists")
                            return True
                        else:
                            await self.log_test("GET /api/playlists", False, "Playlist objects missing required fields")
                            return False
                    else:
                        await self.log_test("GET /api/playlists", True, "No user playlists found (expected for new user)")
                        return True
                else:
                    await self.log_test("GET /api/playlists", False, "Invalid response format")
                    return False
            else:
                await self.log_test("GET /api/playlists", False, f"Status: {response.status_code}, Response: {response.text}")
                return False
                
        except Exception as e:
            await self.log_test("GET /api/playlists", False, f"Exception: {str(e)}")
            return False
    
    async def test_create_playlist(self):
        """Test creating a new playlist."""
        if not self.auth_token:
            await self.log_test("POST /api/playlists", False, "No auth token available")
            return False
            
        headers = {"Authorization": f"Bearer {self.auth_token}"}
        test_data = {
            "name": "My Test Playlist",
            "description": "A playlist created during API testing",
            "public": True,
            "collaborative": False
        }
        
        try:
            response = await self.client.post(f"{API_BASE}/playlists", json=test_data, headers=headers)
            
            if response.status_code == 200 or response.status_code == 201:
                data = response.json()
                if "id" in data and "name" in data:
                    self.test_playlist_id = data["id"]
                    await self.log_test("POST /api/playlists", True, f"Created playlist: {data['name']}")
                    return True
                else:
                    await self.log_test("POST /api/playlists", False, "Playlist response missing required fields")
                    return False
            else:
                await self.log_test("POST /api/playlists", False, f"Status: {response.status_code}, Response: {response.text}")
                return False
                
        except Exception as e:
            await self.log_test("POST /api/playlists", False, f"Exception: {str(e)}")
            return False
    
    async def test_get_specific_playlist(self):
        """Test getting a specific playlist with tracks."""
        if not self.auth_token:
            await self.log_test("GET /api/playlists/{id}", False, "No auth token available")
            return False
            
        headers = {"Authorization": f"Bearer {self.auth_token}"}
        
        # Use a known playlist ID from seeded data
        playlist_id = "playlist_1"  # "Today's Top Hits" from seed data
        
        try:
            response = await self.client.get(f"{API_BASE}/playlists/{playlist_id}", headers=headers)
            
            if response.status_code == 200:
                data = response.json()
                if "id" in data and "name" in data and "tracks" in data:
                    await self.log_test("GET /api/playlists/{id}", True, f"Retrieved playlist: {data['name']} with {len(data['tracks'])} tracks")
                    return True
                else:
                    await self.log_test("GET /api/playlists/{id}", False, "Playlist response missing required fields")
                    return False
            else:
                await self.log_test("GET /api/playlists/{id}", False, f"Status: {response.status_code}, Response: {response.text}")
                return False
                
        except Exception as e:
            await self.log_test("GET /api/playlists/{id}", False, f"Exception: {str(e)}")
            return False
    
    async def test_add_track_to_playlist(self):
        """Test adding a track to a playlist."""
        if not self.auth_token or not hasattr(self, 'test_playlist_id'):
            await self.log_test("POST /api/playlists/{id}/tracks", False, "No auth token or test playlist available")
            return False
            
        headers = {"Authorization": f"Bearer {self.auth_token}"}
        
        # Use a known track ID from seeded data
        track_id = "track_1"  # "Blinding Lights" from seed data
        
        try:
            response = await self.client.post(
                f"{API_BASE}/playlists/{self.test_playlist_id}/tracks?track_id={track_id}", 
                headers=headers
            )
            
            if response.status_code == 200:
                data = response.json()
                if "message" in data:
                    await self.log_test("POST /api/playlists/{id}/tracks", True, "Track added to playlist successfully")
                    return True
                else:
                    await self.log_test("POST /api/playlists/{id}/tracks", False, "Invalid response format")
                    return False
            else:
                await self.log_test("POST /api/playlists/{id}/tracks", False, f"Status: {response.status_code}, Response: {response.text}")
                return False
                
        except Exception as e:
            await self.log_test("POST /api/playlists/{id}/tracks", False, f"Exception: {str(e)}")
            return False
    
    async def test_player_state_get(self):
        """Test getting player state."""
        if not self.auth_token:
            await self.log_test("GET /api/player/state", False, "No auth token available")
            return False
            
        headers = {"Authorization": f"Bearer {self.auth_token}"}
        
        try:
            response = await self.client.get(f"{API_BASE}/player/state", headers=headers)
            
            if response.status_code == 200:
                data = response.json()
                if "user_id" in data and "is_playing" in data and "volume" in data:
                    await self.log_test("GET /api/player/state", True, f"Retrieved player state for user")
                    return True
                else:
                    await self.log_test("GET /api/player/state", False, "Player state response missing required fields")
                    return False
            else:
                await self.log_test("GET /api/player/state", False, f"Status: {response.status_code}, Response: {response.text}")
                return False
                
        except Exception as e:
            await self.log_test("GET /api/player/state", False, f"Exception: {str(e)}")
            return False
    
    async def test_player_state_update(self):
        """Test updating player state."""
        if not self.auth_token:
            await self.log_test("PUT /api/player/state", False, "No auth token available")
            return False
            
        headers = {"Authorization": f"Bearer {self.auth_token}"}
        test_data = {
            "current_track_id": "track_1",
            "is_playing": True,
            "position": 30,
            "volume": 0.8
        }
        
        try:
            response = await self.client.put(f"{API_BASE}/player/state", json=test_data, headers=headers)
            
            if response.status_code == 200:
                data = response.json()
                if "message" in data:
                    await self.log_test("PUT /api/player/state", True, "Player state updated successfully")
                    return True
                else:
                    await self.log_test("PUT /api/player/state", False, "Invalid response format")
                    return False
            else:
                await self.log_test("PUT /api/player/state", False, f"Status: {response.status_code}, Response: {response.text}")
                return False
                
        except Exception as e:
            await self.log_test("PUT /api/player/state", False, f"Exception: {str(e)}")
            return False
    
    async def test_play_history_add(self):
        """Test adding play history."""
        if not self.auth_token:
            await self.log_test("POST /api/play-history", False, "No auth token available")
            return False
            
        headers = {"Authorization": f"Bearer {self.auth_token}"}
        test_data = {
            "track_id": "track_1",
            "duration_played": 180,
            "completed": True
        }
        
        try:
            response = await self.client.post(f"{API_BASE}/play-history", json=test_data, headers=headers)
            
            if response.status_code == 200:
                data = response.json()
                if "message" in data:
                    await self.log_test("POST /api/play-history", True, "Play history recorded successfully")
                    return True
                else:
                    await self.log_test("POST /api/play-history", False, "Invalid response format")
                    return False
            else:
                await self.log_test("POST /api/play-history", False, f"Status: {response.status_code}, Response: {response.text}")
                return False
                
        except Exception as e:
            await self.log_test("POST /api/play-history", False, f"Exception: {str(e)}")
            return False
    
    async def test_play_history_get(self):
        """Test getting play history."""
        if not self.auth_token:
            await self.log_test("GET /api/play-history", False, "No auth token available")
            return False
            
        headers = {"Authorization": f"Bearer {self.auth_token}"}
        
        try:
            response = await self.client.get(f"{API_BASE}/play-history", headers=headers)
            
            if response.status_code == 200:
                data = response.json()
                if isinstance(data, list):
                    await self.log_test("GET /api/play-history", True, f"Retrieved {len(data)} play history items")
                    return True
                else:
                    await self.log_test("GET /api/play-history", False, "Invalid response format")
                    return False
            else:
                await self.log_test("GET /api/play-history", False, f"Status: {response.status_code}, Response: {response.text}")
                return False
                
        except Exception as e:
            await self.log_test("GET /api/play-history", False, f"Exception: {str(e)}")
            return False
    
    async def test_unauthorized_access(self):
        """Test that protected endpoints require authentication."""
        try:
            # Test without auth token
            response = await self.client.get(f"{API_BASE}/tracks/popular")
            
            if response.status_code == 401 or response.status_code == 403:
                await self.log_test("Authentication Required", True, "Protected endpoints properly require authentication")
                return True
            else:
                await self.log_test("Authentication Required", False, f"Expected 401/403, got {response.status_code}")
                return False
                
        except Exception as e:
            await self.log_test("Authentication Required", False, f"Exception: {str(e)}")
            return False
    
    async def run_all_tests(self):
        """Run all API tests."""
        print("🎵 Starting SonicPulse Backend API Tests")
        print(f"🔗 Testing API at: {API_BASE}")
        print("=" * 60)
        
        # Test authentication flow
        print("\n🔐 Authentication Tests:")
        await self.test_unauthorized_access()
        await self.test_auth_register()
        await self.test_auth_login()
        await self.test_auth_me()
        
        # Test music data endpoints
        print("\n🎵 Music Data Tests:")
        await self.test_tracks_popular()
        await self.test_search()
        await self.test_featured_playlists()
        
        # Test playlist functionality
        print("\n📝 Playlist Tests:")
        await self.test_user_playlists()
        await self.test_create_playlist()
        await self.test_get_specific_playlist()
        await self.test_add_track_to_playlist()
        
        # Test player and history
        print("\n🎮 Player & History Tests:")
        await self.test_player_state_get()
        await self.test_player_state_update()
        await self.test_play_history_add()
        await self.test_play_history_get()
        
        # Summary
        print("\n" + "=" * 60)
        print("📊 Test Summary:")
        
        passed = sum(1 for result in self.test_results if result["success"])
        total = len(self.test_results)
        
        print(f"✅ Passed: {passed}/{total}")
        print(f"❌ Failed: {total - passed}/{total}")
        
        if total - passed > 0:
            print("\n❌ Failed Tests:")
            for result in self.test_results:
                if not result["success"]:
                    print(f"   - {result['test']}: {result['details']}")
        
        await self.client.aclose()
        return passed == total

async def main():
    """Main test runner."""
    tester = SonicPulseAPITester()
    success = await tester.run_all_tests()
    
    if success:
        print("\n🎉 All tests passed! SonicPulse backend is working correctly.")
        return 0
    else:
        print("\n⚠️  Some tests failed. Check the details above.")
        return 1

if __name__ == "__main__":
    import sys
    result = asyncio.run(main())
    sys.exit(result)