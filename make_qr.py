from pathlib import Path
import qrcode

def get_input(prompt) -> str:
    """Repeat the supplied prompt until input is not empty or whitespace-only.

    Return a string with surrounding whitespace removed, preserving spaces
    and punctuation within the response.
    """

    while True:
        u_input: str = input(prompt).strip()
        if u_input:
            return u_input
        print("Please enter a valid URL or message.")



def png_filename(filename) -> str:
    """Return the filename as a string, appending .png only if needed.

    Keep an existing .png extension in any letter case: lab becomes lab.png,
    but lab.PNG stays lab.PNG. Do not prompt for input.
    """

    if filename.lower().endswith(".png"):
        return filename
    else:
        return filename + ".png"


def save_qr(content, filename):
    """Use qrcode to encode the exact content and save a PNG in output/.

    The filename includes its extension, with no folder path. The helper
    code creates output/ beside this script. Save the image to output_path.
     Return nothing (None).
    """

    output_folder:Path = Path(__file__).resolve().parent / "output"
    output_folder.mkdir(exist_ok=True)
    output_path:Path = output_folder / filename
    qr = qrcode.make(str(content))
    qr.save(output_path)

def main() -> None:
    """Use get_input to ask for a URL or message, then an output filename.

    Use png_filename to finalize the filename and save_qr to save the image.
    After saving, print "Saved " followed by the final filename.
    Return nothing (None).
    """

    u_input:str = get_input("Enter a URL or message: ")
    output_file:str = png_filename(get_input("Enter a filename: "))
    try:
        save_qr(u_input, output_file)
        print(f"Saved {output_file}")
    except Exception as e:
        print(f"Error saving QR code: {e}")
        print(output_file)

if __name__ == "__main__":
    main()
