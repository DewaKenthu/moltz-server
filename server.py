from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

# Agar bisa diakses dari device lain
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Simpan GAME_ID di memori
GAME_ID = None

class GameID(BaseModel):
    game_id: str

@app.get("/gameid")
def get_game_id():
    return {"game_id": GAME_ID}

@app.post("/gameid")
def set_game_id(data: GameID):
    global GAME_ID
    GAME_ID = data.game_id
    return {"status": "ok", "game_id": GAME_ID}

