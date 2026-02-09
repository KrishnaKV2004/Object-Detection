import os

img_dir = "data/images/train"
lbl_dir = "data/labels/train"

imgs = os.listdir(img_dir)
labels = set(os.listdir(lbl_dir))

for img in imgs:
    name = os.path.splitext(img)[0] + ".txt"
    if name not in labels:
        os.remove(os.path.join(img_dir, img))

print("Images With No Labels Are Removed !")