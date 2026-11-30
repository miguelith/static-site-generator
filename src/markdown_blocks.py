from enum import Enum

from htmlnode import HTMLNode, ParentNode
from inline_markdown import text_to_textnodes
from textnode import TextNode, TextType, text_node_to_html_node


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    ULIST = "unordered_list"
    OLIST = "ordered_list"


def markdown_to_blocks(md: str) -> list[str]:
    return [block.strip() for block in md.split("\n\n") if block.strip()]


def block_to_block_type(block: str) -> BlockType:
    lines = block.split("\n")
    if block.startswith(("# ", "## ", "### ", "#### ", "##### ", "###### ")):
        return BlockType.HEADING
    if block.startswith("```"):
        if len(lines) == 1:
            if len(lines[0]) < 6 or not lines[0].endswith("```"):
                return BlockType.PARAGRAPH
        elif not lines[-1].startswith("```"):
            return BlockType.PARAGRAPH
        return BlockType.CODE
    if block.startswith(">"):
        for line in lines:
            if not line.startswith(">"):
                return BlockType.PARAGRAPH
        return BlockType.QUOTE
    if block.startswith("- "):
        for line in lines:
            if not line.startswith("- "):
                return BlockType.PARAGRAPH
        return BlockType.ULIST
    if block.startswith("1. "):
        for i, line in enumerate(lines):
            if not line.startswith(f"{i + 1}. "):
                return BlockType.PARAGRAPH
        return BlockType.OLIST
    return BlockType.PARAGRAPH


def markdown_to_html_node(markdown: str) -> HTMLNode:
    children: list[HTMLNode] = []
    for block in markdown_to_blocks(markdown):
        block_type = block_to_block_type(block)
        match block_type:
            case BlockType.PARAGRAPH:
                children.append(process_paragraph(block))
            case BlockType.HEADING:
                children.append(process_heading(block))
            case BlockType.ULIST:
                children.append(process_ulist(block))
            case BlockType.OLIST:
                children.append(process_olist(block))
            case BlockType.QUOTE:
                children.append(process_quote(block))
            case BlockType.CODE:
                children.append(process_code(block))
            case _:
                raise ValueError(f"Unhandled block type: {block_type}")
    return ParentNode("div", children)


def process_paragraph(text: str) -> HTMLNode:
    return ParentNode(
        "p", text_to_children(" ".join(t.strip() for t in text.split("\n")))
    )


def process_heading(text: str) -> HTMLNode:
    cleaned = " ".join(t.strip() for t in text.split("\n"))
    level = cleaned.split(" ")[0].count("#")
    return ParentNode(f"h{level}", text_to_children(cleaned[level + 1 :]))


def process_ulist(text: str) -> HTMLNode:
    children: list[HTMLNode] = []
    for line in text.split("\n"):
        children.append(ParentNode("li", text_to_children(line[2:])))
    return ParentNode("ul", children)


def process_olist(text: str) -> HTMLNode:
    children: list[HTMLNode] = []
    for line in text.split("\n"):
        children.append(
            ParentNode("li", text_to_children(line.split(". ", maxsplit=1)[1]))
        )
    return ParentNode("ol", children)


def process_quote(text: str) -> HTMLNode:
    return ParentNode(
        "blockquote",
        text_to_children(" ".join(t.lstrip(">").strip() for t in text.split("\n"))),
    )


def process_code(text: str) -> HTMLNode:
    return ParentNode(
        "pre",
        [
            ParentNode(
                "code",
                [
                    text_node_to_html_node(
                        TextNode(text.split("```")[1].removeprefix("\n"), TextType.TEXT)
                    )
                ],
            )
        ],
    )


def text_to_children(text: str) -> list[HTMLNode]:
    result = []
    for text_node in text_to_textnodes(text):
        result.append(text_node_to_html_node(text_node))

    return result
