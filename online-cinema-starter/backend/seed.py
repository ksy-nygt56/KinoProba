
from database import SessionLocal, Base, engine
from models import Content
Base.metadata.create_all(bind=engine)
db = SessionLocal()
items = [
    Content(
        type="movie",
        title="Demo Movie",
        description="Описание демо-фильма.",
        year=2024, country="USA", genres="action,thriller",
        poster_url="https://via.placeholder.com/300x450?text=Poster",
        backdrop_url="https://via.placeholder.com/1280x720?text=Backdrop",
        trailer_url="https://test-streams.mux.dev/x36xhzz/x36xhzz.m3u8",
        sources=[
            {"quality":"1080p","lang":"ru","url":"https://test-streams.mux.dev/x36xhzz/x36xhzz.m3u8"},
            {"quality":"720p","lang":"en","url":"https://test-streams.mux.dev/x36xhzz/x36xhzz.m3u8"}
        ],
        subtitle_tracks=[
            {"lang":"ru","label":"Русские","url":"https://raw.githubusercontent.com/videojs/video.js/main/docs/example-playlist/hls-subtitle-example.vtt"},
            {"lang":"en","label":"English","url":"https://raw.githubusercontent.com/videojs/video.js/main/docs/example-playlist/hls-subtitle-example.vtt"}
        ]
    )
]
for it in items:
    db.add(it)
db.commit()
print("Seeded 1 item")
