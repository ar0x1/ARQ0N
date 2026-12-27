"""Data source connectors for Deep Research."""

from arq0n.connectors._stubs import (
    Attachment,
    BaseConnector,
    Document,
    SyncStatus,
)
from arq0n.connectors.store import KnowledgeStore

__all__ = ["Attachment", "BaseConnector", "Document", "KnowledgeStore", "SyncStatus"]

# Auto-register built-in connectors
import arq0n.connectors.obsidian  # noqa: F401

try:
    import arq0n.connectors.gmail  # noqa: F401
except ImportError:
    pass

try:
    import arq0n.connectors.gmail_imap  # noqa: F401
except ImportError:
    pass

try:
    import arq0n.connectors.gdrive  # noqa: F401
except ImportError:
    pass  # httpx may not be installed

try:
    import arq0n.connectors.notion  # noqa: F401
except ImportError:
    pass

try:
    import arq0n.connectors.granola  # noqa: F401
except ImportError:
    pass

try:
    import arq0n.connectors.gcontacts  # noqa: F401
except ImportError:
    pass

try:
    import arq0n.connectors.imessage  # noqa: F401
except ImportError:
    pass

try:
    import arq0n.connectors.apple_notes  # noqa: F401
except ImportError:
    pass

try:
    import arq0n.connectors.apple_music  # noqa: F401
except ImportError:
    pass

try:
    import arq0n.connectors.apple_contacts  # noqa: F401
except ImportError:
    pass

try:
    import arq0n.connectors.apple_calendar  # noqa: F401
except ImportError:
    pass

try:
    import arq0n.connectors.slack_connector  # noqa: F401
except ImportError:
    pass

try:
    import arq0n.connectors.outlook  # noqa: F401
except ImportError:
    pass

try:
    import arq0n.connectors.imap  # noqa: F401
except ImportError:
    pass

try:
    import arq0n.connectors.gcalendar  # noqa: F401
except ImportError:
    pass

try:
    import arq0n.connectors.dropbox  # noqa: F401
except ImportError:
    pass  # httpx may not be installed

try:
    import arq0n.connectors.whatsapp  # noqa: F401
except ImportError:
    pass

try:
    import arq0n.connectors.oura  # noqa: F401
except ImportError:
    pass

try:
    import arq0n.connectors.apple_health  # noqa: F401
except ImportError:
    pass

try:
    import arq0n.connectors.strava  # noqa: F401
except ImportError:
    pass

try:
    import arq0n.connectors.spotify  # noqa: F401
except ImportError:
    pass

try:
    import arq0n.connectors.google_tasks  # noqa: F401
except ImportError:
    pass

try:
    import arq0n.connectors.weather  # noqa: F401
except ImportError:
    pass

try:
    import arq0n.connectors.github_notifications  # noqa: F401
except ImportError:
    pass

try:
    import arq0n.connectors.hackernews  # noqa: F401
except ImportError:
    pass

try:
    import arq0n.connectors.news_rss  # noqa: F401
except ImportError:
    pass
