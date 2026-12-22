"""Usage: python -I fetch.py THEME URL [max_chars] [find_text]
Prints status, title and readable text; logs the fetch to sources/THEME.tsv as status, url, title, date.
Don't run two fetches at once with the same THEME: an entry can get lost."""
import sys, re, html, os, io, datetime, urllib.request, urllib.error

def fetch(url):
    """(status, title, text) for a page or PDF."""
    title = text = ""
    try:
        r = urllib.request.urlopen(urllib.request.Request(url, headers={
            "User-Agent": "Mozilla/5.0 (compatible; research-reader)", "Accept": "text/html,application/pdf,*/*"}), timeout=40)
        status, body, ct = r.status, r.read(15_000_000), r.headers.get("Content-Type", "")
        if "pdf" in ct or body[:4] == b"%PDF":
            try:
                from pypdf import PdfReader
                p = PdfReader(io.BytesIO(body)); title = "PDF"
                text = "\n".join((x.extract_text() or "") for x in p.pages[:40])
            except ImportError:
                status = "PDF-unreadable"
        else:
            s = body.decode("utf-8", "replace")
            m = re.search(r"<title[^>]*>(.*?)</title>", s, re.S | re.I)
            title = html.unescape(re.sub(r"\s+", " ", m.group(1))).strip() if m else ""
            s = re.sub(r"(?is)<(script|style|nav|svg|noscript)\b.*?</\1>", " ", s)
            text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()
    except urllib.error.HTTPError as e:
        status = e.code
    except Exception as e:
        status = "ERR " + type(e).__name__
    if status == 200 and len(text) < 300:
        status = "THIN"
    return status, title, text


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    theme, url = sys.argv[1], sys.argv[2]
    n = int(sys.argv[3]) if len(sys.argv) > 3 else 3000
    find = sys.argv[4] if len(sys.argv) > 4 else None
    status, title, text = fetch(url)
    log = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sources", theme + ".tsv")
    with open(log, "a", encoding="utf-8") as f:
        f.write(f"{status}\t{url}\t{title}\t{datetime.date.today()}\n")
    print("STATUS", status, "| TITLE", title, "| CHARS", len(text))
    i = max(0, text.lower().find(find.lower()) - 300) if find else 0
    print(text[i:i + n])


if __name__ == "__main__":
    main()
