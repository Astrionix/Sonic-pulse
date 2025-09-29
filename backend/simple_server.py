from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

app = FastAPI(title="SonicPulse API", description="Music Streaming Backend", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "SonicPulse API - Music streaming backend"}

@app.get("/api/health")
async def health_check():
    return {"status": "healthy", "message": "SonicPulse API is running"}

@app.get("/api")
async def api_info():
    return {
        "name": "SonicPulse API",
        "version": "1.0.0",
        "status": "running",
        "endpoints": {
            "health": "/api/health",
            "root": "/"
        }
    }

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=5000) 