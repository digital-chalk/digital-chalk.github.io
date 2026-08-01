import os
import re
from datetime import datetime
import yaml


def define_env(env):
    @env.macro
    def latest_posts_by_month(posts_dir="docs/blog/posts"):
        # Check if path exists
        if not os.path.exists(posts_dir):
            return f"> ⚠️ **Macro Error:** Directory `{posts_dir}` was not found."

        posts = []
        for root, _, files in os.walk(posts_dir):
            for file in files:
                if file.endswith(".md") and file != "index.md":
                    filepath = os.path.join(root, file)
                    with open(filepath, "r", encoding="utf-8") as f:
                        content = f.read()

                    match = re.match(r"^---\s*\n(.*?)\n---\s*\n", content, re.DOTALL)
                    if match:
                        try:
                            meta = yaml.safe_load(match.group(1)) or {}
                            date_val = meta.get("date")
                            title = meta.get("title") or file.replace(".md", "").title()

                            if date_val:
                                if isinstance(date_val, str):
                                    dt = datetime.strptime(
                                        str(date_val).strip(), "%Y-%m-%d"
                                    )
                                else:
                                    dt = datetime.combine(date_val, datetime.min.time())

                                rel_url = "/" + os.path.relpath(
                                    filepath, "docs"
                                ).replace("\\", "/").replace(".md", "/")
                                posts.append(
                                    {"title": title, "date": dt, "url": rel_url}
                                )
                        except Exception as e:
                            pass

        if not posts:
            return f"> ⚠️ **Macro Warning:** Found `{posts_dir}`, but no `.md` files contain a valid `date:` front-matter field."

        posts.sort(key=lambda x: x["date"], reverse=True)

        grouped = {}
        for post in posts:
            month_key = post["date"].strftime("%B %Y")
            grouped.setdefault(month_key, []).append(post)

        lines = []
        for month, post_list in grouped.items():
            lines.append(f"### {month}\n")
            for p in post_list:
                formatted_date = p["date"].strftime("%b %d, %Y")
                lines.append(f"* [{p['title']}]({p['url']}) — *{formatted_date}*")
            lines.append("")

        return "\n".join(lines)

    @env.macro
    def lesson_list(folder_path=None):
        # If no path specified, use the directory of the current page being rendered
        if not folder_path:
            page = env.variables.get("page")
            if page and hasattr(page, "file"):
                folder_path = os.path.dirname(page.file.abs_src_path)
            else:
                folder_path = "docs"

        if not os.path.exists(folder_path):
            return f"> ⚠️ Directory `{folder_path}` not found."

        lessons = []
        # Match files starting with numbers followed by a dash (e.g. 00-setup.md, 01-intro.md)
        pattern = re.compile(r"^(\d+)-(.*)\.md$")

        for file in os.listdir(folder_path):
            match = pattern.match(file)
            if match:
                number = int(match.group(1))
                filepath = os.path.join(folder_path, file)

                # Try to extract 'title:' from front-matter, fallback to cleaned filename
                title = None
                with open(filepath, "r", encoding="utf-8") as f:
                    content = f.read()
                    if content.startswith("---"):
                        parts = content.split("---", 2)
                        if len(parts) >= 3:
                            try:
                                meta = yaml.safe_load(parts[1]) or {}
                                title = meta.get("title")
                            except Exception:
                                pass

                if not title:
                    # e.g., "00-setup.md" -> "Setup"
                    title = match.group(2).replace("-", " ").replace("_", " ").title()

                # Clean URL path for MkDocs link
                url_filename = file[:-3]  # Strip .md extension
                lessons.append(
                    {"num": number, "title": title, "url": f"./{url_filename}/"}
                )

        if not lessons:
            return "*No numbered lessons found in this directory.*"

        # Sort by the prefix number (00, 01, 02, 10...)
        lessons.sort(key=lambda x: x["num"])

        # Format as a Markdown list
        lines = []
        for l in lessons:
            lines.append(f"1. [{l['title']}]({l['url']})")

        return "\n".join(lines)
