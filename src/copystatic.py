import os
import shutil


def copy_files_recursive(src: str, dest: str) -> None:
    if not os.path.exists(dest):
        os.mkdir(dest)

    for item in os.listdir(src):
        source_path = os.path.join(src, item)
        destination_path = os.path.join(dest, item)
        print(f" * {source_path} -> {destination_path}")
        if os.path.isfile(source_path):
            shutil.copy(source_path, destination_path)
        else:
            copy_files_recursive(source_path, destination_path)
