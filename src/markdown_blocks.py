def markdown_to_blocks(md: str) -> list[str]:
    return [block.strip() for block in md.split("\n\n") if block]
