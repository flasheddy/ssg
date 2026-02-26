import os
import re

from extract_title import extract_title
from markdown_to_html_node import markdown_to_html_node


def generate_page(from_path, template_path, dest_path):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    # Read the content from the source file
    with open(from_path, "r") as f:
        md = f.read()

    # Read the template from the template file
    with open(template_path, "r") as f:
        template = f.read()

    # Generate the HTML content from the Markdown content
    html = markdown_to_html_node(md).to_html()

    # Extract the title from the Markdown content
    title = extract_title(md)

    # Replace placeholders in the template with the generated HTML content and title
    new_html = (
        template.replace("{{ Title }}", title)
        .replace("{{ Content }}", html)
    )

    # Make sure right urls
    paths = re.findall(r'(.*/).*', dest_path)
    basepath = paths[0] if len(paths) > 0 else "/"
    new_html = new_html.replace('href="/', f'href="{basepath}').replace('src="/', f'src="{basepath}')

    # Write the new HTML content to a file at the destination path
    if not os.path.exists(dest_path):
        os.makedirs(os.path.dirname(dest_path), exist_ok=True)
    with open(dest_path, "w") as f:
        f.write(new_html)
