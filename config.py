import os

class Config(object):
    BOT_TOKEN = os.environ.get("BOT_TOKEN", "8627978661:AAEn13qX-4qyX0kCCdvjIhepSRwsl4xj66w")
    DB_NAME = os.environ.get("DB_NAME", "classplus_bot")
    API_ID = os.environ.get("API_ID", "34422904")
    API_HASH = os.environ.get("API_HASH", "7e0002469784f47fc08a6b3d93d7ebed")
    DB_URL = os.environ.get("DB_URL", "mongodb+srv://adarshppandey937:uIoPcln9vXQBF0vP@cluster0.o9mn6hb.mongodb.net/?")
    LOG_CHANNEL = os.environ.get("LOG_CHANNEL", "-100XXXXXXXXXX")
    USERLINK = os.environ.get("USERLINK", "https://t.me/YourChannel")
    TUTORIAL_VIDEO = os.environ.get("TUTORIAL_VIDEO", "https://t.me/YourChannel")

    # ─── Owner & Admin ──────────────────────────────────────────────────────
    # Owner — hardcoded, always has full access
    OWNER_ID = 5349573682

    # Extra admins from env (comma-separated IDs), e.g. "123456,789012"
    _extra_admins_env = os.environ.get("ADMIN_IDS", "")
    _extra = [int(x.strip()) for x in _extra_admins_env.split(",") if x.strip().isdigit()]

    # Full admin list = owner + env admins
    ADMIN_IDS: list = [OWNER_ID] + _extra

    # Legacy single ADMIN_ID kept for backward compat (points to owner)
    ADMIN_ID = OWNER_ID

    @classmethod
    def is_admin(cls, user_id: int) -> bool:
        """Return True if user_id is owner or any admin."""
        return user_id in cls.ADMIN_IDS

    @classmethod
    def is_owner(cls, user_id: int) -> bool:
        """Return True only for the owner."""
        return user_id == cls.OWNER_ID
