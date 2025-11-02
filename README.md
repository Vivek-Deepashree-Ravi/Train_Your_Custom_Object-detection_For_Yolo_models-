
# 🧠 YOLOv11n Custom Object Detection - Full Workflow

This project demonstrates how to build a full **YOLOv11n custom object detection pipeline**, including:

- ✅ Labeling data with Label Studio  
- ✅ Exporting annotations in YOLO format  
- ✅ Preparing the dataset  
- ✅ Training YOLOv11n  
- ✅ Running live webcam detection

---

## 📌 Requirements

Make sure Python is installed (3.10 recommended):

```bash
sudo apt update
sudo apt install python3 python3-pip -y
````

Install the required Python packages:

```bash
pip install ultralytics opencv-python label-studio
```

---

## 📝 Step 1: Annotate Data with Label Studio

### 🔹 Install and Start Label Studio

```bash
pip install label-studio
label-studio
```

* Open your browser and go to `http://localhost:8080`
* Create a new project
* Import your images (e.g. from `~/Downloads/images/`)
* Choose labeling type: **Object Detection with Bounding Boxes**
* Label your images
* After labeling is complete, go to **Export** > choose `YOLO format`

### 🔹 Export Structure (after downloading)

```bash
label_studio/
├── images/       # your labeled images
└── labels/       # YOLO format .txt label files
```

---

## 🧹 Step 2: Prepare YOLOv11n Dataset

### 🔹 Create Required Folders 

You can split using running the below code:

```bash
   python3 yolo_dataset.py
```

## 📄 Step 3: Create `data.yaml` for YOLO

```yaml
# yolo_dataset/data.yaml

path: /home/vivek/yolo_train/yolo_dataset  # Change this to your absolute path
train: images/train
val: images/val

names:
  0: water
  1: cookies
  2: dryfruits
```

---

## 🚀 Step 4: Train YOLOv11n Model

Make sure you have downloaded the YOLOv11n base model:

```bash
wget https://github.com/ultralytics/assets/releases/download/v11.0/yolov11n.pt
```

Then run training:

```bash
yolo task=detect mode=train model=yolov11n.pt data=/home/vivek/yolo_train/yolo_dataset/data.yaml epochs=50 imgsz=640
```

This will output:

```
runs/detect/train/weights/best.pt
```

---

## 🎥 Step 5: Inference

```bash
python3 test_yolo_image.py
```

You should now see real-time bounding box detection on your webcam.

---

## ✅ Final Directory Structure

```
yolo_train/
├── label_studio/
│   ├── images/
│   └── labels/
├── yolo_dataset/
│   ├── images/train/
│   ├── images/val/
│   ├── labels/train/
│   ├── labels/val/
│   └── data.yaml
├── yolov11n.pt
├── detect_live_webcam.py
└── runs/ (created after training)
```

---

## 🤖 Example Output

```bash
Detected: cookies (0.98)
Detected: water (0.95)
Detected: dryfruits (0.92)
```

Live webcam view will display bounding boxes with labels in real-time.

---

## 📌 Notes

* Only `best.pt` is needed for deployment or running inference on another system.
* You can retrain using more images or different splits later.
* Works great on Jetson Orin, RTX GPUs, or any CUDA-enabled system.

---

## 📫 Author

Vivek – vivek@asimovrobotics.com

```

# Train_Your_Custom_Object-detection_For_Yolo_models-
