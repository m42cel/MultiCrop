# ✂️ MultiCrop - Multi-Selection Image Cropper

A Python tool to crop multiple regions from an image in a single step.

For example if you want to digitize your photos. Instead of scanning every photo one by one, you can just place as many photos on the flatbed scanner as possible and use the tool to cut out the individual photos.

Cropping can already be done with many other tools but you usually just crop down the original image and would have to repeat the process multiple times and export the cropped version after every image. This script allows you to create as many selections as you need and save all selections as separate images with a single key press.

![Usage Example](example.jpg)

Disclaimer: I just wanted a quick script for this use-case, so I did a few prompts to create it with ChatGPT.

## 🚀Usage

- Start the script via `python multicrop.py`, it will open a file selector to select an image
- Drag to add selections
- <kbd>Enter</kbd>: Save selections (they will be saved with name of the original image and appended number in the same directory)
- <kbd>C</kbd>: Clear all selections
- <kbd>Backspace</kbd>: Undo last selection
- <kbd>Space</kbd>: Open next image
- <kbd>ESC</kbd> / <kbd>Q</kbd>: Exit 


## ⚙️ Requirements

- Python 3.8+
- `opencv-python`
- `screeninfo`
- `tkinter` (usually included in standard Python installation)

Install dependencies:

```bash
pip install -r requirements.txt
```