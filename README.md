<div align="right">
  <strong>English</strong> | <a href="./README_zh.md">简体中文</a>
</div>

<div align="center">
  <h1>Remote Sensing Image Object Detection System Based on Improved YOLOv11</h1>
  <p>WTConv & LSKA Optimization Scheme for Complex Backgrounds and Tiny Objects</p>
  <p>
    <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
    <img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white" alt="PyTorch" />
    <img src="https://img.shields.io/badge/YOLOv11-00FFFF?style=flat-square&logo=yolo&logoColor=black" alt="YOLOv11" />
  </p>
</div>

<div align="center">
  <img src="./assets/demo.gif" width="800" alt="Real-time Detection Demo"/>
  <p><i>Real-time detection and tracking of tiny objects in complex remote sensing scenarios</i></p>
</div>

---

## 📌 Introduction

In remote sensing image application scenarios such as military reconnaissance and traffic control, object detection often faces objective difficulties like **strong background interference, drastic scale variations, and numerous tiny objects**. 
This project restructures the YOLOv11 framework to enhance the model's feature extraction capabilities and positioning accuracy in remote sensing environments.

### ✨ Core Innovations

1. **Multi-scale Perception Enhancement (WTConv):** Wavelet Convolution (WTConv) is introduced into the Backbone to replace the original C3k2 module. By performing wavelet decomposition on the image in the frequency domain and executing convolutions on multi-frequency subbands, the receptive field is enlarged. While maintaining low computational overhead (FLOPs), it enhances the model's ability to model large-scale objects and low-frequency shape boundaries in remote sensing images.
2. **Critical Region Focus (LSKA):** The Large Separable Kernel Attention (LSKA) module is introduced at the node where the Neck passes features to the detection Head. This mechanism uses separated 1D convolutions and dilated convolutions to filter complex background noise, improving the detection rate and stability for tiny objects like airplanes and ships.

---

## 🏗️ Network Architecture Comparison

The top image shows the original YOLOv11 architecture, and the bottom shows the improved **YOLOv11_WT+LSKA** architecture of this project. The red boxes indicate the replacement position of WTConv, and the blue boxes indicate the newly inserted LSKA attention mechanism.

<div align="center">
  <h4>Original YOLOv11 Architecture</h4>
  <img src="./assets/YOLOv11_raw.png" width="800" alt="Original YOLOv11"/>
  <br><br>
  <h4>Improved YOLOv11_WT+LSKA Architecture</h4>
  <img src="./assets/YOLOv11_WT+LSKA.png" width="800" alt="YOLOv11 WT+LSKA"/>
</div>

---

## 📊 Results

We conducted ablation experiments on three mainstream public remote sensing datasets (**TGRS-HRRSD**, **RSOD**, **UCAS-AOD**). The experiments uniformly used a 640×640 resolution, combined with data augmentation strategies like Mosaic and HSV perturbation.

### 1. Core Metrics Comparison

The following is the core metrics evaluation of each improved model (Baseline: Original YOLOv11):

| Dataset | Model | mAP@0.5 | mAP@0.5:0.95 | Precision | Recall |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **TGRS-HRRSD** | YOLOv11 | 0.9293 | 0.6689 | 0.8939 | 0.8913 |
| | **YOLOv11_WT+LSKA** | **0.9366** | **0.6809** | **0.9083** | **0.9033** |
| **RSOD** | YOLOv11 | 0.7828 | 0.5173 | 0.7735 | 0.7781 |
| | **YOLOv11_WT+LSKA** | **0.8195** | **0.5260** | **0.8038** | **0.8106** |
| **UCAS-AOD** | YOLOv11 | 0.9475 | 0.5284 | 0.9219 | **0.9169** |
| | **YOLOv11_WT+LSKA** | **0.9481** | **0.5386** | **0.9242** | 0.9037 |

> **Conclusion:** After integrating both modules, the model achieved a relatively stable improvement in the `mAP@0.5:0.95` metric, indicating that this optimization scheme has practical engineering value in remote sensing scenarios requiring high positioning accuracy.

### 2. Training Process & Category Performance (HRRSD Dataset)

To further verify the optimization effect, the figure below shows the training process curve comparison between the original YOLOv11 and the improved model on the TGRS-HRRSD dataset. The improved model converges more smoothly:

<div align="center">
  <img src="./assets/result_compare_up.png" width="800" alt="Training Process Compare Up"/>
  <br>
  <img src="./assets/result_compare_down.png" width="800" alt="Training Process Compare Down"/>
</div>

The detection accuracy (mAP) distribution for different categories is as follows. The improved architecture shows better recognition accuracy in categories with large scale variations and complex backgrounds, such as airplanes and harbors:

<div align="center">
  <img src="./assets/resule_by_categories.png" width="800" alt="Result by Categories"/>
</div>

---

## 📁 Project Structure

This project is a secondary development based on the native `ultralytics` library. The main added modules and configuration files are as follows:

```text
.
├── README.md                 # English documentation
├── README_zh.md              # Chinese documentation
├── assets/                   # Demo outputs, comparison charts, and gif scripts
├── data/                     # Test cases (sample images of various remote sensing scenes)
├── ultralytics/              # Core codebase (integrated with improved modules)
│   ├── cfg/models/self/
│   │   └── WT_LSKA.yaml      # 🌟 Core: Improved network structure config
│   └── nn/Addmodules/
│       ├── LSKA.py           # 🌟 Core: Large Separable Kernel Attention implementation
│       └── WTConv.py         # 🌟 Core: Wavelet Convolution module implementation
└── weights/                  # Model weights folder
    └── yolov11_lska_wt_best_HRRSD.pt  # Best training weights for HRRSD dataset