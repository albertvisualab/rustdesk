"""Injecta rd.alberthub.stream i la clau pública al codi abans de compilar."""
from pathlib import Path
import re
import sys

disable_updates = len(sys.argv) > 1 and sys.argv[1].lower() == "true"

cfg = Path("libs/hbb_common/src/config.rs")
text = cfg.read_text(encoding="utf-8")

old_srv = 'pub const RENDEZVOUS_SERVERS: &[&str] = &["rs-ny.rustdesk.com"];'
new_srv = 'pub const RENDEZVOUS_SERVERS: &[&str] = &["rd.alberthub.stream"];'
assert old_srv in text, "ERROR: No trobo RENDEZVOUS_SERVERS a config.rs"
text = text.replace(old_srv, new_srv, 1)

pattern = r'pub const RS_PUB_KEY: &str = "[^"]+";'
assert re.search(pattern, text), "ERROR: No trobo RS_PUB_KEY a config.rs"
text = re.sub(pattern, 'pub const RS_PUB_KEY: &str = "wYYo+f5gXwF41qQb3A8bkkXh41BotYxDv23XpZ4YXCk=";', text, count=1)

assert "rs-ny.rustdesk.com" not in text, "ERROR: Encara queda rs-ny.rustdesk.com!"
cfg.write_text(text, encoding="utf-8")
print("OK: config.rs actualitzat -> rd.alberthub.stream")

if disable_updates:
    lib = Path("libs/hbb_common/src/lib.rs")
    ltext = lib.read_text(encoding="utf-8")
    old_upd = 'const URL: &str = "https://api.rustdesk.com/version/latest";'
    assert old_upd in ltext, "ERROR: No trobo URL d actualitzacions a lib.rs"
    lib.write_text(ltext.replace(old_upd, 'const URL: &str = "";', 1), encoding="utf-8")
    print("OK: comprovacio d'actualitzacions desactivada")
