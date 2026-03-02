<div align="right">
  <a href="./README.md">English</a> | <strong>简体中文</strong>
</div>

<div align="center">
  <h1>基于改进 YOLOv11 的遥感图像目标检测系统</h1>
  <p>针对复杂背景与微小目标的 WTConv & LSKA 优化方案</p>
  <p>
    <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
    <img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white" alt="PyTorch" />
    <img src="https://img.shields.io/badge/YOLOv11-00FFFF?style=flat-square&logo=yolo&logoColor=black" alt="YOLOv11" />
  </p>
</div>

<div align="center">
  <img src="./assets/demo.gif" width="800" alt="Real-time Detection Demo"/>
  <p><i>复杂遥感场景下的微小目标实时检测追踪</i></p>
</div>

---

## 📌 项目简介

在军事侦察、交通管控等遥感图像应用场景中，目标检测常面临**背景干扰强、目标尺度变化剧烈、微小目标多**等客观难点。
本项目基于 YOLOv11 框架进行结构重构，旨在提升模型在遥感环境下的特征提取能力与定位精度。

### ✨ 核心创新点

1. **多尺度感知增强 (WTConv)：** 在主干网络 (Backbone) 中引入小波卷积 (Wavelet Convolution) 替换原有的 C3k2 模块。通过在频域将图像进行小波分解并在多频子带上执行卷积，扩大了感受野。在保持较低计算开销（FLOPs）的前提下，增强了模型对遥感大尺度目标及低频形状边界的建模能力。
2. **关键区域聚焦 (LSKA)：** 在颈部网络 (Neck) 传递至检测头 (Head) 的节点处，引入大核可分离注意力模块 (Large Separable Kernel Attention)。该机制利用分离的 1D 卷积和空洞卷积，过滤复杂背景噪声，提升了模型对飞机、船舶等微小目标的检出率与稳定性。

---

## 🏗️ 网络架构对比

上方为原生 YOLOv11 架构，下方为本项目改进后的 **YOLOv11_WT+LSKA** 架构。红框标出了 WTConv 的替换位置，蓝框标出了新插入的 LSKA 注意力机制。

<div align="center">
  <h4>原生 YOLOv11 架构</h4>
  <img src="./assets/YOLOv11_raw.png" width="800" alt="Original YOLOv11"/>
  <br><br>
  <h4>YOLOv11_WT+LSKA 改进架构</h4>
  <img src="./assets/YOLOv11_WT+LSKA.png" width="800" alt="YOLOv11 WT+LSKA"/>
</div>

---

## 📊 性能评估 (Results)

我们在三个主流的公开遥感数据集（**TGRS-HRRSD**, **RSOD**, **UCAS-AOD**）上进行了消融实验。实验统一采用 640×640 分辨率，并结合 Mosaic、HSV 扰动等数据增强策略。

### 1. 核心指标对比

以下为各改进模型的核心指标评估（对比基线：原生 YOLOv11）：

| 数据集 | 模型 | mAP@0.5 | mAP@0.5:0.95 | Precision | Recall |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **TGRS-HRRSD** | YOLOv11 | 0.9293 | 0.6689 | 0.8939 | 0.8913 |
| | **YOLOv11_WT+LSKA** | **0.9366** | **0.6809** | **0.9083** | **0.9033** |
| **RSOD** | YOLOv11 | 0.7828 | 0.5173 | 0.7735 | 0.7781 |
| | **YOLOv11_WT+LSKA** | **0.8195** | **0.5260** | **0.8038** | **0.8106** |
| **UCAS-AOD** | YOLOv11 | 0.9475 | 0.5284 | 0.9219 | **0.9169** |
| | **YOLOv11_WT+LSKA** | **0.9481** | **0.5386** | **0.9242** | 0.9037 |

> **结论：** 融合双模块后，模型在 `mAP@0.5:0.95` 指标上取得了较稳定的提升，表明该改进方案在要求高定位精度的遥感场景下具备工程实用价值。

### 2. 训练过程与类别性能对比 (HRRSD 数据集)

为进一步验证模型优化效果，下图展示了原始 YOLOv11 与改进模型在 TGRS-HRRSD 数据集上的训练过程曲线对比。改进后模型的收敛更为平稳：

<div align="center">
  <img src="./assets/result_compare_up.png" width="800" alt="Training Process Compare Up"/>
  <br>
  <img src="./assets/result_compare_down.png" width="800" alt="Training Process Compare Down"/>
</div>

针对不同类别的检测精度（mAP）分布如下。改进架构在诸如飞机（airplane）、港口（harbor）等尺度变化大、背景复杂的类别上，表现出更好的识别精度：

<div align="center">
  <img src="./assets/resule_by_categories.png" width="800" alt="Result by Categories"/>
</div>

---

## 📁 项目结构 (Project Structure)

本项目基于原生的 `ultralytics` 库进行了二次开发，主要的新增模块和配置文件如下：

```text
.
├── README.md                 # 英文版说明文档
├── README_zh.md              # 中文版说明文档
├── assets/                   # 演示效果图、对比图及动图生成脚本
├── data/                     # 测试用例 (包含各类遥感场景 sample 图片)
├── ultralytics/              # 核心代码库 (已集成改进模块)
│   ├── cfg/models/self/
│   │   └── WT_LSKA.yaml      # 🌟 核心：改进后的网络结构配置文件
│   └── nn/Addmodules/
│       ├── LSKA.py           # 🌟 核心：大核可分离注意力机制实现
│       └── WTConv.py         # 🌟 核心：小波卷积模块实现
└── weights/                  # 模型权重文件夹
    └── yolov11_lska_wt_best_HRRSD.pt  # HRRSD 数据集最佳训练权重