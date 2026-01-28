
from textnode import text_node_to_html_node
from inline_markdown import text_to_textnodes
from inline_markdown import markdown_to_blocks
from htmlnode import LeafNode, ParentNode
from enum import Enum


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED = "unordered_list"
    ORDERED = "ordered_list"
    
    
   
def block_to_block_type(markdown):
    if markdown.startswith(("#", "##", "###", "####", "#####", "######")):
        # Make sure there's a space after the #'s
        if markdown.startswith("# ") or markdown.startswith("## ") or markdown.startswith("### ") or \
           markdown.startswith("#### ") or markdown.startswith("##### ") or markdown.startswith("###### "):
            return BlockType.HEADING
    lines = markdown.split('\n')
    if all(line.startswith("> ") for line in lines):
        return BlockType.QUOTE
    if markdown.startswith("- "):
        return BlockType.UNORDERED
    line_count = markdown.count('\n') + 1
    is_ordered = True
    for i, line in enumerate(lines):
        if not line.startswith(f"{i + 1}. "):
            is_ordered = False
            break
    if is_ordered:
        return BlockType.ORDERED
    if markdown.startswith("```\n") and markdown.endswith("```"):
        return BlockType.CODE
    return BlockType.PARAGRAPH


def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    children = []
    
    for block in blocks:
        block_type = block_to_block_type(block)

        if block_type == BlockType.PARAGRAPH:
            text_nodes = text_to_textnodes(block)
            ppchildren = [text_node_to_html_node(node) for node in text_nodes]
            node = ParentNode("p", ppchildren)
        elif block_type == BlockType.HEADING:
            level = 0 
            for char in block:
                if char == "#":
                    level += 1
                else:
                    break
            heading_text = block[level:].strip()
            text_node = LeafNode(None, heading_text)
            node = ParentNode(f"h{level}", [text_node])
        elif block_type == BlockType.CODE:
            code_text = block.strip("```").strip()
            code_node = LeafNode("code", code_text)
            node = ParentNode("pre", [code_node])
        elif block_type == BlockType.QUOTE:
            lines = block.split('\n')
            quote_lines = [line[2:] for line in lines]  
            quote_text = '\n'.join(quote_lines)
            quote_node = LeafNode(None, quote_text)
            node = ParentNode("blockquote", [quote_node])
        elif block_type == BlockType.UNORDERED:
            # Split into lines and remove "- " from each
            lines = block.split('\n')
            list_items = []
            
            for line in lines:
                # Remove the "- " prefix (first 2 characters)
                item_text = line[2:]
                # Create a list item node
                item_node = ParentNode("li", [LeafNode(None, item_text)])
                list_items.append(item_node)
            
            # Create the <ul> with all <li> children
            node = ParentNode("ul", list_items)
        elif block_type == BlockType.ORDERED:
            # Split into lines
            lines = block.split('\n')
            list_items = []
            
            for line in lines:
                # Remove the number and ". " prefix
                # Find where ". " appears and take everything after it
                item_text = line.split(". ", 1)[1]  # Split on ". ", take second part
                
                # Create a list item node
                item_node = ParentNode("li", [LeafNode(None, item_text)])
                list_items.append(item_node)
            
            # Create the <ol> with all <li> children
            node = ParentNode("ol", list_items)
        
        children.append(node)

    return ParentNode("div", children)


def extract_title(markdown):
    if markdown.startswith("# "):
        return markdown
    else:
        raise Exception("no heada no chedda yo")
    