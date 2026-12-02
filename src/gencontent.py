import os

from markdown_blocks import markdown_to_blocks, markdown_to_html_node


def extract_title(markdown: str) -> str:
    for block in markdown_to_blocks(markdown):
        if block.startswith("# "):
            return block.removeprefix("# ").strip()
    raise ValueError("There is no header")


def generate_page(from_path: str, template_path: str, dest_path: str) -> None:
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    with open(from_path) as f:
        markdown = f.read()
    with open(template_path) as f:
        html = f.read()

    title = extract_title(markdown)
    content = markdown_to_html_node(markdown).to_html()
    html = html.replace("{{ Title }}", title).replace("{{ Content }}", content)
    if dest_path:
        os.makedirs(os.path.dirname(dest_path), exist_ok=True)

    with open(dest_path, "w") as f:
        f.write(html)
