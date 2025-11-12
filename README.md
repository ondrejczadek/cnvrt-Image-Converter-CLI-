# cnvrt — Image Converter (CLI)

**cnvrt** is a simple Python command-line tool for converting image files between common formats such as JPG, PNG, BMP, GIF, TIFF — and now also **RAW formats (ARW, NEF, CR2, etc.)** using the `rawpy` library.  
It’s intended for local use, automation, and learning purposes.

The tool converts either:

- a comma-separated list of filenames, or
- `all` supported images in the current working directory,  
    and saves the converted files into a `converted/` subfolder (originals are kept).

> ⚠️ **Use only on images you own or have permission to process.**  
> The script creates new files on disk.

---

## What it does

- Converts **individual files** or **all supported images** in the current folder.
- Supports **common** and **RAW** formats for input:
  - `.jpg`, `.jpeg`, `.png`, `.bmp`, `.gif`, `.tiff`, `.arw`, `.cr2`, `.nef`

- Output formats: any format supported by Pillow (e.g. `png`, `jpg`, `tiff`, `bmp`, `gif`).
- Converted files are saved in `./converted/` (created automatically).
- Works directly from the folder that contains your images.

---

## Prerequisites

### 1. Install Python

- **Python 3.8+** must be installed and available in PATH.  
    If not, reinstall Python from [python.org](https://www.python.org/downloads/) and check _“Add Python to PATH”_ during installation.

### 2. Install dependencies

`python -m pip install --upgrade pip python -m pip install pillow rawpy imageio`

> `rawpy` is required for reading RAW formats like `.arw`, `.cr2`, `.nef`.  
> `imageio` is used for writing processed RAW files.

---

## 📂 File setup

Place these files together, e.g.:

`C:\Users\<you>\tools\cnvrt\ │ ├── cnvrt.py └── cnvrt.bat`

**Suggested `cnvrt.bat` (Windows launcher):**

`@echo off set script=%~n0.py python "%~dp0%script%" %*`

This allows you to run the tool from anywhere using `cnvrt`.

---

## Usage / Syntax

`cnvrt <all | file1,file2,...> <format>`

**Arguments:**

- `<all>` — convert every supported image in the current folder
- `file1,file2,...` — comma-separated filenames (no spaces unless quoted)
- `<format>` — target format (e.g. `png`, `jpg`, `tiff`)

**Examples:**

`cnvrt all png cnvrt photo1.jpg,photo2.arw tiff cnvrt image.nef jpg`

---

## Behavior

- Converts supported image formats (RAW or standard).
- RAW images (e.g. `.arw`) are processed using `rawpy` and saved as standard RGB images.
- Outputs are stored in a `converted/` folder in the current directory.
- Original filenames are preserved (only the extension changes).
- Invalid or missing files are skipped with an error message.

---

## Troubleshooting

**`OSError: cannot identify image file`**  
→ The file is not a supported image or is corrupted.

**`ModuleNotFoundError: No module named 'rawpy'`**  
→ You need to install the dependencies:

`python -m pip install pillow rawpy imageio`

**`'python' is not recognized`**  
→ Python is not in PATH. Use the full path to `python.exe` in the `.bat` file, for example:

`"C:\Users\<you>\AppData\Local\Programs\Python\Python312\python.exe" "%~dp0cnvrt.py" %*`

**No files converted / empty `converted/` folder**  
→ Make sure you’re in the correct directory (`cd` into the folder with the images) and the extensions match.

---

## Possible extensions

If you want to enhance `cnvrt.py`, consider adding:

- `--quality N` for JPEG export (e.g. `image.save(..., quality=N)`)
- `--resize WxH` to resize images before saving
- `--overwrite` to replace originals instead of creating `converted/`
- `--verbose` mode for detailed output
- Support for absolute file paths

---

## License & disclaimer

- Educational utility — do not use it to process files you do not own.
- No warranty. Use at your own risk.
- You may release under **MIT license** or similar open-source license.

---

## Quick start checklist

1. Copy `cnvrt.py` and `cnvrt.bat` into the same folder, e.g.  
    `C:\Users\<you>\tools\cnvrt\`
2. Add that folder to **PATH** (System → Environment Variables → Path → New → your folder).
3. Install dependencies:
    `python -m pip install pillow rawpy imageio`
4. Open a new CMD window.
5. Go to the folder with images:
    `cd D:\media\photos`
6. Run:
    `cnvrt all png`
