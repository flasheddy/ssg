import os
import shutil
import sys

from copy_static import copy_static
from generate_pages_recursive import generate_pages_recursive


def main():
    basepath = sys.argv[1] if len(sys.argv) > 1 else "/"
    if os.path.exists(f"docs/{basepath}"):
        shutil.rmtree(f"docs/{basepath}")
    os.mkdir(f"docs/{basepath}")
    copy_static("static", f"docs/{basepath}")
    generate_pages_recursive("content", "template.html", f"docs/{basepath}")


if __name__ == "__main__":
    main()
