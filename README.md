# Bulk File Renamer

A powerful, regex-based command-line utility for renaming files in bulk. It supports preview mode (dry-run) by default to prevent accidental data loss and allows recursive directory scanning.

<!-- Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742 -->

## Features

*   **Regex Support**: Use standard Python regular expressions for flexible matching.
*   **Group Replacement**: Capture groups in your pattern (e.g., `(\d+)`) and use them in the replacement (e.g., `\1`).
*   **Safety First**: runs in "Dry Run" mode by default, showing you exactly what will happen before it happens.
*   **Recursive Mode**: Optionally process files in all subdirectories.
*   **Cross-Platform**: Works on Windows, macOS, and Linux.

## Requirements

*   Python 3.6+

## Installation

No installation required. Just clone the repository and run the script.

## Usage

```bash
python run_renamer.py [path] [pattern] [replacement] [flags]
```

### Arguments

*   `path`: The directory containing the files you want to rename.
*   `pattern`: The regex pattern to match (in quotes).
*   `replacement`: The replacement string (in quotes).
*   `--recursive`, `-r`: Scan subdirectories.
*   `--execute`, `-x`: Actually perform the rename. Omit this flag for a dry run.

### Examples

**1. Basic Rename (Dry Run)**
Change files like `IMG_001.jpg` to `photo_001.jpg`
```bash
python run_renamer.py ./my_photos "IMG_(\d+).jpg" "photo_\1.jpg"
```

**2. Execute the Rename**
Apply the changes from the previous example
```bash
python run_renamer.py ./my_photos "IMG_(\d+).jpg" "photo_\1.jpg" --execute
```

**3. Change Extensions**
Convert all `.txt` files to `.md`
```bash
python run_renamer.py ./docs "(.*)\.txt" "\1.md" -x
```

## Contributing

Developed for Anunzio International by Anzul Aqeel.
Contact: +971545822608 or +971585515742

## License

MIT License. See [LICENSE](LICENSE) for details.


---
### 🔗 Part of the "Ultimate Utility Toolkit"
This tool is part of the **[Anunzio International Utility Toolkit](https://github.com/anzulaqeel-anunzio/ultimate-utility-toolkit)**.
Check out the full collection of **180+ developer tools, scripts, and templates** in the master repository.

Developed for Anunzio International by Anzul Aqeel.
