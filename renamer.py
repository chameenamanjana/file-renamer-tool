import os

folder_path = os.getcwd()
print(f"Checking folder: {folder_path}")
files = os.listdir(folder_path)
print(files)