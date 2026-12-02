import os
from pathlib import Path

from markdown_blocks import markdown_to_blocks, markdown_to_html_node


def extract_title(markdown: str) -> str:
    for block in markdown_to_blocks(markdown):
        if block.startswith("# "):
            return block.removeprefix("# ").strip()
    raise ValueError("There is no header")


def generate_page(
    from_path: str, template_path: str, dest_path: str, basepath: str
) -> None:
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    with open(from_path) as f:
        markdown = f.read()
    with open(template_path) as f:
        html = f.read()

    title = extract_title(markdown)
    content = markdown_to_html_node(markdown).to_html()
    html = (
        html.replace("{{ Title }}", title)
        .replace("{{ Content }}", content)
        .replace('href="/', f'href="{basepath}')
        .replace('src="/', f'src="{basepath}')
    )
    if dest_path:
        os.makedirs(os.path.dirname(dest_path), exist_ok=True)

    with open(dest_path, "w") as f:
        f.write(html)


def generate_pages_recursive(
    dir_path_content: str, template_path: str, dest_dir_path: str, basepath: str
) -> None:
    for item in os.listdir(dir_path_content):
        src = os.path.join(dir_path_content, item)
        dest = os.path.join(dest_dir_path, item)
        if os.path.isfile(src):
            if not src.endswith(".md"):
                continue
            generate_page(
                src, template_path, str(Path(dest).with_suffix(".html")), basepath
            )

        else:
            generate_pages_recursive(src, template_path, dest, basepath)
