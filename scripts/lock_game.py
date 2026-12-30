"""Put a game behind the password page at /game/.

Usage:   python scripts/lock_game.py NAME path/to/game/folder
Example: python scripts/lock_game.py one ../my-game-folder

NAME is the game's slot: "one" is the first game, "two" the second, and so on. It is public, so
keep it plain. Running it again with the same NAME replaces that game only.
It asks for the password, or reads it from the GAME_PASSWORD environment variable.
Every game needs its own password. Never write a password in any repo.
Needs: pip install cryptography

The game folder needs an index.html. Local scripts, styles, pictures and fonts named in the page or
in its styles are packed into one page. Files that the game loads later by itself (fetch, import,
new Image) are NOT packed: build those games into a single index.html first.
"""
import base64
import getpass
import hashlib
import json
import mimetypes
import os
import re
import sys
from pathlib import Path

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

ROUNDS = 600_000  # makes guessing passwords slow
GAMES = Path(os.environ.get("GAMES_FOLDER") or Path(__file__).resolve().parent.parent / "game")
AWAY = re.compile(r"^(data:|https?:|//|#|blob:)")


def b64(b):
    return base64.b64encode(b).decode()


def make_key(password, salt, rounds):
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt, rounds)


def as_data(path):
    kind = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    return f"data:{kind};base64,{b64(path.read_bytes())}"


def attr(tag, name):
    m = re.search(rf"""\b{name}\s*=\s*["']?([^"'\s>]+)""", tag, re.I)
    return m[1] if m else ""


def local(folder, link):
    """The file a link points to, or None if it is not a file of the game"""
    if not link or AWAY.match(link):
        return None
    path = (folder / re.split(r"[?#]", link)[0]).resolve()
    if not path.is_file():
        sys.exit(f"The page asks for {link}, but there is no such file.")
    return path


def pack(folder):
    """The whole game as one page"""
    page = (folder / "index.html").read_text(encoding="utf-8")

    def style(m):
        path = local(folder, attr(m[0], "href"))
        if not path or "stylesheet" not in attr(m[0], "rel").lower():
            return m[0]
        css = path.read_text(encoding="utf-8")
        return "<style>" + links(css, path.parent) + "</style>"

    def links(css, where):
        def one(m):
            path = local(where, m[2])
            return f'url("{as_data(path)}")' if path else m[0]
        return re.sub(r"""url\(\s*(["']?)([^"')]+)\1\s*\)""", one, css)

    def script(m):
        path = local(folder, attr(m[1], "src"))
        if not path:
            return m[0]
        code = path.read_text(encoding="utf-8")
        if attr(m[1], "type") == "module" and re.search(r"""^\s*(import|export)\b[^\n]*["']\.{0,2}/""", code, re.M):
            sys.exit(f"{path.name} imports other files. Build the game into a single index.html first.")
        rest = re.sub(r"""\s+src\s*=\s*("[^"]*"|'[^']*'|[^\s>]+)""", "", m[1], flags=re.I)
        return f"<script{rest}>" + re.sub(r"</(script)", r"<\\/\1", code, flags=re.I) + "</script>"

    def picture(m):
        path = local(folder, m[3])
        return m[1] + m[2] + as_data(path) + m[2] if path else m[0]

    page = re.sub(r"<link\b[^>]*>", style, page, flags=re.I)
    page = re.sub(r"""(<(?:img|audio|video|source)\b[^>]*?\ssrc=)(["'])([^"']+)\2""", picture, page, flags=re.I)
    return re.sub(r"<script\b([^>]*)>\s*</script>", script, page, flags=re.I)


def main():
    if len(sys.argv) != 3 or not re.fullmatch(r"[a-z0-9-]+", sys.argv[1]):
        sys.exit(__doc__)
    name, folder = sys.argv[1], Path(sys.argv[2]).resolve()
    password = (os.environ.get("GAME_PASSWORD") or getpass.getpass("Password: ")).strip()
    if len(password) < 10:
        sys.exit("Please use a password of at least 10 characters.")

    listing = GAMES / "games.json"
    games = json.loads(listing.read_text()) if listing.exists() else []
    for g in games:  # the password decides which game opens, so two games cannot share one
        if g["name"] == name:
            continue
        key = make_key(password, base64.b64decode(g["salt"]), g["rounds"])
        try:
            AESGCM(key).decrypt(base64.b64decode(g["iv"]), base64.b64decode(g["title"]), None)
        except InvalidTag:
            continue
        sys.exit("Another game already uses this password. Please choose a different one.")

    page = pack(folder)
    if "localStorage.clear(" in page:
        sys.exit("This game uses localStorage.clear(), which would delete the other games' saves. "
                 "Remove only its own saves with localStorage.removeItem(...) instead.")
    title = re.search(r"<title>(.*?)</title>", page, re.S | re.I)
    title = title[1].strip() if title else "Game"

    salt, iv, iv2 = os.urandom(16), os.urandom(12), os.urandom(12)
    box = AESGCM(make_key(password, salt, ROUNDS))
    GAMES.mkdir(parents=True, exist_ok=True)
    (GAMES / f"{name}.bin").write_bytes(iv2 + box.encrypt(iv2, page.encode(), None))
    entry = {"name": name, "rounds": ROUNDS, "salt": b64(salt), "iv": b64(iv),
             "title": b64(box.encrypt(iv, title.encode(), None))}
    if any(g["name"] == name for g in games):
        games = [entry if g["name"] == name else g for g in games]
    else:
        games.append(entry)
    listing.write_text(json.dumps(games, indent=1) + "\n")
    print(f"Locked as {name}: {(GAMES / (name + '.bin')).stat().st_size // 1024} KB. Games behind the page: {len(games)}")


main()
