import os
import shutil
import random

# --- Set your paths ---
SOURCE_DIR = '/home/vivek/yolo_train/label_studio'
DEST_DIR = '/home/vivek/yolo_train/yolo_dataset'
TRAIN_RATIO = 0.8  # 80% for training

# --- Create destination folders ---
os.makedirs(f"{DEST_DIR}/images/train", exist_ok=True)
os.makedirs(f"{DEST_DIR}/images/val", exist_ok=True)
os.makedirs(f"{DEST_DIR}/labels/train", exist_ok=True)
os.makedirs(f"{DEST_DIR}/labels/val", exist_ok=True)

# --- Get list of image files ---
images = [f for f in os.listdir(f"{SOURCE_DIR}/images") if f.lower().endswith(('.jpg', '.png', '.jpeg'))]
random.shuffle(images)

split_idx = int(len(images) * TRAIN_RATIO)
train_images = images[:split_idx]
val_images = images[split_idx:]

# --- Copy files ---
def copy_split(files, split):
    for img in files:
        label = os.path.splitext(img)[0] + '.txt'
        shutil.copy(os.path.join(SOURCE_DIR, 'images', img), os.path.join(DEST_DIR, 'images', split, img))
        shutil.copy(os.path.join(SOURCE_DIR, 'labels', label), os.path.join(DEST_DIR, 'labels', split, label))

copy_split(train_images, 'train')
copy_split(val_images, 'val')

print(f"✅ Split complete! {len(train_images)} training images, {len(val_images)} validation images.")
