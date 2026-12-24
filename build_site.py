from html import escape
from pathlib import Path
import re

ROOT = Path(__file__).parent
MARKDOWN = ROOT / 'posts.md'
PAGE = ROOT / 'index.html'


def render_inline(text: str) -> str:
    safe = escape(text)
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", safe)


def render_posts(markdown: str) -> str:
    groups = []
    group = None
    for raw_line in markdown.splitlines():
        line = raw_line.strip()
        if line.startswith('# '):
            group = {'title': line[2:].strip(), 'items': []}
            groups.append(group)
        elif line.startswith('-') and group is not None:
            item = line[1:].strip()
            if item:
                group['items'].append(item)

    sections = []
    for group in groups:
        items = ''.join(f'<li>{render_inline(item)}</li>' for item in group['items'])
        sections.append(
            '<section class="person">'
            f'<h2>{escape(group["title"])}</h2>'
            f'<ul>{items}</ul>'
            '</section>'
        )
    return '<div class="people">' + ''.join(sections) + '</div>'


def build() -> None:
    page = PAGE.read_text()
    begin = '<!-- POSTS START -->'
    finish = '<!-- POSTS END -->'
    before, remainder = page.split(begin, 1)
    _, after = remainder.split(finish, 1)
    PAGE.write_text(before + begin + '\n' + render_posts(MARKDOWN.read_text()) + '\n' + finish + after)


if __name__ == '__main__':
    build()
