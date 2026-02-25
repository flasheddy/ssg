import os
import shutil

from copy_static import copy_static
from generate_pages_recursive import generate_pages_recursive


def main():
    if os.path.exists("public"):
        shutil.rmtree("public")
    os.mkdir("public")
    copy_static("static", "public")
    generate_pages_recursive("content", "template.html", "public")


if __name__ == "__main__":
    main()
