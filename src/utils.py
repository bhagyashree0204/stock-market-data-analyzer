import os

def create_folders():
    folders = ["data", "outputs", "images", "reports"]

    for folder in folders:
        os.makedirs(folder, exist_ok=True)