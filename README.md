# cnvrt — Image Converter (CLI)

**cnvrt** is a small command-line tool for converting image files between common formats (JPG, PNG, BMP, GIF, etc.).  
It is intended for local use, automation and learning. The tool converts either a comma‑separated list of filenames or `all` images in the current working folder and writes results into a `converted/` subfolder (original files are kept).

> **Use only on files you own or have permission to process.** The tool creates new files on disk.

---

## What it does (quick)

- Convert a list of files or `all` supported images in the current folder.
    
- Supported formats (input): `.jpg`, `.jpeg`, `.png`, `.bmp`, `.gif` (case‑insensitive).
    
- Output format: any format supported by Pillow (specify with argument, e.g. `png`, `jpg`).
    
- Outputs are saved to `./converted/` (created if missing).
    
- Intended to be run from the folder that contains the images (or use absolute paths if you modify the script).
    

---

## Prerequisites

- **Python 3.8+** installed and available as `python` in your PATH.
    
    - If `python` is not recognized, install Python from python.org and select _Add Python to PATH_, or use the full path to `python.exe` in the `.bat`.
        
- **Pillow** (PIL fork) installed:
    

```bash
python -m pip install --upgrade pip 
python -m pip install pillow
```

Recommended: create & activate a virtual environment before installing dependencies.

---

## Files (assumed already present)

Place these files in the same folder (e.g. `C:\Users\you\tools\cnvrt\`):

- `cnvrt.py` — the Python script.
    
- `cnvrt.bat` — Windows launcher.
    

**Suggested `cnvrt.bat` content (works when `.bat` and `.py` are colocated):**

```bat
@echo off
set script=%~n0.py
python "%~dp0%script%" %*
```

`%~dp0` expands to the directory where the `.bat` is located; `%*` forwards all CLI arguments.

---

## Usage / Syntax

Run the tool from a command prompt. The script operates relative to the **current working directory** (cwd):

```php-template
cnvrt <all | file1,file2,...> <format>
```

- `<all>` — convert every supported image in the current folder.
    
- `file1,file2,...` — comma‑separated filenames (no spaces unless quoted).
    
- `<format>` — target format (e.g. `png`, `jpg`, `bmp`, `gif`).
    

### Examples

From a folder that contains images:

```bat
cd D:\media\wallpapers cnvrt all png
```

Convert specific files:

```bat
cnvrt cat.jpg,dog.png bmp
```

If you keep `cnvrt.bat` in a folder that is included in PATH you can run `cnvrt` from any folder — the script will still use the _current working directory_ to look for files.

---

## Typical behavior

- The script creates a `converted/` folder inside the current folder and writes converted files there.
    
- Original filenames are preserved (only extension changes). E.g. `photo.JPG` → `converted/photo.png`.
    
- If a file is not found or is not a valid image, the script prints an error and continues.
    

---

## Troubleshooting

**`'python' is not recognized`**

- Python is not in PATH. Either add Python to PATH or edit `cnvrt.bat` to call the full path, e.g.:
    
	```bat
	"C:\Users\you\AppData\Local\Programs\Python\Python311\python.exe" "%~dp0cnvrt.py" %*
	```
    

**`python: can't open file '...cnvrt.py': [Errno 2] No such file or directory`**

- `.bat` expects `cnvrt.py` in the same directory as `.bat`. Put both files together or change the `.bat` to point to the real path, for example:

	```bat
	python "%~dp0subfolder\cnvrt.py" %*
	```
    

**No files converted / `converted/` is empty**

- Ensure you ran `cd` into the folder that contains the image files (the script uses the current working directory).
    
- Make sure image filenames have supported extensions (`.jpg`, `.jpeg`, `.png`, `.bmp`, `.gif`).
    
- Check printed error messages for invalid images or permission problems.
    

**Permission errors saving files**

- Ensure you have write permission for the folder. Avoid running as Administrator unnecessarily.
    

---

## Extensions & options you can add

If you want to extend `cnvrt.py`, useful options to implement next:

- `--quality N` for JPEG (`image.save(new_path, quality=N)`)
    
- `--resize WxH` to resize images before saving (`image.resize((W, H))`)
    
- `--overwrite` to replace originals (use with caution)
    
- Accept absolute paths (allow specifying files outside current folder)
    
- `--verbose` / logging mode
    
- Batch convert to multiple formats in one run
    

---

## Security & license

- This is an educational utility — do not use it to modify images you do not have rights to.
    
- No warranty. Use at your own risk.
    
- You may license as you prefer (MIT is common for small tools).
    

---

## Quick checklist to get started (copy/paste)

1. Ensure `cnvrt.py` and `cnvrt.bat` are in the same folder (for example `C:\Users\<you>\tools\cnvrt\`).
    
2. Add that folder to **Windows PATH** (System → Environment Variables → Path → Edit → New → add folder).
    
3. Install Pillow:
    
    ```bat
    python -m pip install pillow
    ```
    
4. Open a **new** CMD window (important after PATH changes).
    
5. Go to the folder with images:
    ```bat
    cd D:\media\wallpapers
    ```
    
6. Run:
    ```bat
    cnvrt all png
    ```
    

---

## If you want, I can also:

- Paste a ready-to-use `cnvrt.py` (full script) again, or
    
- Create a single universal `.bat` launcher template to auto-run any `.py` tool from the same folder, or
    
- Add an example `--quality`/`--resize` implementation to the script. Which would you like next?