from PIL import Image
import os
import sys

def img_convertor(path, new_format, output_folder):
    try:
        image = Image.open(path)
        base_name = os.path.splitext(os.path.basename(path))[0]
        new_path = os.path.join(output_folder, f"{base_name}.{new_format.lower()}")
        image.save(new_path)
        print(f"{path} → {new_path}")
    except FileNotFoundError:
        print(f"Soubor {path} nebyl nalezen.")
    except OSError:
        print(f"Soubor {path} není platný obrázek.")

def main():
    if len(sys.argv) != 3:
        print("Použití: cnvrt <soubor1,soubor2 | all> <format>")
        sys.exit(1)

    choose = sys.argv[1].strip()
    new_format = sys.argv[2].lower()

    folder = os.getcwd()
    output_folder = os.path.join(folder, "converted")
    os.makedirs(output_folder, exist_ok=True)

    if choose.lower() == "all":
        for file in os.listdir(folder):
            if file.lower().endswith((".jpg", ".jpeg", ".png", ".bmp", ".gif")):
                path = os.path.join(folder, file)
                img_convertor(path, new_format, output_folder)
    else:
        files_list = [x.strip() for x in choose.split(",")]
        for file in files_list:
            path = os.path.join(folder, file)
            img_convertor(path, new_format, output_folder)

if __name__ == "__main__":
    main()