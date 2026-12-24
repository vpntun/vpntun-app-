import os
import re

# Что и на что меняем
REPLACEMENTS = [
    ("app.hiddify.com", "ru.vpntun.app"),
    ("hiddify.com", "vpntun.ru"),
    ("support@hiddify.com", "support@vpntun.ru"),
    ("Hiddify Next", "Vpntun"),
    ("Hiddify", "Vpntun"),
    ("hiddify-app", "vpntun-app"),
]

# Какие файлы трогаем
EXTENSIONS = (
    ".dart", ".yaml", ".yml", ".xml", ".gradle", ".kts",
    ".plist", ".pbxproj", ".swift", ".kt", ".java", ".json",
    ".arb", ".md", ".txt", ".cmake", ".cpp", ".h", ".rc"
)

# Какие папки пропускаем
IGNORE_DIRS = {".git", ".github", "build", ".dart_tool", "node_modules"}

def should_process(path):
    return path.endswith(EXTENSIONS)

def process_file(filepath):
    try:
        with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read()
    except Exception:
        return False

    new_content = content
    for old, new in REPLACEMENTS:
        new_content = new_content.replace(old, new)

    if new_content != content:
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(new_content)
        print(f"Updated: {filepath}")
        return True
    return False

def main():
    count = 0
    for root, dirs, files in os.walk("."):
        dirs[:] = [d for d in dirs if d not in IGNORE_DIRS]
        for file in files:
            filepath = os.path.join(root, file)
            if should_process(filepath) and process_file(filepath):
                count += 1
    print(f"\nГотово! Обновлено файлов: {count}")

if __name__ == "__main__":
    main()
