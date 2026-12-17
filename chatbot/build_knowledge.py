"""Build the chatbot's knowledge file from the portfolio site's pages.

Run from the repository root:
    python chatbot/build_knowledge.py
"""

from pathlib import Path
import re

SITE_URL = "https://dianacjohn.github.io/portfolio"
REPO_ROOT = Path(__file__).resolve().parent.parent
OUTPUT = REPO_ROOT / "chatbot" / "knowledge.md"

# The pages the chatbot may answer from: file, page name, and address on the site.
PAGES = [
    ("src/pages/about.md", "About", "/about"),
    ("src/pages/resume.md", "Resume", "/resume"),
    ("src/pages/projects.md", "Portfolio", "/projects"),
    ("src/pages/how-i-built-this.md", "How I built this", "/how-i-built-this"),
]

FRONT_MATTER = re.compile(r"\A---\s*\n.*?\n---\s*\n", re.DOTALL)
MDX_COMMENT = re.compile(r"\{/\*.*?\*/\}", re.DOTALL)
BLOG_FILE = re.compile(r"(\d{4})-(\d{2})-(\d{2})-(.+)\.mdx?$")
TITLE = re.compile(r'^title:\s*"?(.*?)"?\s*$', re.MULTILINE)


def clean(text):
    """Remove the front matter and MDX comments, which the bot doesn't need."""
    text = FRONT_MATTER.sub("", text, count=1)
    text = MDX_COMMENT.sub("", text)
    return text.strip()


def blog_posts():
    """Find every blog post, with its title and address on the site."""
    posts = []
    for path in sorted((REPO_ROOT / "blog").glob("*.md*")):
        match = BLOG_FILE.match(path.name)
        if not match:
            continue
        year, month, day, slug = match.groups()
        title_match = TITLE.search(path.read_text(encoding="utf-8"))
        title = title_match.group(1) if title_match else slug
        posts.append((path, f"Blog post: {title}", f"/blog/{year}/{month}/{day}/{slug}"))
    return posts


def main():
    sources = [(REPO_ROOT / file, name, url) for file, name, url in PAGES] + blog_posts()
    sections = []
    for path, name, url in sources:
        body = clean(path.read_text(encoding="utf-8"))
        sections.append(f'<page name="{name}" url="{SITE_URL}{url}">\n{body}\n</page>')
        print(f"Added: {name}")

    text = "\n\n".join(sections) + "\n"
    OUTPUT.write_text(text, encoding="utf-8")
    print(f"\nWrote {OUTPUT.relative_to(REPO_ROOT)}")
    print(f"{len(sources)} pages, {len(text):,} characters, about {len(text) // 4:,} tokens")


if __name__ == "__main__":
    main()