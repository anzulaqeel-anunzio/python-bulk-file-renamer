# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel

import argparse
import sys
import os

# Add the current directory to sys.path so we can import the renamer package
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from renamer.core import FileRenamer

def main():
    parser = argparse.ArgumentParser(description="Bulk File Renamer CLI Tool")
    parser.add_argument("path", help="Directory path to scan for files")
    parser.add_argument("pattern", help="Regex pattern to match filenames (e.g., 'image_(\d+).jpg')")
    parser.add_argument("replacement", help="Replacement string (e.g., 'photo_\\1.jpg')")
    parser.add_argument("--recursive", "-r", action="store_true", help="Search recursively in subdirectories")
    parser.add_argument("--execute", "-x", action="store_true", help="Apply changes (default is dry-run)")

    args = parser.parse_args()

    if not os.path.exists(args.path):
        print(f"Error: Directory '{args.path}' does not exist.")
        sys.exit(1)

    renamer = FileRenamer(
        directory=args.path,
        pattern=args.pattern,
        replacement=args.replacement,
        recursive=args.recursive,
        dry_run=not args.execute
    )

    renamer.execute()

if __name__ == "__main__":
    main()

# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel
