import os
import shutil

ROOT_DIR = "."

RULES = {
    "pdf": "readables",
    "jpg": "images",
    "jpeg": "images",
    "png": "images",
    "stl": "3d_models",
    "step": "3d_models",
    "stp": "3d_models",
    "zip": "zips",
    "blend": "blender",
    "obj": "3d_models",
    "pptx": "presentations",
    "docx": "readables",
    "xlsx": "spreadsheets",
    "torrent": "torrents",
    "gif": "images",
    "exe": "executables",
    "mp4": "videos",
    "mkv": "videos",
    "blend1": "blender"
}

def organize(folder):
    for file in os.listdir(folder):
        path = os.path.join(folder, file)

        if not os.path.isfile(path):
            continue

        ext = file.split(".")[-1].lower()

        if ext in RULES:
            dest_folder = os.path.join(folder, RULES[ext])

            os.makedirs(dest_folder, exist_ok=True)

            dest_path = os.path.join(dest_folder, file)

            print(f"Moving {file} -> {RULES[ext]}/")

            shutil.move(path, dest_path)


if __name__ == "__main__":
    organize(ROOT_DIR)