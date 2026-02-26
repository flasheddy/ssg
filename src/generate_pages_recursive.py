import os

from generate_page import generate_page


def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath="/"):
    if not os.path.exists(dir_path_content):
        raise FileNotFoundError(f"Directory '{dir_path_content}' was not found")
    for name in os.listdir(dir_path_content):
        content_path = os.path.join(dir_path_content, name)
        if name.endswith(".md"):
            name = name.replace(".md", ".html")
        dest_path = os.path.join(dest_dir_path, name)
        if os.path.isfile(content_path):
            generate_page(content_path, template_path, dest_path, basepath)
        elif os.path.isdir(content_path):
            os.makedirs((dest_path), exist_ok=True)
            generate_pages_recursive(content_path, template_path, dest_path, basepath)
