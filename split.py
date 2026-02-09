import os, random, shutil

img_dir = "data/images/train"
lbl_dir = "data/labels/train"

val_img_dir = "data/images/val"
val_lbl_dir = "data/labels/val"

images = os.listdir(img_dir)
random.shuffle(images)

val_count = int(len(images) * 0.2)  # 20% for validation
val_images = images[:val_count]

for img in val_images:
    base = os.path.splitext(img)[0]
    label = base + ".txt"

    shutil.move(os.path.join(img_dir, img),
                os.path.join(val_img_dir, img))

    shutil.move(os.path.join(lbl_dir, label),
                os.path.join(val_lbl_dir, label))

print("Split Complete !")