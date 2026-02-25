import os
import shutil


def copy_static(src_dir="static", dst_dir="public"):
    if not os.path.exists(src_dir):
        raise FileNotFoundError(f"Source directory '{src_dir}' does not exist.")
    for name in os.listdir(src_dir):
        src_path = os.path.join(src_dir, name)
        dst_path = os.path.join(dst_dir, name)
        if os.path.isfile(src_path):
            print(f"copy: {os.path.abspath(src_path)} -> {os.path.abspath(dst_path)}")
            shutil.copy(src_path, dst_path)
        elif os.path.isdir(src_path):
            print(f"dir: {os.path.abspath(src_path)} -> {os.path.abspath(dst_path)}")
            os.mkdir(dst_path)
            copy_static(src_path, dst_path)
