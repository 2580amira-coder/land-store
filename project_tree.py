import os

EXCLUDE = {"venv", "__pycache__", ".git", ".idea"}

def tree(path, prefix=""):
    items = [i for i in os.listdir(path) if i not in EXCLUDE]

    for index, item in enumerate(sorted(items)):
        full_path = os.path.join(path, item)
        connector = "└── " if index == len(items)-1 else "├── "

        print(prefix + connector + item)

        if os.path.isdir(full_path):
            extension = "    " if index == len(items)-1 else "│   "
            tree(full_path, prefix + extension)

print(os.path.basename(os.getcwd()))
tree(os.getcwd())