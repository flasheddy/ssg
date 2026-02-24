def markdown_to_blocks(markdown):
    blocks = []
    raw_blocks = markdown.split("\n\n")
    for raw_block in raw_blocks:
        if raw_block.strip():
            blocks.append(raw_block.strip())

    return blocks
