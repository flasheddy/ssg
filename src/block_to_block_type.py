import re
from enum import Enum


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


def block_to_block_type(block):
    if re.fullmatch(r"```\n[\s\S]+?```", block):
        return BlockType.CODE

    raw_lines = block.split("\n")
    lines = []
    for raw_line in raw_lines:
        line = raw_line.lstrip()
        if line:
            lines.append(line)

    if all(line.startswith("#") for line in lines):
        valid = 0
        for line in lines:
            num_hash = line.count("#")
            if num_hash < 1 or num_hash > 6:
                break
            if line[num_hash] != " ":
                break
            valid += 1
        if valid == len(lines):
            return BlockType.HEADING

    if all(line.startswith(">") for line in lines):
        return BlockType.QUOTE

    if all(line.startswith("- ") for line in lines):
        return BlockType.UNORDERED_LIST

    if all(line.startswith(f"{i + 1}. ") for i, line in enumerate(lines)):
        return BlockType.ORDERED_LIST

    return BlockType.PARAGRAPH
