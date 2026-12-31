---
title: "DeepCybo-PhysAI/360-JEPA / README.md"
description: "原始资料存档"
---

[原始资料目录](../index.md)

- 原始链接：[访问原站](https://github.com/DeepCybo-PhysAI/360-JEPA)
- **[直接阅读完整原文（Markdown 文本）](original.txt)** · 20,007 字节
- 作者/贡献者：DeepCybo-PhysAI 项目贡献者
- 固定版本：[原始版本](https://github.com/DeepCybo-PhysAI/360-JEPA/blob/ad9f9b46b05fcc80f0d88a97060f3be91b0f3435/README.md) · `ad9f9b46b05fcc80f0d88a97060f3be91b0f3435`
- 许可：[MIT](https://github.com/DeepCybo-PhysAI/360-JEPA/blob/ad9f9b46b05fcc80f0d88a97060f3be91b0f3435/LICENSE)
- 归档日期：2026-12-31
- SHA-256：`e6f1efc510507ced18e01e2625ad277b123e33fff1e05c389b1149477601e54a`
- 完整度：原始 Markdown 文件字节完整保留；未复制图片、视频及外部链接目标。
- [原仓库完整许可证](LICENSE.txt)

## 摘要与关联知识

- [360°-JEPA：全景视觉表征与几何预测](../../ai/panoramic-jepa.md)：旋转一致性不等于动作条件下的世界模型

## 原文阅读版

以下是归档 Markdown 的站内阅读版；正文未总结或重写。链接显示与 HTML、媒体、MDN 模板的渲染可能不同。精确原件见上方链接。

&lt;p align="center"&gt;
  &lt;a href="https://deepcybo-physai.github.io/360-JEPA/"&gt;&lt;img src="docs/assets/logo-display.webp" width="480" alt="360°-JEPA"&gt;&lt;/a&gt;
&lt;/p&gt;
&lt;p align="center"&gt;&lt;strong&gt;Latent Prediction Is All You Need&lt;/strong&gt;&lt;/p&gt;

&lt;p align="center"&gt;
  &lt;a href="https://scholar.google.com/citations?user=hR2ClL0AAAAJ" target="_blank" rel="noopener noreferrer"&gt;Yao&amp;nbsp;Zhang&lt;/a&gt;&lt;sup&gt;1,2,8&lt;/sup&gt;&amp;nbsp; &lt;a href="https://liamlian0727.github.io/" target="_blank" rel="noopener noreferrer"&gt;Shijie&amp;nbsp;Lian&lt;/a&gt;&lt;sup&gt;2,3,8&lt;/sup&gt;&amp;nbsp; &lt;a href="#-"&gt;Bin&amp;nbsp;Yu&lt;/a&gt;&lt;sup&gt;2,4,8&lt;/sup&gt;&amp;nbsp; &lt;a href="#-"&gt;Haishan&amp;nbsp;Liu&lt;/a&gt;&lt;sup&gt;2,5,8&lt;/sup&gt;&amp;nbsp; &lt;a href="https://scholar.google.com/citations?user=7WbmHVkAAAAJ" target="_blank" rel="noopener noreferrer"&gt;Changti&amp;nbsp;Wu&lt;/a&gt;&lt;sup&gt;2,6,8&lt;/sup&gt;&amp;nbsp; &lt;a href="#-"&gt;Hang&amp;nbsp;Phung&lt;/a&gt;&lt;sup&gt;9&lt;/sup&gt;&amp;nbsp; &lt;a href="#-"&gt;Zheng&amp;nbsp;Hu&lt;/a&gt;&lt;sup&gt;2&lt;/sup&gt;&amp;nbsp; &lt;a href="https://scholar.google.com/citations?user=_LTAuSoAAAAJ&amp;amp;hl=en" target="_blank" rel="noopener noreferrer"&gt;Ruoqi&amp;nbsp;Yang&lt;/a&gt;&lt;sup&gt;2,8,10&lt;/sup&gt;&amp;nbsp; &lt;a href="#-"&gt;Tao&amp;nbsp;Luo&lt;/a&gt;&lt;sup&gt;8,11&lt;/sup&gt;&amp;nbsp; &lt;a href="https://github.com/KaiHu-KH" target="_blank" rel="noopener noreferrer"&gt;Kai&amp;nbsp;Hu&lt;/a&gt;&lt;sup&gt;8&lt;/sup&gt;&amp;nbsp; &lt;a href="#-"&gt;Yichao&amp;nbsp;Du&lt;/a&gt;&lt;sup&gt;8&lt;/sup&gt;&amp;nbsp; &lt;a href="https://zrustc.github.io/" target="_blank" rel="noopener noreferrer"&gt;Zhirui&amp;nbsp;Zhang&lt;/a&gt;&lt;sup&gt;8&lt;/sup&gt;&amp;nbsp; &lt;a href="https://zengzhaoyang.com/" target="_blank" rel="noopener noreferrer"&gt;Zhaoyang&amp;nbsp;Zeng&lt;/a&gt;&lt;sup&gt;8&lt;/sup&gt;&amp;nbsp; &lt;a href="https://arxiv.org/search/cs?searchtype=author&amp;amp;query=Wang%2C+Jingdong" target="_blank" rel="noopener noreferrer"&gt;Jingdong&amp;nbsp;Wang&lt;/a&gt;&lt;sup&gt;2,8&lt;/sup&gt;&amp;nbsp; &lt;a href="https://yu-wu.net/" target="_blank" rel="noopener noreferrer"&gt;Yu&amp;nbsp;Wu&lt;/a&gt;&lt;sup&gt;1,†&lt;/sup&gt;&amp;nbsp; &lt;a href="https://scholar.google.com/citations?user=kPDp3cUAAAAJ&amp;amp;hl=en" target="_blank" rel="noopener noreferrer"&gt;Kai&amp;nbsp;Chen&lt;/a&gt;&lt;sup&gt;2,7,8,†&lt;/sup&gt;&lt;br&gt;
  &lt;sup&gt;1&lt;/sup&gt;Wuhan University &amp;nbsp;&amp;nbsp; &lt;sup&gt;2&lt;/sup&gt;Zhongguancun Academy&lt;br&gt;
  &lt;sup&gt;3&lt;/sup&gt;Huazhong University of Science and Technology &amp;nbsp;&amp;nbsp; &lt;sup&gt;4&lt;/sup&gt;Harbin Institute of Technology&lt;br&gt;
  &lt;sup&gt;5&lt;/sup&gt;Nanjing University &amp;nbsp;&amp;nbsp; &lt;sup&gt;6&lt;/sup&gt;East China Normal University&lt;br&gt;
  &lt;sup&gt;7&lt;/sup&gt;Zhongguancun Institute of Artificial Intelligence &amp;nbsp;&amp;nbsp; &lt;sup&gt;8&lt;/sup&gt;DeepCybo&lt;br&gt;
  &lt;sup&gt;9&lt;/sup&gt;SCUT &amp;nbsp;&amp;nbsp; &lt;sup&gt;10&lt;/sup&gt;BUAA &amp;nbsp;&amp;nbsp; &lt;sup&gt;11&lt;/sup&gt;ZJU&lt;br&gt;
  &lt;sub&gt;† Corresponding authors&lt;/sub&gt;
&lt;/p&gt;


&lt;p align="center"&gt;
  &lt;img src="assets/institutions.png" width="770" alt="DeepCybo, Zhongguancun Academy and Zhongguancun Institute of Artificial Intelligence, Wuhan University, Huazhong University of Science and Technology, Nanjing University, Harbin Institute of Technology, East China Normal University, South China University of Technology, Beihang University, Zhejiang University"&gt;
&lt;/p&gt;

&lt;p align="center"&gt;
  &lt;a href="https://deepcybo-physai.github.io/360-JEPA/"&gt;&lt;img alt="Project page" src="https://img.shields.io/badge/Project-360%C2%B0--JEPA-2563eb?logo=github"&gt;&lt;/a&gt;
  &lt;a href="https://arxiv.org/abs/2612.22573"&gt;&lt;img alt="arXiv 2612.22573" src="https://img.shields.io/badge/arXiv-2612.22573-b31b1b"&gt;&lt;/a&gt;
  &lt;a href="https://huggingface.co/Sydelora/360-JEPA"&gt;&lt;img alt="Hugging Face Models" src="https://img.shields.io/badge/Hugging%20Face-Models-ffce45?logo=huggingface"&gt;&lt;/a&gt;
  &lt;a href="https://huggingface.co/papers/2612.22573"&gt;&lt;img alt="Hugging Face Papers" src="https://img.shields.io/badge/Hugging%20Face-Papers-ffce45?logo=huggingface"&gt;&lt;/a&gt;
  &lt;a href="https://x.com/yaozhang_x/status/2132482939594420612?s=20"&gt;&lt;img alt="TL;DR on X" src="https://img.shields.io/badge/TL%3BDR-181818?logo=x"&gt;&lt;/a&gt;
  &lt;a href="LICENSE"&gt;&lt;img alt="License: MIT" src="https://img.shields.io/badge/License-MIT-2ea44f"&gt;&lt;/a&gt;
&lt;/p&gt;

&lt;p align="center"&gt;
  &lt;a href="https://deepcybo-physai.github.io/360-JEPA/#semantic"&gt;&lt;img src="assets/gallery/semantic.webp" width="154" alt="Semantic segmentation"&gt;&lt;/a&gt;
  &lt;a href="https://deepcybo-physai.github.io/360-JEPA/#pose"&gt;&lt;img src="assets/gallery/pose.webp" width="154" alt="Human pose estimation"&gt;&lt;/a&gt;
  &lt;a href="https://deepcybo-physai.github.io/360-JEPA/#detection"&gt;&lt;img src="assets/gallery/detection.webp" width="154" alt="Object detection"&gt;&lt;/a&gt;
  &lt;a href="https://deepcybo-physai.github.io/360-JEPA/#instance"&gt;&lt;img src="assets/gallery/instance.webp" width="154" alt="Instance segmentation"&gt;&lt;/a&gt;
  &lt;a href="https://deepcybo-physai.github.io/360-JEPA/#tilt"&gt;&lt;img src="assets/gallery/tilt.webp" width="154" alt="Rotated segmentation"&gt;&lt;/a&gt;
  &lt;a href="https://deepcybo-physai.github.io/360-JEPA/#rain"&gt;&lt;img src="assets/gallery/rain.webp" width="154" alt="Deraining"&gt;&lt;/a&gt;
  &lt;a href="https://deepcybo-physai.github.io/360-JEPA/#fog"&gt;&lt;img src="assets/gallery/fog.webp" width="154" alt="Dehazing"&gt;&lt;/a&gt;
  &lt;a href="https://deepcybo-physai.github.io/360-JEPA/#mixed_noise"&gt;&lt;img src="assets/gallery/mixed_noise.webp" width="154" alt="Denoising"&gt;&lt;/a&gt;
  &lt;a href="https://deepcybo-physai.github.io/360-JEPA/#depth"&gt;&lt;img src="assets/gallery/depth.webp" width="154" alt="Depth estimation"&gt;&lt;/a&gt;
  &lt;a href="https://deepcybo-physai.github.io/360-JEPA/#normal"&gt;&lt;img src="assets/gallery/normal.webp" width="154" alt="Surface normal estimation"&gt;&lt;/a&gt;
&lt;/p&gt;

&lt;p align="center"&gt;
  &lt;strong&gt;Contents&lt;/strong&gt;&lt;br&gt;
  &lt;a href="#overview"&gt;Overview&lt;/a&gt; ·
  &lt;a href="#method"&gt;Method&lt;/a&gt; ·
  &lt;a href="#results"&gt;Results&lt;/a&gt; ·
  &lt;a href="#360repbench"&gt;360RepBench&lt;/a&gt; ·
  &lt;a href="#citation"&gt;Citation&lt;/a&gt; ·
  &lt;a href="#code"&gt;Code&lt;/a&gt;&lt;br&gt;
  &lt;a href="#installation"&gt;&lt;strong&gt;Installation&lt;/strong&gt;&lt;/a&gt; ·
  &lt;a href="#checkpoints"&gt;Checkpoints&lt;/a&gt; ·
  &lt;a href="#extract-features"&gt;Feature Extraction&lt;/a&gt; ·
  &lt;a href="#adapt-on-panoramas"&gt;Training&lt;/a&gt; ·
  &lt;a href="#frozen-evaluation"&gt;Evaluation&lt;/a&gt; ·
  &lt;a href="#license"&gt;License&lt;/a&gt;
&lt;/p&gt;

---

## 🔥 News

**December 18, 2026**

- 🚀 **Code release** · [Train an encoder](#adapt-on-panoramas) or [extract dense features](#extract-features) with a pretrained model.
- 🤗 **Model weights** · Three [ViT-L/16 checkpoints](#checkpoints) are available on [Hugging Face](https://huggingface.co/Sydelora/360-JEPA), including the MTPano-140k variant.
- 🖼️ **PanoEnhance-10K** · [Explore 30,000 paired examples](https://huggingface.co/datasets/Sydelora/PanoEnhance-10K) for panoramic deraining, dehazing and denoising.
- 📊 **360RepBench** · [Run the 14 evaluation tracks](#run-360repbench) or [compare results](#results) for the two prediction objectives.

**December 16, 2026** · 🤗 Read the paper on [Hugging Face Papers](https://huggingface.co/papers/2612.22573).

**December 14, 2026** · 📄 We submitted the [paper to arXiv](https://arxiv.org/abs/2612.22573). See the [short overview on X](https://x.com/yaozhang_x/status/2132482939594420612?s=20).

**December 11, 2026** · 🌐 The [project page](https://deepcybo-physai.github.io/360-JEPA/) went live. [Rotate a panorama](https://deepcybo-physai.github.io/360-JEPA/#explorer) or [compare predictions across ten tasks](https://deepcybo-physai.github.io/360-JEPA/#tasks).

## Overview

Tilt a panoramic camera and a straight wall can become a curve in the flattened image. The wall stays in view, but its pixels move and stretch. **360°-JEPA** uses that change as a training signal. Given a patch in one view, the model predicts the representation of the same physical direction in another view.

| Upright panorama | 45° tilt |
|:---:|:---:|
| [Upright RGB panorama](https://github.com/DeepCybo-PhysAI/360-JEPA/blob/ad9f9b46b05fcc80f0d88a97060f3be91b0f3435/docs/assets/explorer-dit360/011/rgb.webp) | [Same panorama tilted by 45 degrees](https://github.com/DeepCybo-PhysAI/360-JEPA/blob/ad9f9b46b05fcc80f0d88a97060f3be91b0f3435/docs/assets/explorer-dit360/011/rgb-tilt45.webp) |
| [Upright semantic segmentation](https://github.com/DeepCybo-PhysAI/360-JEPA/blob/ad9f9b46b05fcc80f0d88a97060f3be91b0f3435/docs/assets/explorer-dit360/011/ours-semantic.webp) | [Tilted semantic segmentation](https://github.com/DeepCybo-PhysAI/360-JEPA/blob/ad9f9b46b05fcc80f0d88a97060f3be91b0f3435/docs/assets/explorer-dit360/011/ours-rotated.webp) |

&lt;p align="center"&gt;
  &lt;a href="https://deepcybo-physai.github.io/360-JEPA/#explorer"&gt;&lt;img src="assets/explorer.webp" width="720" alt="One panoramic view in RGB, semantic segmentation and depth"&gt;&lt;br&gt;Interactive 360° Explorer →&lt;/a&gt;
&lt;/p&gt;

## Method

[360°-JEPA training diagram showing a masked student view and a complete teacher view aligned by viewing direction](https://github.com/DeepCybo-PhysAI/360-JEPA/blob/ad9f9b46b05fcc80f0d88a97060f3be91b0f3435/assets/method.png)

1. **Encode two views.** A student sees a masked, rotated panorama at 256 × 512. A momentum teacher sees the full panorama at 384 × 768.
2. **Align the rays.** The known camera rotations map each student patch to its location in the teacher view. This correspondence requires no depth estimates.
3. **Predict the teacher target.** Both visible and masked patches contribute to the loss, weighted by the solid angle they cover. **360°-JEPA-C** predicts continuous embeddings. **360°-JEPA-P** predicts distributions over learned prototypes.

Downstream tasks use the frozen student encoder. The teacher and predictor add no inference cost.

## Results

With one pass over 85K unlabeled panoramas, **360°-JEPA-P** improves rotated segmentation by **5.46 mIoU** on DINOv3-L. **360°-JEPA-C** improves depth accuracy by **10.94 percentage points**.

| Frozen DINOv3-L | Upright mIoU ↑ | Rotated mIoU ↑ | Polar mIoU ↑ | Depth δ₁ (%) ↑ |
|:---|---:|---:|---:|---:|
| Unadapted | 51.00 | 46.08 | 19.72 | 67.25 |
| + 360°-JEPA-P | **52.38 ± 0.26** | **51.54 ± 0.61** | **46.78** | 76.33 ± 0.99 |
| + 360°-JEPA-C | 51.60 ± 0.19 | 50.04 ± 0.22 | 45.36 | **78.19 ± 0.10** |

[Table 2 of the paper](https://arxiv.org/pdf/2612.22573) reports means ± sample standard deviations over three seeds for the adapted models. Polar mIoU uses a single seed.

## 360RepBench

360RepBench evaluates frozen representations across **14 tracks**. Its restoration tasks use **PanoEnhance-10K**, a collection of 30,000 paired examples. Explore selected tasks in the project gallery.

- [Scene understanding](https://deepcybo-physai.github.io/360-JEPA/#understanding) · Segmentation, detection, depth and surface normals
- [Spherical robustness](https://deepcybo-physai.github.io/360-JEPA/#robustness) · Segmentation under camera rotation
- [Image restoration](https://deepcybo-physai.github.io/360-JEPA/#restoration) · Deraining, dehazing and denoising



## Code

[Model weights](https://huggingface.co/Sydelora/360-JEPA) · [PanoEnhance-10K](https://huggingface.co/datasets/Sydelora/PanoEnhance-10K)

Learn dense panorama features by predicting how the same physical directions appear under a change of orientation. A masked student sees a rotated 256 × 512 equirectangular panorama. An EMA teacher sees the upright panorama at 384 × 768. The predictor supervises both hidden and visible patches, with periodic longitude interpolation and spherical area weighting.

This repository contains the ViT-L/16 adaptation recipes, dense feature extraction, the [85k training inventory](https://github.com/DeepCybo-PhysAI/360-JEPA/blob/ad9f9b46b05fcc80f0d88a97060f3be91b0f3435/datasets/README.md) and [14 frozen 360RepBench tracks](https://github.com/DeepCybo-PhysAI/360-JEPA/blob/ad9f9b46b05fcc80f0d88a97060f3be91b0f3435/repbench/README.md).

| Recipe | Student initialization | Target |
|---|---|---|
| [DINOv3-C](https://github.com/DeepCybo-PhysAI/360-JEPA/blob/ad9f9b46b05fcc80f0d88a97060f3be91b0f3435/configs/dino_c.yaml) | DINOv3-L | Normalized continuous features, L1 |
| [DINOv3-P](https://github.com/DeepCybo-PhysAI/360-JEPA/blob/ad9f9b46b05fcc80f0d88a97060f3be91b0f3435/configs/dino_p.yaml) | DINOv3-L | Centered patch distributions, cross-entropy |
| [V-JEPA-C](https://github.com/DeepCybo-PhysAI/360-JEPA/blob/ad9f9b46b05fcc80f0d88a97060f3be91b0f3435/configs/vjepa_c.yaml) | V-JEPA 2.1-L | Normalized continuous features, L1 |

&lt;a id="encoder-checkpoints"&gt;&lt;/a&gt;

## Checkpoints

Each file contains a ViT-L/16 student encoder after one pass over 85k panoramas. Select a model in the Hugging Face column to view its checkpoint. Save the weights in `weights/` for local use. Inference with `--checkpoint` requires no separate backbone download.

| Model | Initialization | Hugging Face | Inference config |
|---|---|:---:|---|
| 360-JEPA-P | DINOv3-L | &lt;a href="https://huggingface.co/Sydelora/360-JEPA/blob/main/360-jepa-p-dinov3-l.pth"&gt;&lt;img src="https://huggingface.co/front/assets/huggingface_logo-noborder.svg" width="20" align="absmiddle" alt=""&gt;&amp;nbsp;DINOv3-L&amp;nbsp;·&amp;nbsp;P&lt;/a&gt; | [`configs/dino_p.yaml`](https://github.com/DeepCybo-PhysAI/360-JEPA/blob/ad9f9b46b05fcc80f0d88a97060f3be91b0f3435/configs/dino_p.yaml) |
| 360-JEPA-C | DINOv3-L | &lt;a href="https://huggingface.co/Sydelora/360-JEPA/blob/main/360-jepa-c-dinov3-l.pth"&gt;&lt;img src="https://huggingface.co/front/assets/huggingface_logo-noborder.svg" width="20" align="absmiddle" alt=""&gt;&amp;nbsp;DINOv3-L&amp;nbsp;·&amp;nbsp;C&lt;/a&gt; | [`configs/dino_c.yaml`](https://github.com/DeepCybo-PhysAI/360-JEPA/blob/ad9f9b46b05fcc80f0d88a97060f3be91b0f3435/configs/dino_c.yaml) |
| 360-JEPA-C | MTPano-140k | &lt;a href="https://huggingface.co/Sydelora/360-JEPA/blob/main/360-jepa-c-mtpano-140k.pth"&gt;&lt;img src="https://huggingface.co/front/assets/huggingface_logo-noborder.svg" width="20" align="absmiddle" alt=""&gt;&amp;nbsp;MTPano-140k&amp;nbsp;·&amp;nbsp;C&lt;/a&gt; | [`configs/dino_c.yaml`](https://github.com/DeepCybo-PhysAI/360-JEPA/blob/ad9f9b46b05fcc80f0d88a97060f3be91b0f3435/configs/dino_c.yaml) |

The MTPano variant starts from [MTPano-140k](https://huggingface.co/jdzhang0929/MTPano) and uses an encoder learning rate of 2e-6 during adaptation. It shares the DINOv3-L inference architecture.

&lt;a id="environment"&gt;&lt;/a&gt;

## Installation

Run from the repository root. The reference environment uses Linux, Python 3.10, PyTorch 2.7.1 and CUDA 12.8. Adaptation and evaluation use CUDA with BF16. The geometry checks run on CPU.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest test_geometry test_release
```

For training or a V-JEPA encoder, install the official V-JEPA source at the tested revision.

```bash
git clone https://github.com/facebookresearch/vjepa2.git external/vjepa2
git -C external/vjepa2 checkout 204698b45b3712590f06245fbfba32d3be539812
export PYTHONPATH="$PWD/external/vjepa2:${PYTHONPATH:-}"
```

Obtain the weights from the original providers under their terms. Configure the paths in the selected YAML relative to the working directory.

- [DINOv3-L/16](https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m) goes in `weights/dinov3-vitl16-pretrain-lvd1689m/` in Transformers format. Include the configuration and model tensors.
- [V-JEPA 2.1-L](https://github.com/facebookresearch/vjepa2) goes in `weights/vjepa2_1_vitl_dist_vitG_384.pt`. All three training recipes initialize the compatible predictor tensors from this file. Incompatible distillation output projections are initialized for 1,024 channels.

## Extract features

Try an original backbone by omitting `--checkpoint`. For an adapted encoder, supply the matching YAML and the exported student weights.

```bash
python extract.py --config configs/dino_c.yaml --image data/example.jpg --output outputs/original.pt
python extract.py --config configs/dino_c.yaml --checkpoint weights/360-jepa-c-dinov3-l.pth \
    --image data/example.jpg --output outputs/adapted.pt
```

The output is a float32 tensor of shape `[16, 32, 1024]` in row-major ERP order. Only patch tokens are saved. Load it with `torch.load("outputs/adapted.pt", weights_only=True)`.

## Adapt on panoramas

Follow [data preparation](https://github.com/DeepCybo-PhysAI/360-JEPA/blob/ad9f9b46b05fcc80f0d88a97060f3be91b0f3435/datasets/README.md) to assemble the four source datasets locally. The repository includes the ordered inventory with per-image hashes.

```bash
python datasets/prepare_85k.py --data-root data/raw --output data/train85k.txt
torchrun --standalone --nproc-per-node=4 train.py \
    --config configs/dino_c.yaml --manifest data/train85k.txt --output outputs/dino_c
```

For 360-JEPA-P, use `configs/dino_p.yaml` and `outputs/dino_p`. For custom data, provide a UTF-8 manifest with one 2:1 RGB panorama path per line, relative to the manifest. Use at least 32 images and exclude held-out scenes. The paper uses 2,656 updates and 84,992 image presentations.

Use 1, 2, 4 or 8 GPUs on one node. Each update covers eight microbatches of four images. The probability recipe updates its prototype center once per synchronized microbatch, so use four GPUs for the original DINOv3-P schedule. For a same-frame control, copy the YAML and set `target_frame: same`. The teacher then receives the student's rotation at the higher resolution.

The mask covers one 8 × 8 rectangle per quadrant. Each output ray u samples the teacher at R u. The hidden and visible losses use independent area normalizers over groups of eight panoramas. The default visible coefficient is 0.5.

The output directory contains `settings.json`, `loss.jsonl`, `progress.json` and the final `encoder.pt`. A recovery checkpoint is written every 625 non-final updates. Repeat the command with the same configuration, manifest, GPU count and output directory to resume. Give each independent run its own directory.

## Frozen evaluation

Provide the Stanford2D3D panorama release with its original area directories, RGB, depth and semantic labels. The evaluator uses the SphereUFormer split files and EquiSSL's rank-6 label grid and depth metrics. The EquiSSL evaluation subset is bundled. Install SphereUFormer separately.

```bash
python -m pip install -r requirements-eval.txt
git clone https://github.com/yanivbenny/sphere_uformer.git external/sphere_uformer
git -C external/sphere_uformer checkout 7830e73312701b7716a3744830c4e26c56e2b38c
export SPHERE_UFORMER_SRC="$PWD/external/sphere_uformer/src"
python evaluate.py --config configs/dino_c.yaml --checkpoint weights/360-jepa-c-dinov3-l.pth \
    --data data/stanford --task depth --output outputs/dino_c/eval
python evaluate.py --config configs/dino_c.yaml --checkpoint weights/360-jepa-c-dinov3-l.pth \
    --data data/stanford --task segmentation --rotate --output outputs/dino_c/eval
```

### Run 360RepBench

By default, `--task all` runs 13 tracks. Add both local [pose data paths](https://github.com/DeepCybo-PhysAI/360-JEPA/blob/ad9f9b46b05fcc80f0d88a97060f3be91b0f3435/datasets/README.md#omniegopose-v5-indoor) for all 14. The repository includes the pose code only.

For the periodic detector, build Detectron2 with a CUDA toolkit matching PyTorch. Use the [COCO ViTDet-L Mask R-CNN checkpoint](https://dl.fbaipublicfiles.com/detectron2/ViTDet/COCO/mask_rcnn_vitdet_l/f325599698/model_final_6146ed.pkl) at `weights/model_final_6146ed.pkl`.

```bash
git clone https://github.com/facebookresearch/detectron2.git external/detectron2
git -C external/detectron2 checkout 247691a1c292654867deb35cabb27f18d75a1363
python -m pip install --no-build-isolation -e external/detectron2
g++ -std=c++17 -shared -O3 -fPIC repbench/nms.cpp -o repbench/nms.so
```

Keep the environment variables from the preceding section. Prepare [Stanford2D3D and PanoEnhance-10K](https://github.com/DeepCybo-PhysAI/360-JEPA/blob/ad9f9b46b05fcc80f0d88a97060f3be91b0f3435/datasets/README.md) and select one of the three encoder checkpoints above.

```bash
python datasets/prepare_eval.py --data data/stanford --labels data/stanford/semantic_labels.json
python datasets/prepare_eval.py --task weather --data data/panoenhance
python evaluate.py --config configs/dino_p.yaml --checkpoint weights/360-jepa-p-dinov3-l.pth \
    --data data/stanford --prepared data/prepared --weather data/panoenhance \
    --task all --output outputs/dino_p/bench
```

The [track guide](https://github.com/DeepCybo-PhysAI/360-JEPA/blob/ad9f9b46b05fcc80f0d88a97060f3be91b0f3435/repbench/README.md) lists individual task commands, training schedules, memory requirements and metric units.

## Dependencies and data

[EquiSSL](https://github.com/Jaywalk18/equissl-release) evaluation code from revision `f194c66e367ba074f86e351e27a59e0e9242c750` is bundled in [third_party/equissl](https://github.com/DeepCybo-PhysAI/360-JEPA/blob/ad9f9b46b05fcc80f0d88a97060f3be91b0f3435/third_party/equissl) under its [original MIT license](https://github.com/DeepCybo-PhysAI/360-JEPA/blob/ad9f9b46b05fcc80f0d88a97060f3be91b0f3435/third_party/equissl/LICENSE). The subset includes the Stanford2D3D readers, spherical sampling and depth metrics. V-JEPA, DINOv3, SphereUFormer, Detectron2 and the datasets remain subject to their respective terms.


## Citation

```bibtex
@article{zhang2026panoramicjepa,
  title   = {{360$^{\circ}$-JEPA}: Latent Prediction Is All You Need},
  author  = {Yao Zhang and Shijie Lian and Bin Yu and Haishan Liu and Changti Wu
             and Hang Phung and Zheng Hu and Ruoqi Yang and Tao Luo and Kai Hu
             and Yichao Du and Zhirui Zhang and Zhaoyang Zeng and Jingdong Wang and Yu Wu and Kai Chen},
  journal = {arXiv preprint arXiv:2612.22573},
  year    = {2026},
  url     = {https://arxiv.org/abs/2612.22573}
}
```



## License

The original code and documentation in this repository are available under the [MIT License](https://github.com/DeepCybo-PhysAI/360-JEPA/blob/ad9f9b46b05fcc80f0d88a97060f3be91b0f3435/LICENSE). The [encoder weights](https://huggingface.co/Sydelora/360-JEPA) and [PanoEnhance-10K](https://huggingface.co/datasets/Sydelora/PanoEnhance-10K) have separate terms.

## ⭐ Star History


[[Star History Chart](https://github.com/DeepCybo-PhysAI/360-JEPA/blob/ad9f9b46b05fcc80f0d88a97060f3be91b0f3435/assets/star-history.svg)](https://www.star-history.com/?repos=DeepCybo-PhysAI%2F360-JEPA&amp;type=date&amp;legend=top-left)
