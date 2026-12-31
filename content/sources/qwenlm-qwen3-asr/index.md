---
title: "QwenLM/Qwen3-ASR / README.md"
description: "原始资料存档"
---

[原始资料目录](../index.md)

- 原始链接：[访问原站](https://github.com/QwenLM/Qwen3-ASR)
- **[直接阅读完整原文（Markdown 文本）](original.txt)** · 60,537 字节
- 作者/贡献者：QwenLM 项目贡献者
- 固定版本：[原始版本](https://github.com/QwenLM/Qwen3-ASR/blob/7c6daf77a2421100f5fb066495372c00129d39ff/README.md) · `7c6daf77a2421100f5fb066495372c00129d39ff`
- 许可：[Apache-2.0](https://github.com/QwenLM/Qwen3-ASR/blob/7c6daf77a2421100f5fb066495372c00129d39ff/LICENSE)
- 归档日期：2026-12-31
- SHA-256：`27b5d6e31c3dc10c9b4b86e226f215baacca57bede504994779ad334a67275a0`
- 完整度：原始 Markdown 文件字节完整保留；未复制图片、视频及外部链接目标。
- [原仓库完整许可证](LICENSE.txt)

## 摘要与关联知识

- [TTS 质量诊断：不要盲目换模型](../../audio/tts-quality.md)：把音质、音素、韵律、数据与流式播放逐层隔离
- [多人音频：说话人分段、分离和识别](../../audio/speaker-diarization.md)：按说话人与重叠条件选择处理流程
- [Qwen3-ASR：识别与时间戳是独立能力](../../audio/qwen3-asr.md)：精度、延迟、时间戳和长音频处理

## 原文阅读版

以下是归档 Markdown 的站内阅读版；正文未总结或重写。链接显示与 HTML、媒体、MDN 模板的渲染可能不同。精确原件见上方链接。

# Qwen3-ASR

&lt;br&gt;

&lt;p align="center"&gt;
    &lt;img src="https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-ASR-Repo/logo.png" width="400"/&gt;
&lt;p&gt;

&lt;p align="center"&gt;
&amp;nbsp&amp;nbsp🤗 &lt;a href="https://huggingface.co/collections/Qwen/qwen3-asr"&gt;Hugging Face&lt;/a&gt;&amp;nbsp&amp;nbsp | &amp;nbsp&amp;nbsp🤖 &lt;a href="https://modelscope.cn/collections/Qwen/Qwen3-ASR"&gt;ModelScope&lt;/a&gt;&amp;nbsp&amp;nbsp | &amp;nbsp&amp;nbsp📑 &lt;a href="https://qwen.ai/blog?id=qwen3asr"&gt;Blog&lt;/a&gt;&amp;nbsp&amp;nbsp | &amp;nbsp&amp;nbsp📑 &lt;a href="https://arxiv.org/abs/2601.21337"&gt;Paper&lt;/a&gt;&amp;nbsp&amp;nbsp
&lt;br&gt;
🖥️ &lt;a href="https://huggingface.co/spaces/Qwen/Qwen3-ASR"&gt;Hugging Face Demo&lt;/a&gt;&amp;nbsp&amp;nbsp | &amp;nbsp&amp;nbsp 🖥️ &lt;a href="https://modelscope.cn/studios/Qwen/Qwen3-ASR"&gt;ModelScope Demo&lt;/a&gt;&amp;nbsp&amp;nbsp | &amp;nbsp&amp;nbsp💬 &lt;a href="https://github.com/QwenLM/Qwen/blob/main/assets/wechat.png"&gt;WeChat (微信)&lt;/a&gt;&amp;nbsp&amp;nbsp | &amp;nbsp&amp;nbsp🫨 &lt;a href="https://discord.gg/CV4E9rpNSD"&gt;Discord&lt;/a&gt;&amp;nbsp&amp;nbsp | &amp;nbsp&amp;nbsp📑 &lt;a href="https://help.aliyun.com/zh/model-studio/qwen-speech-recognition"&gt;API&lt;/a&gt;

&lt;/p&gt;

We release **Qwen3-ASR**, a family that includes two powerful all-in-one speech recognition models that support language identification and ASR for 52 languages and dialects, as well as a novel non-autoregressive speech forced-alignment model that can align text–speech pairs in 11 languages.


## News
* 2026.6.26: 🤗🤗🤗 Native Transformers support is now available! It includes `torch.compile` support for faster inference. See the new model cards for example usage:
  - [Qwen/Qwen3-ASR-1.7B-hf](https://huggingface.co/Qwen/Qwen3-ASR-1.7B-hf)
  - [Qwen/Qwen3-ASR-0.6B-hf](https://huggingface.co/Qwen/Qwen3-ASR-0.6B-hf)
  - [Qwen/Qwen3-ForcedAligner-0.6B-hf](https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B-hf)
* 2026.1.29: 🎉🎉🎉 We have released the [Qwen3-ASR](https://huggingface.co/collections/Qwen/qwen3-asr) series (0.6B/1.7B) and the Qwen3-ForcedAligner-0.6B model. Please check out our [blog](https://qwen.ai/blog?id=qwen3asr)!


## Contents &lt;!-- omit in toc --&gt;

- [Overview](#overview)
  - [Introduction](#introduction)
  - [Model Architecture](#model-architecture)
  - [Released Models Description and Download](#released-models-description-and-download)
- [Quickstart](#quickstart)
  - [Environment Setup](#environment-setup)
  - [Python Package Usage](#python-package-usage)
    - [Quick Inference](#quick-inference)
    - [vLLM Backend](#vllm-backend)
    - [Streaming Inference](#streaming-inference)
    - [ForcedAligner Usage](#forcedaligner-usage)
  - [DashScope API Usage](#dashscope-api-usage)
- [Launch Local Web UI Demo](#launch-local-web-ui-demo)
  - [Gradio Demo](#gradio-demo)
  - [Streaming Demo](#streaming-demo)
- [Deployment with vLLM](#deployment-with-vllm)
- [Fine Tuning](#fine-tuning)
- [Docker](#docker)
- [Evaluation](#evaluation)
- [Citation](#citation)


## Overview

### Introduction

&lt;p align="center"&gt;
    &lt;img src="https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-ASR-Repo/qwen3_asr_introduction.png" width="90%"/&gt;
&lt;p&gt;

The Qwen3-ASR family includes Qwen3-ASR-1.7B and Qwen3-ASR-0.6B, which support language identification and ASR for 52 languages and dialects. Both leverage large-scale speech training data and the strong audio understanding capability of their foundation model, Qwen3-Omni. Experiments show that the 1.7B version achieves state-of-the-art performance among open-source ASR models and is competitive with the strongest proprietary commercial APIs. Here are the main features:

* **All-in-one**: Qwen3-ASR-1.7B and Qwen3-ASR-0.6B support language identification and speech recognition for 30 languages and 22 Chinese dialects, so as to English accents from multiple countries and regions.

* **Excellent and Fast**: The Qwen3-ASR family ASR models maintains high-quality and robust recognition under complex acoustic environments and challenging text patterns. Qwen3-ASR-1.7B achieves strong performance on both open-sourced and internal benchmarks. While the 0.6B version achieves accuracy-efficient trade-off, it reaches 2000 times throughput at a concurrency of 128. They both achieve streaming / offline unified inference with single model and support transcribe long audio.

* **Novel and strong forced alignment Solution**: We introduce Qwen3-ForcedAligner-0.6B, which supports timestamp prediction for arbitrary units within up to 5 minutes of speech in 11 languages. Evaluations show its timestamp accuracy surpasses E2E based forced-alignment models.

* **Comprehensive inference toolkit**: In addition to open-sourcing the architectures and weights of the Qwen3-ASR series, we also release a powerful, full-featured inference framework that supports vLLM-based batch inference, asynchronous serving, streaming inference, timestamp prediction, and more.

### Model Architecture

&lt;p align="center"&gt;
    &lt;img src="https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-ASR-Repo/overview.jpg" width="100%"/&gt;
&lt;p&gt;


### Released Models Description and Download

Below is an introduction and download information for the Qwen3-ASR models. Please select and download the model that fits your needs.

| Model | Supported Languages | Supported Dialects | Inference Mode | Audio Types |
|---|---|---|---|---|
| Qwen3-ASR-1.7B &amp; Qwen3-ASR-0.6B | Chinese (zh), English (en), Cantonese (yue), Arabic (ar), German (de), French (fr), Spanish (es), Portuguese (pt), Indonesian (id), Italian (it), Korean (ko), Russian (ru), Thai (th), Vietnamese (vi), Japanese (ja), Turkish (tr), Hindi (hi), Malay (ms), Dutch (nl), Swedish (sv), Danish (da), Finnish (fi), Polish (pl), Czech (cs), Filipino (fil), Persian (fa), Greek (el), Hungarian (hu), Macedonian (mk), Romanian (ro) | Anhui, Dongbei, Fujian, Gansu, Guizhou, Hebei, Henan, Hubei, Hunan, Jiangxi, Ningxia, Shandong, Shaanxi, Shanxi, Sichuan, Tianjin, Yunnan, Zhejiang, Cantonese (Hong Kong accent), Cantonese (Guangdong accent), Wu language, Minnan language. | Offline / Streaming | Speech, Singing Voice, Songs with BGM |
| Qwen3-ForcedAligner-0.6B | Chinese, English, Cantonese, French, German, Italian, Japanese, Korean, Portuguese, Russian, Spanish | -- | NAR | Speech |

During model loading in the `qwen-asr` package or vLLM, model weights will be downloaded automatically based on the model name. However, if your runtime environment does not allow downloading weights during execution, you can use the following commands to manually download the model weights to a local directory:

```bash
# Download through ModelScope (recommended for users in Mainland China)
pip install -U modelscope
modelscope download --model Qwen/Qwen3-ASR-1.7B  --local_dir ./Qwen3-ASR-1.7B
modelscope download --model Qwen/Qwen3-ASR-0.6B --local_dir ./Qwen3-ASR-0.6B
modelscope download --model Qwen/Qwen3-ForcedAligner-0.6B --local_dir ./Qwen3-ForcedAligner-0.6B
# Download through Hugging Face
pip install -U "huggingface_hub[cli]"
huggingface-cli download Qwen/Qwen3-ASR-1.7B --local-dir ./Qwen3-ASR-1.7B
huggingface-cli download Qwen/Qwen3-ASR-0.6B --local-dir ./Qwen3-ASR-0.6B
huggingface-cli download Qwen/Qwen3-ForcedAligner-0.6B --local-dir ./Qwen3-ForcedAligner-0.6B
```


## Quickstart

### Environment Setup

The easiest way to use Qwen3-ASR is to install the `qwen-asr` Python package from PyPI. This will pull in the required runtime dependencies and allow you to load any released Qwen3-ASR model. If you’d like to simplify environment setup further, you can also use our official [Docker image](#docker). The `qwen-asr` package provides two backends: the transformers backend and the vLLM backend. For usage instructions for different backends, please refer to [Python Package Usage](#python-package-usage). We recommend using a **fresh, isolated environment** to avoid dependency conflicts with existing packages. You can create a clean Python 3.12 environment like this:

```bash
conda create -n qwen3-asr python=3.12 -y
conda activate qwen3-asr
```

Run the following command to get the minimal installation with transformers-backend support:

```bash
pip install -U qwen-asr
```

To enable the vLLM backend for faster inference and streaming support, run:

```bash
pip install -U qwen-asr[vllm]
```

If you want to develop or modify the code locally, install from source in editable mode:

```bash
git clone https://github.com/QwenLM/Qwen3-ASR.git
cd Qwen3-ASR
pip install -e .
# support vLLM backend
# pip install -e ".[vllm]"
```

Additionally, we recommend using FlashAttention 2 to reduce GPU memory usage and accelerate inference speed, especially for long inputs and large batch sizes.

```bash
pip install -U flash-attn --no-build-isolation
```

If your machine has less than 96GB of RAM and lots of CPU cores, run:

```bash
MAX_JOBS=4 pip install -U flash-attn --no-build-isolation
```

Also, you should have hardware that is compatible with FlashAttention 2. Read more about it in the official documentation of the [FlashAttention repository](https://github.com/Dao-AILab/flash-attention). FlashAttention 2 can only be used when a model is loaded in `torch.float16` or `torch.bfloat16`.

### Python Package Usage

#### Quick Inference

The `qwen-asr` package provides two backends: **transformers backend** and **vLLM backend**. You can pass audio inputs as a local path, a URL, base64 data, or a `(np.ndarray, sr)` tuple, and run batch inference. To quickly try Qwen3-ASR, you can use `Qwen3ASRModel.from_pretrained(...)` for the transformers backend with the following code:

```python
import torch
from qwen_asr import Qwen3ASRModel

model = Qwen3ASRModel.from_pretrained(
    "Qwen/Qwen3-ASR-1.7B",
    dtype=torch.bfloat16,
    device_map="cuda:0",
    # attn_implementation="flash_attention_2",
    max_inference_batch_size=32, # Batch size limit for inference. -1 means unlimited. Smaller values can help avoid OOM.
    max_new_tokens=256, # Maximum number of tokens to generate. Set a larger value for long audio input.
)

results = model.transcribe(
    audio="https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-ASR-Repo/asr_en.wav",
    language=None, # set "English" to force the language
)

print(results[0].language)
print(results[0].text)
```

If you want to return timestamps, pass `forced_aligner` and its init kwargs. Here is an example of batch inference with timestamps output:

```python
import torch
from qwen_asr import Qwen3ASRModel

model = Qwen3ASRModel.from_pretrained(
    "Qwen/Qwen3-ASR-1.7B",
    dtype=torch.bfloat16,
    device_map="cuda:0",
    # attn_implementation="flash_attention_2",
    max_inference_batch_size=32, # Batch size limit for inference. -1 means unlimited. Smaller values can help avoid OOM.
    max_new_tokens=256, # Maximum number of tokens to generate. Set a larger value for long audio input.
    forced_aligner="Qwen/Qwen3-ForcedAligner-0.6B",
    forced_aligner_kwargs=dict(
        dtype=torch.bfloat16,
        device_map="cuda:0",
        # attn_implementation="flash_attention_2",
    ),
)

results = model.transcribe(
    audio=[
      "https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-ASR-Repo/asr_zh.wav",
      "https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-ASR-Repo/asr_en.wav",
    ],
    language=["Chinese", "English"], # can also be set to None for automatic language detection
    return_time_stamps=True,
)

for r in results:
    print(r.language, r.text, r.time_stamps[0])
```

For more detailed usage examples, please refer to the [example code](https://github.com/QwenLM/Qwen3-ASR/blob/main/examples/example_qwen3_asr_transformers.py) for the transformers backend.

#### vLLM Backend

If you want the fastest inference speed with Qwen3-ASR, we strongly recommend using the vLLM backend by initializing the model with `Qwen3ASRModel.LLM(...)`. Example code is provided below. Note that you must install it via `pip install -U qwen-asr[vllm]`. If you want the model to output timestamps, it’s best to install FlashAttention via `pip install -U flash-attn --no-build-isolation` to speed up inference for the forced aligner model. Remember to wrap your code under `if __name__ == '__main__':` to avoid the `spawn` error described in [vLLM Troubleshooting](https://docs.vllm.ai/en/latest/usage/troubleshooting/#python-multiprocessing).

```python
import torch
from qwen_asr import Qwen3ASRModel

if __name__ == '__main__':
    model = Qwen3ASRModel.LLM(
        model="Qwen/Qwen3-ASR-1.7B",
        gpu_memory_utilization=0.7,
        max_inference_batch_size=128, # Batch size limit for inference. -1 means unlimited. Smaller values can help avoid OOM.
        max_new_tokens=4096, # Maximum number of tokens to generate. Set a larger value for long audio input.
        forced_aligner="Qwen/Qwen3-ForcedAligner-0.6B",
        forced_aligner_kwargs=dict(
            dtype=torch.bfloat16,
            device_map="cuda:0",
            # attn_implementation="flash_attention_2",
        ),
    )

    results = model.transcribe(
        audio=[
        "https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-ASR-Repo/asr_zh.wav",
        "https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-ASR-Repo/asr_en.wav",
        ],
        language=["Chinese", "English"], # can also be set to None for automatic language detection
        return_time_stamps=True,
    )

    for r in results:
        print(r.language, r.text, r.time_stamps[0])
```

For more detailed usage examples, please refer to the [example code](https://github.com/QwenLM/Qwen3-ASR/blob/main/examples/example_qwen3_asr_vllm.py) for the vLLM backend. In addition, you can start a vLLM server via the `qwen-asr-serve` command, which is a wrapper around `vllm serve`. You can pass any arguments supported by `vllm serve`, for example:

```bash
qwen-asr-serve Qwen/Qwen3-ASR-1.7B --gpu-memory-utilization 0.8 --host 0.0.0.0 --port 8000
```

And send requests to the server via:

```python
import requests

url = "http://localhost:8000/v1/chat/completions"
headers = {"Content-Type": "application/json"}

data = {
    "messages": [
        {
            "role": "user",
            "content": [
                {
                    "type": "audio_url",
                    "audio_url": {
                        "url": "https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-ASR-Repo/asr_en.wav"
                    },
                }
            ],
        }
    ]
}

response = requests.post(url, headers=headers, json=data, timeout=300)
response.raise_for_status()
content = response.json()['choices'][0]['message']['content']
print(content)

# parse ASR output if you want
from qwen_asr import parse_asr_output
language, text = parse_asr_output(content)
print(language)
print(text)
```

#### Streaming Inference

Qwen3-ASR fully supports streaming inference. Currently, streaming inference is only available with the vLLM backend. Note that streaming inference does not support batch inference or returning timestamps. Please refer to the [example code](https://github.com/QwenLM/Qwen3-ASR/blob/main/examples/example_qwen3_asr_vllm_streaming.py) for details. You can also launch a streaming web demo through the [guide](#streaming-demo) to experience Qwen3-ASR’s streaming transcription capabilities. 

#### ForcedAligner Usage

`Qwen3-ForcedAligner-0.6B` can align text–speech pairs and return word or character level timestamps. Here is an example of using the forced aligner directly:

```python
import torch
from qwen_asr import Qwen3ForcedAligner

model = Qwen3ForcedAligner.from_pretrained(
    "Qwen/Qwen3-ForcedAligner-0.6B",
    dtype=torch.bfloat16,
    device_map="cuda:0",
    # attn_implementation="flash_attention_2",
)

results = model.align(
    audio="https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-ASR-Repo/asr_zh.wav",
    text="甚至出现交易几乎停滞的情况。",
    language="Chinese",
)

print(results[0])
print(results[0][0].text, results[0][0].start_time, results[0][0].end_time)
```

In addition, the forced aligner supports local paths / URLs / base64 data / `(np.ndarray, sr)` inputs and batch inference. Please refer to the [example code](https://github.com/QwenLM/Qwen3-ASR/blob/main/examples/example_qwen3_forced_aligner.py) for details.

### DashScope API Usage

To further explore Qwen3-ASR, we encourage you to try our DashScope API for a faster and more efficient experience. For detailed API information and documentation, please refer to the following:

| API Description | API Documentation (Mainland China) | API Documentation (International) |
|------------------|-----------------------------------|------------------------------------|
| Real-time API for Qwen3-ASR. | [https://help.aliyun.com/zh/model-studio/qwen-real-time-speech-recognition](https://help.aliyun.com/zh/model-studio/qwen-real-time-speech-recognition) | [https://www.alibabacloud.com/help/en/model-studio/qwen-real-time-speech-recognition](https://www.alibabacloud.com/help/en/model-studio/qwen-real-time-speech-recognition) |
| FileTrans API for Qwen3-ASR. | [https://help.aliyun.com/zh/model-studio/qwen-speech-recognition](https://help.aliyun.com/zh/model-studio/qwen-speech-recognition) | [https://www.alibabacloud.com/help/en/model-studio/qwen-speech-recognition](https://www.alibabacloud.com/help/en/model-studio/qwen-speech-recognition) |


## Launch Local Web UI Demo

### Gradio Demo

To launch the Qwen3-ASR web UI gradio demo, install the `qwen-asr` package and run `qwen-asr-demo`. Use the command below for help:

```bash
qwen-asr-demo --help
```

To launch the demo, you can use the following commands:

```bash
# Transformers backend
qwen-asr-demo \
  --asr-checkpoint Qwen/Qwen3-ASR-1.7B \
  --backend transformers \
  --cuda-visible-devices 0 \
  --ip 0.0.0.0 --port 8000

# Transformers backend + Forced Aligner (enable timestamps)
qwen-asr-demo \
  --asr-checkpoint Qwen/Qwen3-ASR-1.7B \
  --aligner-checkpoint Qwen/Qwen3-ForcedAligner-0.6B \
  --backend transformers \
  --cuda-visible-devices 0 \
  --backend-kwargs '{"device_map":"cuda:0","dtype":"bfloat16","max_inference_batch_size":8,"max_new_tokens":256}' \
  --aligner-kwargs '{"device_map":"cuda:0","dtype":"bfloat16"}' \
  --ip 0.0.0.0 --port 8000

# vLLM backend + Forced Aligner (enable timestamps)
qwen-asr-demo \
  --asr-checkpoint Qwen/Qwen3-ASR-1.7B \
  --aligner-checkpoint Qwen/Qwen3-ForcedAligner-0.6B \
  --backend vllm \
  --cuda-visible-devices 0 \
  --backend-kwargs '{"gpu_memory_utilization":0.7,"max_inference_batch_size":8,"max_new_tokens":2048}' \
  --aligner-kwargs '{"device_map":"cuda:0","dtype":"bfloat16"}' \
  --ip 0.0.0.0 --port 8000
```

Then open `http://&lt;your-ip&gt;:8000`, or access it via port forwarding in tools like VS Code.

#### Backend Notes

This demo supports two backends: transformers and vLLM. All backend-specific initialization parameters should be passed via `--backend-kwargs` as a JSON dict. If not provided, the demo will use sensible defaults.

```bash
# Example: override transformers init args with flash attention
--backend-kwargs '{"device_map":"cuda:0","dtype":"bfloat16","attn_implementation":"flash_attention_2"}'

# Example: override vLLM init args with 65% GPU memory
--backend-kwargs '{"gpu_memory_utilization":0.65}'
```

#### CUDA Device Notes

Because vLLM does not follow `cuda:0` style device selection, this demo selects GPUs by setting `CUDA_VISIBLE_DEVICES` via `--cuda-visible-devices`.

```bash
# Use GPU 0
--cuda-visible-devices 0

# Use GPU 1
--cuda-visible-devices 1
```

#### Timestamps Notes

Timestamps are only available when `--aligner-checkpoint` is provided. If you launch the demo without a forced aligner, the timestamps UI will be hidden automatically.

```bash
# No forced aligner
qwen-asr-demo --asr-checkpoint Qwen/Qwen3-ASR-1.7B

# With forced aligner
qwen-asr-demo \
  --asr-checkpoint Qwen/Qwen3-ASR-1.7B \
  --aligner-checkpoint Qwen/Qwen3-ForcedAligner-0.6B
```

#### HTTPS Notes

To avoid browser microphone permission issues after deploying the server, it is recommended/required to run the gradio service over HTTPS (especially when accessed remotely or behind modern browsers/gateways). Use `--ssl-certfile` and `--ssl-keyfile` to enable HTTPS. First, generate a private key and a self-signed certificate (valid for 365 days):

```bash
openssl req -x509 -newkey rsa:2048 \
  -keyout key.pem -out cert.pem \
  -days 365 -nodes \
  -subj "/CN=localhost"
```

Then run the demo with HTTPS:

```bash
qwen-asr-demo \
  --asr-checkpoint Qwen/Qwen3-ASR-1.7B \
  --backend transformers \
  --cuda-visible-devices 0 \
  --ip 0.0.0.0 --port 8000 \
  --ssl-certfile cert.pem \
  --ssl-keyfile key.pem \
  --no-ssl-verify
```

Then open `https://&lt;your-ip&gt;:8000` to use it. If your browser shows a warning, that’s expected for self-signed certificates. For production, use a real certificate.

### Streaming Demo

To experience Qwen3-ASR’s streaming transcription capability in a web UI, we provide a minimal Flask-based streaming demo. The demo captures microphone audio in the browser, resamples it to 16,000 Hz, and continuously pushes PCM chunks to the model. Run the demo with the following command:

```bash
qwen-asr-demo-streaming \
  --asr-model-path Qwen/Qwen3-ASR-1.7B \
  --gpu-memory-utilization 0.9 \
  --host 0.0.0.0 \
  --port 8000
```

Then open `http://&lt;your-ip&gt;:8000`, or access it via port forwarding in tools like VS Code.

## Deployment with vLLM

vLLM officially provides day-0 model support for Qwen3-ASR for efficient inference. 

### Installation
You can run Qwen3-ASR with vLLM nightly wheel or docker image. To install the nightly version of vLLM, we recommend using `uv` as the environment manager
```bash
uv venv
source .venv/bin/activate
uv pip install -U vllm --pre \
    --extra-index-url https://wheels.vllm.ai/nightly/cu129 \
    --extra-index-url https://download.pytorch.org/whl/cu129 \
    --index-strategy unsafe-best-match
uv pip install "vllm[audio]" # For additional audio dependencies
```

### Online Serving
You can easily deploy Qwen3-ASR with vLLM by running the following command
```bash
vllm serve Qwen/Qwen3-ASR-1.7B
```
After the model server is successfully deployed, you can interact with it in multiple ways.

#### Using OpenAI SDK
```python
import base64
import httpx
from openai import OpenAI

# Initialize client
client = OpenAI(
    base_url="http://localhost:8000/v1",
    api_key="EMPTY"
)

# Create multimodal chat completion request
response = client.chat.completions.create(
    model="Qwen/Qwen3-ASR-1.7B",
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "audio_url",
                    "audio_url": {
                        {"url": "https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-ASR-Repo/asr_en.wav"}
                    }
                }
            ]
        }
    ],
)

print(response.choices[0].message.content)
```
This model is also supported on vLLM with OpenAI transcription API.
```python
import httpx
from openai import OpenAI

# Initialize client
client = OpenAI(
    base_url="http://localhost:8000/v1",
    api_key="EMPTY"
)
audio_url = "https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-ASR-Repo/asr_en.wav"
audio_file = httpx.get(audio_url).content

transcription = client.audio.transcriptions.create(
    model="Qwen/Qwen3-ASR-1.7B",
    file=audio_file,
)

print(transcription.text)
```

#### Using cURL
```bash
curl http://localhost:8000/v1/chat/completions \
    -H "Content-Type: application/json" \
    -d '{
    "messages": [
    {"role": "user", "content": [
        {"type": "audio_url", "audio_url": {"url": "https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-ASR-Repo/asr_en.wav"}}
    ]}
    ]
    }'
```

### Offline Inference
See the following example on using vLLM to run offline inference with Qwen3-ASR
```python
from vllm import LLM, SamplingParams
from vllm.assets.audio import AudioAsset
import base64
import requests

# Initialize the LLM
llm = LLM(
    model="Qwen/Qwen3-ASR-1.7B"
)

# Load audio
audio_asset = AudioAsset("winning_call")

# Create conversation with audio content
conversation = [
    {
        "role": "user",
        "content": [
            {
                "type": "audio_url",
                "audio_url": {"url": audio_asset.url}
            }
        ]
    }
]

sampling_params = SamplingParams(temperature=0.01, max_tokens=256)

# Run inference using .chat()
outputs = llm.chat(conversation, sampling_params=sampling_params)
print(outputs[0].outputs[0].text)
```


## Fine Tuning

Please refer to [Qwen3-ASR-Finetuning](https://github.com/QwenLM/Qwen3-ASR/blob/7c6daf77a2421100f5fb066495372c00129d39ff/finetuning/) for detailed instructions on fine-tuning Qwen3-ASR.


## Docker

To make it easier to use our `qwen-asr` Python package, we provide a pre-built Docker image: [qwenllm/qwen3-asr](https://hub.docker.com/r/qwenllm/qwen3-asr). You only need to install the GPU driver and download the model files to run the code. Please follow the [NVIDIA Container Toolkit installation guide](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/install-guide.html) to ensure Docker can access your GPU. If you are in Mainland China and have trouble reaching Docker Hub, you may use a registry mirror to accelerate image pulls.

First, pull the image and start a container:

```bash
LOCAL_WORKDIR=/path/to/your/workspace
HOST_PORT=8000
CONTAINER_PORT=80
docker run --gpus all --name qwen3-asr \
    -v /var/run/docker.sock:/var/run/docker.sock -p $HOST_PORT:$CONTAINER_PORT \
    --mount type=bind,source=$LOCAL_WORKDIR,target=/data/shared/Qwen3-ASR \
    --shm-size=4gb \
    -it qwenllm/qwen3-asr:latest
```

After running the command, you will enter the container’s bash shell. Your local workspace (**replace** `/path/to/your/workspace` **with the actual path**) will be mounted inside the container at `/data/shared/Qwen3-ASR`. Port `8000` on the host is mapped to port `80` in the container, so you can access services running in the container via `http://&lt;host-ip&gt;:8000`. Note that services inside the container must bind to `0.0.0.0` (not `127.0.0.1`) for port forwarding to work.

If you exit the container, you can start it again and re-enter it with:

```bash
docker start qwen3-asr
docker exec -it qwen3-asr bash
```

To remove the container completely, run:

```bash
docker rm -f qwen3-asr
```


## Evaluation

During evaluation, we ran inference for all models with `dtype=torch.bfloat16` and set `max_new_tokens=1024` using vLLM. Greedy search was used for all decoding, and none of the tests specified a language parameter. The detailed evaluation results are shown below.

&lt;details&gt;
&lt;summary&gt;ASR Benchmarks on Public Datasets (WER ↓)&lt;/summary&gt;

&lt;table&gt;
  &lt;thead&gt;
    &lt;tr&gt;
      &lt;th colspan="2" style="text-align: left;"&gt;&lt;/th&gt;
      &lt;th style="text-align: center;"&gt;GPT-4o&lt;br&gt;-Transcribe&lt;/th&gt;
      &lt;th style="text-align: center;"&gt;Gemini-2.5&lt;br&gt;-Pro&lt;/th&gt;
      &lt;th style="text-align: center;"&gt;Doubao-ASR&lt;/th&gt;
      &lt;th style="text-align: center;"&gt;Whisper&lt;br&gt;-large-v3&lt;/th&gt;
      &lt;th style="text-align: center;"&gt;Fun-ASR&lt;br&gt;-MLT-Nano&lt;/th&gt;
      &lt;th style="text-align: center;"&gt;Qwen3-ASR&lt;br&gt;-0.6B&lt;/th&gt;
      &lt;th style="text-align: center;"&gt;Qwen3-ASR&lt;br&gt;-1.7B&lt;/th&gt;
    &lt;/tr&gt;
  &lt;/thead&gt;
  &lt;tbody&gt;
    &lt;tr&gt;
      &lt;td colspan="9" style="text-align: left; font-style: italic; border-top: 1px solid #ddd; border-bottom: 1px solid #ddd;"&gt;English (en)&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td colspan="2" style="text-align: left;"&gt;Librispeech&lt;br&gt;clean | other&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;1.39&lt;/strong&gt; | 3.75&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;2.89 | 3.56&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;2.78 | 5.70&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;1.51 | 3.97&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;1.68 | 4.03&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;2.11 | 4.55&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;1.63 | &lt;strong&gt;3.38&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td colspan="2" style="text-align: left;"&gt;GigaSpeech&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;25.50&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;9.37&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;9.55&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;9.76&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;8.88&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;8.45&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td colspan="2" style="text-align: left;"&gt;CV-en&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;9.08&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;14.49&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;13.78&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;9.90&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;9.90&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;9.92&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;7.39&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td colspan="2" style="text-align: left;"&gt;Fleurs-en&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;2.40&lt;/strong&gt;&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;2.94&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;6.31&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;4.08&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;5.49&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;4.39&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;3.35&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td colspan="2" style="text-align: left;"&gt;MLS-en&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;5.12&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;3.68&lt;/strong&gt;&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;7.09&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;4.87&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;6.00&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;4.58&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td colspan="2" style="text-align: left;"&gt;Tedlium&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;7.69&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;6.15&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;4.91&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;6.84&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;3.85&lt;strong&gt;&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;4.50&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td colspan="2" style="text-align: left;"&gt;VoxPopuli&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;10.29&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;11.36&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;12.12&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;12.05&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;9.96&lt;strong&gt;&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;9.15&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td colspan="9" style="text-align: left; font-style: italic; border-top: 1px solid #ddd; border-bottom: 1px solid #ddd;"&gt;Chinese (zh)&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td colspan="2" style="text-align: left;"&gt;WenetSpeech&lt;br&gt;net | meeting&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;15.30 | 32.27&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;14.43 | 13.47&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;N/A&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;9.86 | 19.11&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;6.35 | -&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;5.97 | 6.88&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;4.97&lt;/strong&gt; | &lt;strong&gt;5.88&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td colspan="2" style="text-align: left;"&gt;AISHELL-2-test&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;4.24&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;11.62&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;2.85&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;5.06&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;3.15&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;2.71&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td colspan="2" style="text-align: left;"&gt;SpeechIO&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;12.86&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;5.30&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;2.93&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;7.56&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;3.44&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;2.88&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td colspan="2" style="text-align: left;"&gt;Fleurs-zh&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;2.44&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;2.71&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;2.69&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;4.09&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;3.51&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;2.88&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;2.41&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td colspan="2" style="text-align: left;"&gt;CV-zh&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;6.32&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;7.70&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;5.95&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;12.91&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;6.20&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;6.89&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;5.35&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td colspan="9" style="text-align: left; font-style: italic; border-top: 1px solid #ddd; border-bottom: 1px solid #ddd;"&gt;Chinese Dialect&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td colspan="2" style="text-align: left;"&gt;KeSpeech&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;26.87&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;24.71&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;5.27&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;28.79&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;7.08&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;5.10&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td colspan="2" style="text-align: left;"&gt;Fleurs-yue&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;4.98&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;9.43&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;4.98&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;9.18&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;5.79&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;3.98&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td colspan="2" style="text-align: left;"&gt;CV-yue&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;11.36&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;18.76&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;13.20&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;16.23&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;9.50&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;7.57&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td colspan="2" style="text-align: left;"&gt;CV-zh-tw&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;6.32&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;7.31&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;4.06&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;7.84&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;5.59&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;3.77&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td colspan="2" style="text-align: left;"&gt;WenetSpeech-Yue&lt;br&gt;short | long&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;15.62 | 25.29&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;25.19 | 11.23&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;9.74 | 11.40&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;32.26 | 46.64&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;- | -&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;7.54 | 9.92&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;5.82&lt;/strong&gt; | &lt;strong&gt;8.85&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td colspan="2" style="text-align: left;"&gt;WenetSpeech-Chuan&lt;br&gt;easy | hard&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;34.81 | 53.98&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;43.79 | 67.30&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;11.40&lt;strong&gt; | &lt;strong&gt;20.20&lt;/strong&gt;&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;14.35 | 26.80&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;- | -&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;13.92 | 24.45&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;11.99 | 21.63&lt;/td&gt;
    &lt;/tr&gt;
  &lt;/tbody&gt;
&lt;/table&gt;

&lt;/details&gt;

&lt;details&gt;
&lt;summary&gt;ASR Benchmarks on Internal Datasets (WER ↓)&lt;/summary&gt;

&lt;table&gt;
  &lt;thead&gt;
    &lt;tr&gt;
      &lt;th style="text-align: left;"&gt;&lt;/th&gt;
      &lt;th style="text-align: center;"&gt;GPT-4o&lt;br&gt;-Transcribe&lt;/th&gt;
      &lt;th style="text-align: center;"&gt;Gemini-2.5&lt;br&gt;-Pro&lt;/th&gt;
      &lt;th style="text-align: center;"&gt;Doubao-ASR&lt;/th&gt;
      &lt;th style="text-align: center;"&gt;Whisper&lt;br&gt;-large-v3&lt;/th&gt;
      &lt;th style="text-align: center;"&gt;Fun-ASR&lt;br&gt;-MLT-Nano&lt;/th&gt;
      &lt;th style="text-align: center;"&gt;Qwen3-ASR&lt;br&gt;-0.6B&lt;/th&gt;
      &lt;th style="text-align: center;"&gt;Qwen3-ASR&lt;br&gt;-1.7B&lt;/th&gt;
    &lt;/tr&gt;
  &lt;/thead&gt;
  &lt;tbody&gt;
    &lt;tr&gt;
      &lt;td colspan="8" style="text-align: left; font-style: italic; border-top: 1px solid #ddd; border-bottom: 1px solid #ddd;"&gt;Accented English&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;Dialog-Accented English&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;28.56&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;23.85&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;20.41&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;21.30&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;19.96&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;16.62&lt;strong&gt;&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;16.07&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td colspan="8" style="text-align: left; font-style: italic; border-top: 1px solid #ddd; border-bottom: 1px solid #ddd;"&gt;Chinese Mandarin&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;Elders&amp;Kids&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;14.27&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;36.93&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;4.17&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;10.61&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;4.54&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;4.48&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;3.81&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;ExtremeNoise&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;36.11&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;29.06&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;17.04&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;63.17&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;36.55&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;17.88&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;16.17&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;TongueTwister&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;20.87&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;4.97&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;3.47&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;16.63&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;9.02&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;4.06&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;2.44&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;Dialog-Mandarin&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;20.73&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;12.50&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;6.61&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;14.01&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;7.32&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;7.06&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;6.54&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td colspan="8" style="text-align: left; font-style: italic; border-top: 1px solid #ddd; border-bottom: 1px solid #ddd;"&gt;Chinese Dialect&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;Dialog-Cantonese&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;16.05&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;14.98&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;7.56&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;31.04&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;5.85&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;4.80&lt;strong&gt;&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;4.12&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;Dialog-Chinese Dialects&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;45.37&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;47.70&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;19.85&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;44.55&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;19.41&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;18.24&lt;strong&gt;&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;15.94&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
  &lt;/tbody&gt;
&lt;/table&gt;
&lt;p&gt;&lt;strong&gt;Dialect coverage:&lt;/strong&gt; Results for &lt;em&gt;Dialog-Accented English&lt;/em&gt; are averaged over 16 accents, and results for &lt;em&gt;Dialog-Chinese Dialects&lt;/em&gt; are averaged over 22 Chinese dialects.&lt;/p&gt;

&lt;/details&gt;

&lt;details&gt;
&lt;summary&gt;Multilingual ASR Benchmarks (WER ↓)&lt;/summary&gt;

&lt;table&gt;
  &lt;thead&gt;
    &lt;tr&gt;
      &lt;th style="text-align: left;"&gt;&lt;/th&gt;
      &lt;th style="text-align: center;"&gt;GLM-ASR&lt;br&gt;-Nano-2512&lt;/th&gt;
      &lt;th style="text-align: center;"&gt;Whisper&lt;br&gt;-large-v3&lt;/th&gt;
      &lt;th style="text-align: center;"&gt;Fun-ASR&lt;br&gt;-MLT-Nano&lt;/th&gt;
      &lt;th style="text-align: center;"&gt;Qwen3-ASR&lt;br&gt;-0.6B&lt;/th&gt;
      &lt;th style="text-align: center;"&gt;Qwen3-ASR&lt;br&gt;-1.7B&lt;/th&gt;
    &lt;/tr&gt;
  &lt;/thead&gt;
  &lt;tbody&gt;
    &lt;tr&gt;
      &lt;td colspan="6" style="text-align: left; font-style: italic; border-top: 1px solid #ddd; border-bottom: 1px solid #ddd;"&gt;Open-sourced Benchmarks&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;MLS&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;13.32&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;8.62&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;28.70&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;13.19&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;8.55&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;CommonVoice&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;19.40&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;10.77&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;17.25&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;12.75&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;9.18&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;MLC-SLM&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;34.93&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;15.68&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;29.94&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;15.84&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;12.74&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;Fleurs&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;16.08&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;5.27&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;10.03&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;7.57&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;4.90&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;Fleurs&lt;sup&gt;†&lt;/sup&gt;&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;20.05&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;6.85&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;31.89&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;10.37&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;6.62&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;Fleurs&lt;sup&gt;††&lt;/sup&gt;&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;24.83&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;8.16&lt;/strong&gt;&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;47.84&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;21.80&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;12.60&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td colspan="6" style="text-align: left; font-style: italic; border-top: 1px solid #ddd; border-bottom: 1px solid #ddd;"&gt;Qwen-ASR Internal Benchmarks&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;News-Multilingual&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;49.40&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;14.80&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;65.07&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;17.39&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;12.80&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
  &lt;/tbody&gt;
&lt;/table&gt;
&lt;p&gt;&lt;strong&gt;Language coverage:&lt;/strong&gt; &lt;em&gt;MLS&lt;/em&gt; includes 8 languages: {da, de, en, es, fr, it, pl, pt}.&lt;br&gt;&lt;em&gt;CommonVoice&lt;/em&gt; includes 13 languages: {en, zh, yue, zh_TW, ar, de, es, fr, it, ja, ko, pt, ru}.&lt;br&gt;&lt;em&gt;MLC-SLM&lt;/em&gt; includes 11 languages: {en, fr, de, it, pt, es, ja, ko, ru, th, vi}.&lt;br&gt;&lt;em&gt;Fleurs&lt;/em&gt; includes 12 languages: {en, zh, yue, ar, de, es, fr, it, ja, ko, pt, ru }.&lt;br&gt;&lt;em&gt;Fleurs&lt;sup&gt;†&lt;/sup&gt;&lt;/em&gt; includes 8 additional languages beyond Fleurs: {hi, id, ms, nl, pl, th, tr, vi}.&lt;br&gt;&lt;em&gt;Fleurs&lt;sup&gt;††&lt;/sup&gt;&lt;/em&gt; includes 10 additional languages beyond Fleurs&lt;sup&gt;†&lt;/sup&gt;: {cs, da, el, fa, fi, fil, hu, mk, ro, sv}.&lt;br&gt;&lt;em&gt;News-Multilingual&lt;/em&gt; includes 15 languages: {ar, de, es, fr, hi, id, it, ja, ko, nl, pl, pt, ru, th, vi}.&lt;/p&gt;

&lt;/details&gt;

&lt;details&gt;
&lt;summary&gt;Language Identification Accuracy (%) ↑&lt;/summary&gt;

&lt;table&gt;
  &lt;thead&gt;
    &lt;tr&gt;
      &lt;th style="text-align: left;"&gt;&lt;/th&gt;
      &lt;th style="text-align: center;"&gt;Whisper-large-v3&lt;/th&gt;
      &lt;th style="text-align: center;"&gt;Qwen3-ASR-0.6B&lt;/th&gt;
      &lt;th style="text-align: center;"&gt;Qwen3-ASR-1.7B&lt;/th&gt;
    &lt;/tr&gt;
  &lt;/thead&gt;
  &lt;tbody&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;MLS&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;99.9&lt;/strong&gt;&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;99.3&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;99.9&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;CommonVoice&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;92.7&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;98.2&lt;strong&gt;&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;98.7&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;MLC-SLM&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;89.2&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;92.7&lt;strong&gt;&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;94.1&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;Fleurs&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;94.6&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;97.1&lt;strong&gt;&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;98.7&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr style="border-top: 1px solid #ddd;"&gt;
      &lt;td style="text-align: left;"&gt;&lt;em&gt;Avg.&lt;/em&gt;&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;94.1&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;96.8&lt;strong&gt;&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;97.9&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
  &lt;/tbody&gt;
&lt;/table&gt;
&lt;p&gt;&lt;strong&gt;Language coverage:&lt;/strong&gt; The language sets follow Multilingual ASR Benchmarks. Here, Fleurs corresponds to Fleurs&lt;sup&gt;††&lt;/sup&gt; in Multilingual ASR Benchmarks and covers 30 languages.&lt;/p&gt;

&lt;/details&gt;

&lt;details&gt;
&lt;summary&gt;Singing Voice &amp; Song Transcription (WER ↓)&lt;/summary&gt;

&lt;table&gt;
  &lt;thead&gt;
    &lt;tr&gt;
      &lt;th style="text-align: left;"&gt;&lt;/th&gt;
      &lt;th style="text-align: center;"&gt;GPT-4o&lt;br&gt;-Transcribe&lt;/th&gt;
      &lt;th style="text-align: center;"&gt;Gemini-2.5&lt;br&gt;-Pro&lt;/th&gt;
      &lt;th style="text-align: center;"&gt;Doubao-ASR&lt;br&gt;-1.0&lt;/th&gt;
      &lt;th style="text-align: center;"&gt;Whisper&lt;br&gt;-large-v3&lt;/th&gt;
      &lt;th style="text-align: center;"&gt;Fun-ASR-MLT&lt;br&gt;-Nano&lt;/th&gt;
      &lt;th style="text-align: center;"&gt;Qwen3-ASR&lt;br&gt;-1.7B&lt;/th&gt;
    &lt;/tr&gt;
  &lt;/thead&gt;
  &lt;tbody&gt;
    &lt;tr&gt;
      &lt;td colspan="7" style="text-align: left; font-style: italic; border-top: 1px solid #ddd; border-bottom: 1px solid #ddd;"&gt;Singing&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;M4Singer&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;16.77&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;20.88&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;7.88&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;13.58&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;7.29&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;5.98&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;MIR-1k-vocal&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;11.87&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;9.85&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;6.56&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;11.71&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;8.17&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;6.25&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;Opencpop&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;7.93&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;6.49&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;3.80&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;9.52&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;2.98&lt;/strong&gt;&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;3.08&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;Popcs&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;32.84&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;15.13&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;8.97&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;13.77&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;9.42&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;8.52&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td colspan="7" style="text-align: left; font-style: italic; border-top: 1px solid #ddd; border-bottom: 1px solid #ddd;"&gt;Songs with BGM&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;EntireSongs-en&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;30.71&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;12.18&lt;/strong&gt;&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;33.51&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;N/A&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;N/A&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;14.60&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;EntireSongs-zh&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;34.86&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;18.68&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;23.99&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;N/A&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;N/A&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;13.91&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
  &lt;/tbody&gt;
&lt;/table&gt;

&lt;/details&gt;

&lt;details&gt;
&lt;summary&gt;ASR Inference Mode Performance (WER ↓)&lt;/summary&gt;

&lt;table&gt;
  &lt;thead&gt;
    &lt;tr&gt;
      &lt;th style="text-align: left;"&gt;Model&lt;/th&gt;
      &lt;th style="text-align: left;"&gt;Infer. Mode&lt;/th&gt;
      &lt;th style="text-align: center;"&gt;Librispeech&lt;/th&gt;
      &lt;th style="text-align: center;"&gt;Fleurs-en&lt;/th&gt;
      &lt;th style="text-align: center;"&gt;Fleurs-zh&lt;/th&gt;
      &lt;th style="text-align: center;"&gt;Avg.&lt;/th&gt;
    &lt;/tr&gt;
  &lt;/thead&gt;
  &lt;tbody&gt;
    &lt;tr&gt;
      &lt;td rowspan="2" style="text-align: left; vertical-align: middle;"&gt;Qwen3-ASR-1.7B&lt;/td&gt;
      &lt;td style="text-align: left;"&gt;Offline&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;1.63 | 3.38&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;3.35&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;2.41&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;2.69&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;Streaming&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;1.95 | 4.51&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;4.02&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;2.84&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;3.33&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr style="border-top: 1px solid #ddd;"&gt;
      &lt;td rowspan="2" style="text-align: left; vertical-align: middle;"&gt;Qwen3-ASR-0.6B&lt;/td&gt;
      &lt;td style="text-align: left;"&gt;Offline&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;2.11 | 4.55&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;4.39&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;2.88&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;3.48&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;Streaming&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;2.54 | 6.27&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;5.38&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;3.40&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;4.40&lt;/td&gt;
    &lt;/tr&gt;
  &lt;/tbody&gt;
&lt;/table&gt;

&lt;/details&gt;

&lt;details&gt;
&lt;summary&gt;Forced Alignment Benchmarks (AAS ms ↓)&lt;/summary&gt;

&lt;table&gt;
  &lt;thead&gt;
    &lt;tr&gt;
      &lt;th style="text-align: left;"&gt;&lt;/th&gt;
      &lt;th style="text-align: center;"&gt;Monotonic-Aligner&lt;/th&gt;
      &lt;th style="text-align: center;"&gt;NFA&lt;/th&gt;
      &lt;th style="text-align: center;"&gt;WhisperX&lt;/th&gt;
      &lt;th style="text-align: center;"&gt;Qwen3-ForcedAligner-0.6B&lt;/th&gt;
    &lt;/tr&gt;
  &lt;/thead&gt;
  &lt;tbody&gt;
    &lt;tr&gt;
      &lt;td colspan="5" style="text-align: left; font-style: italic; border-top: 1px solid #ddd; border-bottom: 1px solid #ddd;"&gt;MFA-Labeled Raw&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;Chinese&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;161.1&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;109.8&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;33.1&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;English&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;107.5&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;92.1&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;37.5&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;French&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;100.7&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;145.3&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;41.7&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;German&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;122.7&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;165.1&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;46.5&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;Italian&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;142.7&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;155.5&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;75.5&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;Japanese&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;42.2&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;Korean&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;37.2&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;Portuguese&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;38.4&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;Russian&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;200.7&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;40.2&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;Spanish&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;124.7&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;108.0&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;36.8&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;&lt;em&gt;Avg.&lt;/em&gt;&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;161.1&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;129.8&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;133.2&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;42.9&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td colspan="5" style="text-align: left; font-style: italic; border-top: 1px solid #ddd; border-bottom: 1px solid #ddd;"&gt;MFA-Labeled Concat-300s&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;Chinese&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;1742.4&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;235.0&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;36.5&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;English&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;226.7&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;227.2&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;58.6&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;French&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;230.6&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;2052.2&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;53.4&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;German&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;220.3&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;993.4&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;62.4&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;Italian&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;290.5&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;5719.4&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;81.6&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;Japanese&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;81.3&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;Korean&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;42.2&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;Portuguese&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;50.0&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;Russian&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;283.3&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;43.0&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;Spanish&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;240.2&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;4549.9&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;39.6&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;Cross-lingual&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;34.2&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;&lt;em&gt;Avg.&lt;/em&gt;&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;1742.4&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;246.7&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;2708.4&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;52.9&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td colspan="5" style="text-align: left; font-style: italic; border-top: 1px solid #ddd; border-bottom: 1px solid #ddd;"&gt;Human-Labeled&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;Raw&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;49.9&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;88.6&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;27.8&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;Raw-Noisy&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;53.3&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;89.5&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;41.8&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;Concat-60s&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;51.1&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;86.7&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;25.3&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;Concat-300s&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;410.8&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;140.0&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;24.8&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;Concat-Cross-lingual&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;42.5&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
    &lt;tr&gt;
      &lt;td style="text-align: left;"&gt;&lt;em&gt;Avg.&lt;/em&gt;&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;141.3&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;101.2&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;-&lt;/td&gt;
      &lt;td style="text-align: center;"&gt;&lt;strong&gt;32.4&lt;/strong&gt;&lt;/td&gt;
    &lt;/tr&gt;
  &lt;/tbody&gt;
&lt;/table&gt;

&lt;/details&gt;


## Citation

If you find our paper and code useful in your research, please consider giving a star :star: and citation :pencil: :)

```BibTeX
@article{Qwen3-ASR,
  title={Qwen3-ASR Technical Report},
  author={Xian Shi, Xiong Wang, Zhifang Guo, Yongqi Wang, Pei Zhang, Xinyu Zhang, Zishan Guo, Hongkun Hao, Yu Xi, Baosong Yang, Jin Xu, Jingren Zhou, Junyang Lin},
  journal={arXiv preprint arXiv:2601.21337},
  year={2026}
}
```


## Star History

[[Star History Chart](https://api.star-history.com/svg?repos=QwenLM/Qwen3-ASR&amp;type=Date)](https://star-history.com/#QwenLM/Qwen3-ASR&amp;Date)

&lt;br&gt;
