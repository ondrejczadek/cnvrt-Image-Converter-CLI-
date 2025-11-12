from PIL import Image
import rawpy
import imageio.v2 as imageio
import os
import sys

def img_convertor(path, new_format, output_folder):
    try:
        base_name = os.path.splitext(os.path.basename(path))[0]
        new_path = os.path.join(output_folder, f"{base_name}.{new_format.lower()}")

        # Pokud je to ARW (Sony RAW)
        if path.lower().endswith(".arw"):
            with rawpy.imread(path) as raw:
                rgb = raw.postprocess(
                    use_camera_wb=True,           
                    no_auto_bright=True,          
                    gamma=(2.2, 4.5),             
                    output_bps=8,
                    bright=1.25
                )
                imageio.imwrite(new_path, rgb)
        else:
            image = Image.open(path)
            image.save(new_path)

        print(f"{path} → {new_path}")
    except FileNotFoundError:
        print(f"Soubor {path} nebyl nalezen.")
    except OSError:
        print(f"Soubor {path} není platný obrázek nebo formát není podporován.")

def main():
    if len(sys.argv) != 3:
        print("Použití: cnvrt <soubor1,soubor2 | all> <format>")
        sys.exit(1)

    choose = sys.argv[1].strip()
    new_format = sys.argv[2].lower()

    folder = os.getcwd()
    output_folder = os.path.join(folder, "converted")
    os.makedirs(output_folder, exist_ok=True)

    supported_formats = (".jpg", ".jpeg", ".png", ".bmp", ".gif", ".tiff", ".arw")

    if choose.lower() == "all":
        for file in os.listdir(folder):
            if file.lower().endswith(supported_formats):
                path = os.path.join(folder, file)
                img_convertor(path, new_format, output_folder)
    else:
        files_list = [x.strip() for x in choose.split(",")]
        for file in files_list:
            path = os.path.join(folder, file)
            img_convertor(path, new_format, output_folder)

if __name__ == "__main__":
    main()