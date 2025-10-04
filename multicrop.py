import cv2
import os
import sys
from tkinter import Tk, filedialog

# Globals
selections = []
current_preview = None
cropping = False
current_rect = []
clone = None
image = None
scaled = None
scale_x = 1.0
scale_y = 1.0
window_name = "MultiCrop"
current_image_path = None


def click_and_crop(event, x, y, flags, param):
    global current_rect, cropping, scaled, selections, current_preview

    if event == cv2.EVENT_LBUTTONDOWN:
        current_rect = [(x, y)]
        cropping = True
        current_preview = None

    elif event == cv2.EVENT_MOUSEMOVE and cropping:
        # Update preview rectangle
        current_preview = (current_rect[0], (x, y))

    elif event == cv2.EVENT_LBUTTONUP:
        current_rect.append((x, y))
        cropping = False
        x1, y1 = current_rect[0]
        x2, y2 = x, y
        rect = ((min(x1, x2), min(y1, y2)), (max(x1, x2), max(y1, y2)))
        selections.append(rect)
        current_preview = None
        redraw()


def redraw():
    global scaled, current_preview
    temp = scaled.copy()
    # Permanent selections
    for i, rect in enumerate(selections, start=1):
        cv2.rectangle(temp, rect[0], rect[1], (0, 255, 0), 2)
        cv2.putText(temp, str(i), (rect[0][0], rect[0][1] - 5),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
    # Preview selection
    if current_preview:
        cv2.rectangle(temp, current_preview[0], current_preview[1], (0, 0, 255), 2)
    cv2.imshow(window_name, temp)


def get_next_filename(path, idx):
    base, ext = os.path.splitext(path)
    counter = idx
    while True:
        new_path = f"{base}_{counter}{ext}"
        if not os.path.exists(new_path):
            return new_path
        counter += 1


def resize_to_screen(img):
    """Resize image to max 80% of screen width/height, keep aspect ratio."""
    from screeninfo import get_monitors
    mon = get_monitors()[0]  # primary monitor
    max_w = int(mon.width * 0.8)
    max_h = int(mon.height * 0.8)

    h, w = img.shape[:2]
    scale = min(max_w / w, max_h / h, 1.0)
    new_w = int(w * scale)
    new_h = int(h * scale)
    resized = cv2.resize(img, (new_w, new_h), interpolation=cv2.INTER_AREA)
    return resized, scale


def load_image(path):
    """Load and prepare an image for cropping."""
    global image, clone, scaled, scale_x, scale_y, selections, current_image_path
    current_image_path = path
    image = cv2.imread(path)
    if image is None:
        print("Could not open image:", path)
        return False
    clone = image.copy()
    scaled, scale = resize_to_screen(image)
    scale_x = image.shape[1] / scaled.shape[1]
    scale_y = image.shape[0] / scaled.shape[0]
    selections.clear()
    return True

def file_selection():
    return filedialog.askopenfilename(
            title="Select an image",
            filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp *.tif *.tiff *.webp"), ("All files", "*")]
        )

def main(image_path=None):
    global selections, current_image_path

    if image_path:
        if not load_image(image_path):
            return
    else:
        root = Tk()
        root.withdraw()
        filepath = file_selection()
        if not filepath:
            return
        if not load_image(filepath):
            return

    cv2.namedWindow(window_name)
    cv2.setMouseCallback(window_name, click_and_crop)

    while True:
        redraw()
        key = cv2.waitKey(20) & 0xFF

        # Reset selections
        if key == ord("c"):
            selections.clear()
            redraw()

        # Backspace = remove last selection
        elif key == 8:  # Backspace key
            if selections:
                selections.pop()
            redraw()

        # Enter = save all crops
        elif key == 13 and current_image_path:
            for i, rect in enumerate(selections, start=1):
                (sx1, sy1), (sx2, sy2) = rect
                x1 = int(sx1 * scale_x)
                y1 = int(sy1 * scale_y)
                x2 = int(sx2 * scale_x)
                y2 = int(sy2 * scale_y)
                roi = clone[y1:y2, x1:x2]
                if roi.size > 0:
                    save_path = get_next_filename(current_image_path, i)
                    cv2.imwrite(save_path, roi)
                    print("Saved:", save_path)

        # Space = open new image
        elif key == 32:  # Space
            root = Tk()
            root.withdraw()
            filepath = file_selection()
            if filepath and load_image(filepath):
                continue

        # Quit with q or Escape
        elif key == ord("q") or key == 27:
            break

        # Detect window closed
        if cv2.getWindowProperty(window_name, cv2.WND_PROP_VISIBLE) < 1:
            break

    cv2.destroyAllWindows()


if __name__ == "__main__":
    if len(sys.argv) > 1:
        main(sys.argv[1])
    else:
        main()
