"""Check that local HTML links resolve in a rendered Quarto book."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

root = Path("_book").resolve()
errors = []

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.targets = []

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if value and ((tag == "a" and key == "href") or
                          (tag in {"img", "script"} and key == "src") or
                          (tag == "link" and key == "href")):
                self.targets.append(value)

pages = list(root.rglob("*.html"))
if not (root / "index.html").is_file():
    raise SystemExit("Missing rendered homepage")

for page in pages:
    parser = Links()
    parser.feed(page.read_text(encoding="utf-8"))
    for link in parser.targets:
        parsed = urlsplit(link)
        if parsed.scheme or parsed.netloc or not parsed.path:
            continue
        path = unquote(parsed.path)
        if path.startswith("/stat364-textbook/"):
            target = root / path[len("/stat364-textbook/"):]
        elif path.startswith("/"):
            target = root / path.lstrip("/")
        else:
            target = page.parent / path
        if not target.exists():
            errors.append(f"{page.relative_to(root)}: {link}")

if errors:
    raise SystemExit("Broken local links:\n" + "\n".join(errors))
print(f"Checked local links and resources in {len(pages)} HTML pages.")
