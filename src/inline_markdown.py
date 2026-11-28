import re

from textnode import TextNode, TextType


def split_nodes_delimiter(
    old_nodes: list[TextNode], delimiter: str, text_type: TextType
) -> list[TextNode]:
    result: list[TextNode] = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            result.append(node)
        else:
            texts = node.text.split(delimiter)
            if len(texts) % 2 == 0:
                raise ValueError("invalid markdown, formatted section not closed")
            for i, text in enumerate(texts):
                if not text:
                    continue
                t_type = text_type if i % 2 == 1 else TextType.TEXT
                result.append(TextNode(text, t_type))
    return result


def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    result: list[TextNode] = []
    for node in old_nodes:
        if node.text_type == TextType.TEXT:
            texts = extract_markdown_images(node.text)
            if len(texts) == 0:
                result.append(node)
            else:
                remaining = node.text
                for text in texts:
                    sections = remaining.split(f"![{text[0]}]({text[1]})", 1)
                    if len(sections) != 2:
                        raise ValueError("invalid markdown, image section not closed")
                    before, after = sections
                    if before:
                        result.append(TextNode(before, TextType.TEXT))
                    result.append(TextNode(text[0], TextType.IMAGE, text[1]))
                    remaining = after
                if remaining:
                    result.append(TextNode(remaining, TextType.TEXT))
        else:
            result.append(node)
    return result


def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    result: list[TextNode] = []
    for node in old_nodes:
        if node.text_type == TextType.TEXT:
            texts = extract_markdown_links(node.text)
            if len(texts) == 0:
                result.append(node)
            else:
                remaining = node.text
                for text in texts:
                    sections = remaining.split(f"[{text[0]}]({text[1]})", 1)
                    if len(sections) != 2:
                        raise ValueError("invalid markdown, link section not closed")
                    before, after = sections
                    if before:
                        result.append(TextNode(before, TextType.TEXT))
                    result.append(TextNode(text[0], TextType.LINK, text[1]))
                    remaining = after
                if remaining:
                    result.append(TextNode(remaining, TextType.TEXT))
        else:
            result.append(node)
    return result


def extract_markdown_images(text: str) -> list[tuple[str, str]]:
    return re.findall(r"!\[(.*?)\]\((.*?)\)", text)


def extract_markdown_links(text: str) -> list[tuple[str, str]]:
    return re.findall(r"\[(.*?)\]\((.*?)\)", text)


def text_to_textnodes(text: str) -> list[TextNode]:
    nodes = [TextNode(text, TextType.TEXT)]
    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    return nodes
