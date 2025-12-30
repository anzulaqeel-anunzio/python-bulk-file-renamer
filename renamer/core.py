# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel

import os
import re
import sys

class FileRenamer:
    def __init__(self, directory, pattern, replacement, recursive=False, dry_run=True):
        self.directory = directory
        self.pattern = pattern
        self.replacement = replacement
        self.recursive = recursive
        self.dry_run = dry_run
        self.regex = re.compile(pattern)

    def scan_files(self):
        matches = []
        for root, dirs, files in os.walk(self.directory):
            if not self.recursive and root != self.directory:
                continue
                
            for filename in files:
                if self.regex.search(filename):
                    full_path = os.path.join(root, filename)
                    new_filename = self.regex.sub(self.replacement, filename)
                    new_full_path = os.path.join(root, new_filename)
                    
                    if full_path != new_full_path:
                        matches.append((full_path, new_full_path))
        return matches

    def execute(self):
        plan = self.scan_files()
        
        if not plan:
            print("No files matched the pattern.")
            return

        print(f"Found {len(plan)} files to rename:")
        for old, new in plan:
            print(f"  [OLD] {old}")
            print(f"  [NEW] {new}")
            print("-" * 40)

        if self.dry_run:
            print("\n[DRY RUN] No changes were made. Use --execute to apply changes.")
            return

        confirm = input("\nProceed with renaming? (y/N): ").lower()
        if confirm != 'y':
            print("Operation cancelled.")
            return

        success_count = 0
        errors = []

        for old, new in plan:
            try:
                os.rename(old, new)
                print(f"Renamed: {os.path.basename(old)} -> {os.path.basename(new)}")
                success_count += 1
            except Exception as e:
                errors.append(f"Error renaming {old}: {e}")

        print(f"\nCompleted. Renamed {success_count} files.")
        if errors:
            print("\nErrors encountered:")
            for err in errors:
                print(f"  {err}")

# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel
