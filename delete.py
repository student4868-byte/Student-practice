import os

# ✅ apne folder paths dalen
images_dir = r"/home/arzu/Documents/fayaz/dataset/images"
labels_dir = r"/home/arzu/Documents/fayaz/dataset/labels"

# Helper: get filenames without extension + full mapping
def get_files(folder):
    files = {}
    for f in os.listdir(folder):
        if os.path.isfile(os.path.join(folder, f)):
            name, ext = os.path.splitext(f)
            files[name] = ext  # store extension
    return files

image_files = get_files(images_dir)
label_files = get_files(labels_dir)

# Sets of just basenames
image_names = set(image_files.keys())
label_names = set(label_files.keys())

# Find common + extra
common = image_names & label_names
extra_images = image_names - label_names
extra_labels = label_names - image_names

print(f"✅ Common pairs: {len(common)}")
print(f"🗑️ Extra images (to delete): {len(extra_images)}")
print(f"🗑️ Extra labels (to delete): {len(extra_labels)}")

# Delete extra images
for img in extra_images:
    img_path = os.path.join(images_dir, img + image_files[img])
    if os.path.exists(img_path):
        os.remove(img_path)
        print(f"Deleted image: {img_path}")

# Delete extra labels
for lbl in extra_labels:
    lbl_path = os.path.join(labels_dir, lbl + label_files[lbl])
    if os.path.exists(lbl_path):
        os.remove(lbl_path)
        print(f"Deleted label: {lbl_path}")

print("🎉 Cleanup complete! Now images and labels are equal.")
