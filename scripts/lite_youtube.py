"""Replace YouTube iframes with a lightweight preview (thumbnail + play button).

The real player (youtube-nocookie, autoplay) loads only when the visitor clicks.
A YouTube iframe pulls ~0.5-1 MB of scripts each; pages have up to 10 of them.
Runs on every deploy against _site, so source pages keep plain iframes.
"""
import pathlib
import re
import sys

IFRAME_RE = re.compile(
    r'<iframe[^>]*?src="https://www\.youtube(?:-nocookie)?\.com/embed/([A-Za-z0-9_-]{11})[^"]*"[^>]*?>\s*</iframe>',
    re.S)
TITLE_RE = re.compile(r'title="([^"]*)"')

STYLE = """<style>.ytl{position:absolute;inset:0;width:100%;height:100%;padding:0;border:0;cursor:pointer;background:#000;display:block}
.ytl img{width:100%;height:100%;object-fit:cover;display:block}
.ytl::after{content:"";position:absolute;left:50%;top:50%;width:68px;height:48px;margin:-24px 0 0 -34px;border-radius:12px;background:rgba(18,27,44,.82) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath fill='%23fff' d='M8 5v14l11-7z'/%3E%3C/svg%3E") center/26px no-repeat;transition:background-color .15s}
.ytl:hover::after,.ytl:focus-visible::after{background-color:#c4302b}
.short .ytl{position:relative}
.ytf{position:absolute;inset:0;width:100%;height:100%;border:0}
.short .ytf{position:relative}</style>"""

SCRIPT = """<script>document.addEventListener("click",function(e){var b=e.target.closest(".ytl");if(!b)return;var f=document.createElement("iframe");f.className="ytf";f.src="https://www.youtube-nocookie.com/embed/"+b.dataset.id+"?autoplay=1";f.title=b.dataset.title;f.allow="autoplay; encrypted-media; picture-in-picture; fullscreen";f.allowFullscreen=true;b.replaceWith(f);});</script>"""


def facade(m: re.Match) -> str:
    vid = m.group(1)
    t = TITLE_RE.search(m.group(0))
    title = t.group(1) if t else "Play video"
    return (f'<button type="button" class="ytl" data-id="{vid}" data-title="{title}" aria-label="Play: {title}">'
            f'<img src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" alt="" loading="lazy" decoding="async" width="480" height="360">'
            '</button>')


def main(root: str) -> None:
    pages = vids = 0
    for page in pathlib.Path(root).rglob("*.html"):
        s = page.read_text(encoding="utf-8")
        s2, n = IFRAME_RE.subn(facade, s)
        if not n:
            continue
        s2 = s2.replace("</head>", STYLE + "\n</head>", 1).replace("</body>", SCRIPT + "\n</body>", 1)
        page.write_text(s2, encoding="utf-8")
        pages += 1
        vids += n
    print(f"Lite YouTube: {vids} players on {pages} pages")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "_site")
