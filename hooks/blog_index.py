import os
import re

CATEGORIES_EN = {
    "technical": "Technical",
    "thoughts": "Thoughts",
    "notes": "Notes",
    "essay": "Essays",
}

CATEGORIES_ZH = {
    "technical": "技术",
    "thoughts": "思考",
    "notes": "笔记",
    "essay": "随笔",
}

CATEGORY_ORDER = ["technical", "thoughts", "notes", "essay"]

# Categories listed even before they contain a post.
ALWAYS_SHOW = {"notes"}


def _parse_post(filepath):
    """Read a blog post and return (title, category)."""
    title = os.path.basename(filepath).replace(".md", "").replace("_", " ")
    category = "essay"
    in_frontmatter = False
    frontmatter_done = False

    with open(filepath, "r", encoding="utf-8") as fh:
        for line in fh:
            stripped = line.strip()
            if not frontmatter_done:
                if stripped == "---" and not in_frontmatter:
                    in_frontmatter = True
                    continue
                if stripped == "---" and in_frontmatter:
                    frontmatter_done = True
                    continue
                if in_frontmatter:
                    m = re.match(r"^category:\s*(.+)", stripped)
                    if m:
                        category = m.group(1).strip().lower()
                    continue
            m = re.match(r"^#\s+(.+)", stripped)
            if m:
                title = m.group(1)
                break

    return title, category


def _date(filename):
    match = re.match(r"(\d{2})(\d{2})_(\d{2})", filename)
    if not match:
        return ""
    month, day, year = match.groups()
    return f"20{year}-{month}-{day}"


def on_page_markdown(markdown, page, **kwargs):
    directory, filename = os.path.split(page.file.abs_src_path)
    if os.path.basename(directory) != "blog":
        return markdown

    zh = os.path.basename(os.path.dirname(directory)) == "zh"
    labels = CATEGORIES_ZH if zh else CATEGORIES_EN
    category = page.meta.get("category", "essay")
    archive = filename == "index.md"
    page.meta.update(template="blog.html", locale="zh" if zh else "en",
                     archive=archive, post_date=_date(filename),
                     section=labels.get(category, category))

    groups = {}
    for name in os.listdir(directory):
        if name.endswith(".md") and name != "index.md" and not name.startswith("_"):
            title, cat = _parse_post(os.path.join(directory, name))
            groups.setdefault(cat, []).append((_date(name), name, title))

    for posts in groups.values():
        posts.sort(reverse=True)
    if not archive:
        page.meta["related"] = [
            (name[:-3], title) for _, name, title in groups.get(category, [])
            if name != filename
        ][:4]
        return markdown

    sections = []
    for cat in CATEGORY_ORDER + sorted(groups.keys() - set(CATEGORY_ORDER)):
        if cat not in groups and cat not in ALWAYS_SHOW:
            continue
        sections.append(f"### {labels.get(cat, cat)}\n")
        for date, name, title in groups.get(cat, []):
            sections.append(f'- <time datetime="{date}">{date}</time> [{title}]({name})')
        if not groups.get(cat):
            sections.append("- 敬请期待。" if zh else "- Coming soon.")
        sections.append("")
    return markdown.replace("<!-- blog-posts -->", "\n".join(sections))
