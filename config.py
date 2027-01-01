from os import getenv
from dotenv import load_dotenv

load_dotenv()


def _int(name: str, default: int = 0) -> int:
    return int(getenv(name) or default)


def _bool(name: str, default: bool = False) -> bool:
    return (getenv(name) or str(default)).strip().lower() in ("true", "1", "yes", "on")


class Config:
    def __init__(self):
        self.API_ID = _int("API_ID")
        self.API_HASH = getenv("API_HASH")
        self.BOT_TOKEN = getenv("BOT_TOKEN")
        self.MONGO_URL = getenv("MONGO_URL")
        self.DB_NAME = getenv("DB_NAME") or "AsianXMusic"

        self.LOGGER_ID = _int("LOGGER_ID")
        # ek ya zyada owner, space se alag
        self.OWNER_ID = [int(x) for x in (getenv("OWNER_ID") or "").replace(",", " ").split()]
        # co-owner / sudo (env wale /rmsudo se nahi hatte)
        self.SUDO_USERS = [int(x) for x in (getenv("SUDO_USERS") or "").replace(",", " ").split()]

        self.SESSIONS = [
            s for s in (getenv(k) for k in ("SESSION", "SESSION2", "SESSION3", "SESSION4", "SESSION5")) if s
        ]

        self.DURATION_LIMIT = _int("DURATION_LIMIT", 60) * 60
        self.SONG_DURATION_LIMIT = _int("SONG_DURATION_LIMIT", 30) * 60
        self.QUEUE_LIMIT = _int("QUEUE_LIMIT", 50)
        # autoplay: list itne gaano tak bharo, aur isse kam hote hi dobara bharo
        self.AUTOPLAY_POOL = max(_int("AUTOPLAY_POOL", 50), 1)
        self.AUTOPLAY_MIN = min(_int("AUTOPLAY_MIN", 35), self.AUTOPLAY_POOL)
        self.PLAYLIST_LIMIT = _int("PLAYLIST_LIMIT", 20)
        self.SERVER_PLAYLIST_LIMIT = _int("SERVER_PLAYLIST_LIMIT", 50)
        self.VIDEO_STREAM_LIMIT = _int("VIDEO_STREAM_LIMIT", 5)
        self.TG_FILE_LIMIT = _int("TG_FILE_LIMIT_MB", 200) * 1024 * 1024
        self.CLEANMODE_MINS = _int("CLEANMODE_MINS", 10)
        self.ASSISTANT_LEAVE_TIME = _int("ASSISTANT_LEAVE_TIME", 3600)

        self.AUTO_LEAVE = _bool("AUTO_LEAVE")
        self.AUTO_END = _bool("AUTO_END")
        self.AUTO_DOWNLOADS_CLEAR = _bool("AUTO_DOWNLOADS_CLEAR", True)
        self.PRIVATE_BOT_MODE = _bool("PRIVATE_BOT_MODE")
        self.THUMB_GEN = _bool("THUMB_GEN", True)
        self.VIDEO_PLAY = _bool("VIDEO_PLAY", True)
        self.LANG_CODE = getenv("LANG_CODE") or "en"
        # 0 = health check band
        self.HEALTH_PORT = _int("HEALTH_PORT")

        # Look: naam, font, button rang, thumbnail rang
        self.BOT_NAME = (getenv("BOT_NAME") or "").strip()[:64]
        self.FONT_STYLE = (getenv("FONT_STYLE") or "smallcaps").strip().lower()
        self.BUTTON_COLORS = _bool("BUTTON_COLORS", True)
        self.THEME_COLOR = (getenv("THEME_COLOR") or "").strip()

        # Sab optional: khali chhoda to button nahi dikhega
        self.SUPPORT_CHANNEL = getenv("SUPPORT_CHANNEL") or ""
        self.SUPPORT_CHAT = getenv("SUPPORT_CHAT") or "https://t.me/+b0lPcd9dy5kxOWJl"
        # Developer button (bina @)
        self.OWNER_USERNAME = (getenv("OWNER_USERNAME") or "Aadddiiiiiiiiiiiiiiiii").lstrip("@")
        self.BACKUP_CHAT = getenv("BACKUP_CHAT") or ""
        self.SOURCE_URL = getenv("SOURCE_URL") or ""
        # assistant sirf in chats ko khud join karega (default: koi nahi)
        self.ASSISTANT_JOIN = (getenv("ASSISTANT_JOIN") or "").split()
        # auto-leave in chat IDs ko chhod dega
        self.KEEP_CHATS = [int(x) for x in (getenv("KEEP_CHATS") or "").split()]

        # har screen ki alag image; env se URL dekar badal sakte hain
        for key, file in (
            ("DEFAULT_THUMB", "default"), ("PING_IMG", "ping"), 
            ("START_GROUP_IMG", "start_group"), ("HELP_IMG", "help"), ("STATS_IMG", "stats"),
            ("MOOD_IMG", "mood"), ("PLAYLIST_IMG", "playlist"),
            ("GAMES_IMG", "games"), ("ECONOMY_IMG", "economy"), ("HACK_IMG", "hack"),
            ("CARD_IMG", "card"), ("ROULETTE_IMG", "roulette"),
        ):
            setattr(self, key, getenv(key) or f"asian/assets/{file}.jpg")
        self.START_IMG = getenv("START_IMG") or "asian/assets/start.jpg"
        self.START_KIND = ""  # /ui se video / animation / photo
        self.COLOR_MAIN = (getenv("COLOR_MAIN") or "SUCCESS").upper()
        self.COLOR_OTHER = (getenv("COLOR_OTHER") or "PRIMARY").upper()
        # table wala card design (false = purana look)
        self.RICH_UI = _bool("RICH_UI", True)
        # true = quote wale messages table card ban jate hain; false = sirf quote
        self.CARD_UI = self.RICH_UI and _bool("CARD_UI", False)
        self.LOADING = getenv("LOADING") or "🎧 🎶 ⚡ 🔥 💫 🥀"
        self.START_ANIMATION = _bool("START_ANIMATION", True)
        self.START_ANIMATED = self.START_IMG.split("?")[0].lower().endswith((".mp4", ".gif"))

        self.COOKIES_URL = [u for u in (getenv("COOKIES_URL") or "").split() if u.startswith("https://")]
        self.SPOTIFY_CLIENT_ID = getenv("SPOTIFY_CLIENT_ID") or ""
        self.SPOTIFY_CLIENT_SECRET = getenv("SPOTIFY_CLIENT_SECRET") or ""
        self.CARBON_API = getenv("CARBON_API") or ""
        self.LYRICS_API = getenv("LYRICS_API") or "https://lrclib.net/api/search"

        self.HEROKU_API_KEY = getenv("HEROKU_API_KEY") or ""
        self.HEROKU_APP_NAME = getenv("HEROKU_APP_NAME") or ""
        # sirf /update command ke liye; startup par kuch pull nahi hota
        self.UPSTREAM_REPO = getenv("UPSTREAM_REPO") or ""
        self.UPSTREAM_BRANCH = getenv("UPSTREAM_BRANCH") or "main"

    def check(self):
        required = ["API_ID", "API_HASH", "BOT_TOKEN", "MONGO_URL", "LOGGER_ID", "OWNER_ID", "SESSIONS"]
        missing = [v for v in required if not getattr(self, v)]
        if missing:
            names = ", ".join("SESSION" if m == "SESSIONS" else m for m in missing)
            raise SystemExit(f"Missing required environment variables: {names}")
