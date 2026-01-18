# Wildlife Edge Vision (Raspberry Pi + PiCamera v2)

## Overview
This project implements a **real-time wildlife and intruder detection system** using **YOLOv8n**, deployed and tested on a **Raspberry Pi with the PiCamera v2 module**.

Two custom datasets were created and trained using **Roboflow**:
- **IR-only dataset** for robust nighttime and low-light detection
- **RGB + IR dataset** for improved generalization across mixed lighting conditions

Each dataset was used to train a separate YOLOv8n model, and both models were tested on-device using **OpenCV** and the **picam2** camera interface.

---

## System Architecture
PiCamera v2 (RGB / IR)  
→ OpenCV Preprocessing  
→ YOLOv8n (IR-only or RGB+IR Model)  
→ Visualization / Result Logging

---

## Hardware & Software

### Hardware
- Raspberry Pi (tested on Raspberry Pi 4)
- PiCamera v2 (RGB / IR)

### Software
- Python 3.9+
- Ultralytics YOLOv8
- OpenCV
- picam2 (Raspberry Pi camera interface)

---

## Dataset & Training

### Dataset Creation
- Datasets were collected, annotated, and exported in **YOLO format** using **Roboflow**
- Two datasets were created:
  - **IR-only**
  - **RGB + IR**

### Model Details
- Architecture: **YOLOv8n**
- Training Framework: **Ultralytics YOLO**
- Separate models were trained for each dataset to compare performance under different lighting conditions

---

## Repository Structure
data/
└── samples/
├── ir/ # Sample IR images
└── rgb_ir/ # Sample RGB + IR images

gan_pipeline/
└── cycle_gan.ipynb # CycleGAN for synthetic IR generation

infer/
└── run_picamera.py # Live inference using PiCamera v2

benchmarks/
├── ir/ # IR model results
└── rgb_ir/ # RGB + IR model results

yaml
Copy code

---

## Setup

### Install Dependencies
```bash
pip install -r requirements.txt
Enable Camera on Raspberry Pi
bash
Copy code
sudo raspi-config
# Enable Camera and reboot
Inference (Live Camera)
Run real-time inference using the PiCamera v2:

bash
Copy code
python infer/run_picamera.py
Press q to exit the live inference window

You can switch between IR and RGB+IR models inside the script as required

Synthetic IR Generation
The gan_pipeline/cycle_gan.ipynb notebook contains a CycleGAN-based pipeline used to generate synthetic IR images.
This was used to augment the IR dataset and improve robustness in low-light conditions.

Benchmarks
Detection results and performance comparisons for both models are stored in:

bash
Copy code
benchmarks/ir/
benchmarks/rgb_ir/
Metrics typically evaluated:

Detection accuracy (mAP@50)

Visual robustness in low-light conditions

Real-time inference performance on Raspberry Pi

Notes
Full datasets and trained model weights are excluded due to size and licensing constraints

This project focuses on edge deployment, dataset design, and real-time performance

Further optimization (INT8 / FP16) and multi-camera support can be built on top of this baselines
