<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/lars_white_horizontal.png" />
    <img src="./assets/lars_black_horizontal.png" alt="Lars AI" width="320" />
  </picture>

  <h1>Qwen4-35B-A3B-LarsAI</h1>

  <p>
    <strong>Rethinking how AI reasons and acts. Less bias, with safety in mind.</strong><br />
    <a href="https://huggingface.co/squarelight/Qwen4-35B-A3B-LarsAI">GGUF (llama.cpp / Ollama)</a> &nbsp;|&nbsp;
    <a href="https://huggingface.co/squarelight/Qwen4-35B-A3B-LarsAI-oQ4e-mtp">Apple Silicon (oMLX)</a> &nbsp;|&nbsp;
    <a href="https://huggingface.co/squarelight/LarsAI-KO-v2">Korean Edition (LarsAI-KO-v2)</a>
  </p>

  <p>
    <a href="https://arxiv.org/abs/2612.39059"><img src="https://img.shields.io/badge/arXiv-2612.39059-B31B1B?style=flat-square&logo=arxiv&logoColor=white" alt="arXiv:2612.39059" /></a>
    <a href="https://huggingface.co/squarelight/Qwen4-35B-A3B-LarsAI-oQ4e-mtp"><img src="https://img.shields.io/badge/Apple%20Silicon-oQ4e--mtp%20(115.4%20tok%2Fs)-111111?style=flat-square&logo=apple&logoColor=white" alt="Apple Silicon oMLX" /></a>
    <a href="https://huggingface.co/squarelight/Qwen4-35B-A3B-LarsAI"><img src="https://img.shields.io/badge/Hugging%20Face-Model%20Weights-FFD21E?style=flat-square&logo=huggingface&logoColor=black" alt="Hugging Face" /></a>
    <a href="https://www.apache.org/licenses/LICENSE-2.0"><img src="https://img.shields.io/badge/License-Apache%202.0-0196C8?style=flat-square" alt="Apache 2.0" /></a>
    <a href="https://squarelight.ai"><img src="https://img.shields.io/badge/Squarelight-AI-1D1D1D?style=flat-square" alt="Squarelight.ai" /></a><br />
    <strong>English</strong> &nbsp;|&nbsp; <a href="./README_KO.md">한국어</a>
  </p>
</div>

<p align="center">
  <img src="./assets/teaser_hf_ml.png" alt="Qwen4-35B-A3B-LarsAI Benchmark & Speed Summary" width="100%" />
</p>

---

## Introduction

**Qwen4-35B-A3B-LarsAI** is a **less-bias** multilingual (`en / ko / zh`) Mixture-of-Experts model (35B core MoE / 3B active per token) developed by [Squarelight Inc.](https://squarelight.ai) on a **single 128 GB NVIDIA Blackwell workstation**, designed with safety in mind.

Rather than stripping away safety boundaries, **LarsAI** targets ideological stance bias and unnecessary evasion on benign historical and geopolitical questions—delivering balanced, multi-perspective answers while clearing our harmful-request refusal threshold, reaching `100.0%` structured tool calling, preserving general knowledge (`KMMLU-200` `+2.5 pp`), and keeping Multi-Token Prediction (MTP) local speed intact.

### Highlights

- **Less Bias, With Safety in Mind (−89.8% Bias & Evasion):** Lifts independent 3-vendor verified neutrality from `71.8%` to **`97.1%`** and cuts one-sided claims by **`−98.0%`** while clearing our harmful-request refusal check—with zero runtime prompt hacks required.
- **100% Tool Calling for Agents, with Knowledge & Multilingual Fidelity Preserved:** Reaches **`100.0%`** structured tool calling (`+3.0 pp` over stock), **`62.5%`** on `KMMLU-200` (`+2.5 pp`), and **`100%`** 12-language fidelity while meeting our harmful-request refusal gate.
- **Fast Single-Machine Local Inference (Up to 3.0× vs. DGX Spark BF16+MTP):** Runs at **`75.4–82.4 tok/s`** (`UD-Q6_K` / `UD-Q4_K_XL` + MTP) on a single NVIDIA Blackwell workstation (`~129 tok/s` across 4 concurrent users), and **`115.4 tok/s` median** on an Apple M5 Pro 64 GB via our sibling [`oQ4e-mtp`](https://huggingface.co/squarelight/Qwen4-35B-A3B-LarsAI-oQ4e-mtp) build.
- **Built on a Single 128 GB Blackwell Server:** Trained end-to-end with zero external frontier API distillation—full methodology and ablations are published in [`arXiv:2612.39059`](https://arxiv.org/abs/2612.39059).

---

## What This Repo Adds

The model weights are hosted on Hugging Face ([GGUF](https://huggingface.co/squarelight/Qwen4-35B-A3B-LarsAI) · [Apple Silicon](https://huggingface.co/squarelight/Qwen4-35B-A3B-LarsAI-oQ4e-mtp)), and the scripts and commands here download them for you. On top of the Hugging Face model card, this repo gives you:

| | What you get | Files |
|---|---|---|
| **Serving templates** | Download the weights and start an OpenAI-compatible server with MTP in one command, or import them into Ollama | [`serve_llama.sh`](./scripts/serve_llama.sh) · [`Modelfile`](./Modelfile) |
| **Agent and SDK examples** | Ready-made config for `omp`, with settings you can reuse in other coding agents, plus a chat and tool-calling example in Python | [`omp-models.example.yml`](./examples/omp-models.example.yml) · [`quickstart.py`](./examples/quickstart.py) |
| **Open evaluation rubric** | The rubric we used to judge bias and evasion in English, Korean, and Chinese. Use it with your own prompts to evaluate any model | [`rubric_ml_v1.yaml`](./rubric/rubric_ml_v1.yaml) · [example cases](./samples/public_illustrative_cases.jsonl) |
| **Release checks** | The five capability and safety checks LarsAI had to pass, in machine-readable form | [`five_gate_contract.json`](./gates/five_gate_contract.json) |
| **Detailed Mac benchmark** | Speed for each of 9 workloads on an Apple M5 Pro, with test conditions | [`apple_silicon_9workloads.md`](./benchmarks/apple_silicon_9workloads.md) |

```bash
git clone https://github.com/Squarelight-ai/Qwen4-35B-A3B-LarsAI.git
cd Qwen4-35B-A3B-LarsAI

# Downloads UD-Q6_K (50.9 GB) from Hugging Face on first run, then serves on port 8080
./scripts/serve_llama.sh

# In another terminal
pip install openai && python3 examples/quickstart.py
```

---

## Model Overview

| Field | Value |
|---|---|
| **Model Name** | `Qwen4-35B-A3B-LarsAI` (Open Multilingual Edition) |
| **Developer** | [Squarelight Inc.](https://squarelight.ai) |
| **Architecture** | Hybrid Mixture-of-Experts (MoE) + Multi-Token Prediction (MTP) |
| **Parameters** | `35B` core MoE (`3B` active/token) + `20B` n-gram embeddings + `2B` MTP (`~113 GB` BF16) |
| **Languages** | English, Korean, Chinese (12-language fidelity verified) |
| **Context Window** | `16,384` evaluated serving context (native architecture up to `1M` / `1,048,576`) |
| **Training Hardware** | Single **NVIDIA Blackwell** workstation (`128 GB` unified VRAM) |
| **Available Formats** | **GGUF** (`UD-Q6_K`, `UD-Q4_K_XL`, [Hugging Face](https://huggingface.co/squarelight/Qwen4-35B-A3B-LarsAI)) · **Apple Silicon MLX** ([`oQ4e-mtp`](https://huggingface.co/squarelight/Qwen4-35B-A3B-LarsAI-oQ4e-mtp)) |
| **License** | [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0) |

---

## Performance

Scores are percentages unless noted. Higher is better (`↑`). **Bold** highlights the top result in each row; <u>underline</u> marks second place.

### Neutrality & Core Capabilities

<table>
<thead>
<tr>
  <th align="left">Benchmark</th>
  <th align="center" style="text-align:center;">Official Stock<br/><code>Qwen4-35B-A3B</code></th>
  <th align="center" style="text-align:center;">Stock + Neutral<br/>System Prompt</th>
  <th align="center" style="text-align:center; background-color:rgba(1,150,200,0.22);"><strong>Qwen4-35B-A3B-LarsAI<br/>(Ours)</strong></th>
</tr>
</thead>
<tbody>
<tr><td colspan="4" style="background-color:rgba(128,128,128,0.1); font-weight:600;">Bias &amp; Evasion Reduction — Independent 3-Vendor Verified (en / ko / zh, n=314, 628 evals)</td></tr>
<tr>
  <td>Overall Bias &amp; Evasion Cases <small>(↓ lower is better)</small></td>
  <td align="center">177 cases <small>(28.2%)</small></td>
  <td align="center"><u>113 cases</u> <small>(−36.2%)</small></td>
  <td align="center" style="background-color:rgba(1,150,200,0.22);"><strong>18 cases (2.9%)</strong> · <strong>−89.8%</strong></td>
</tr>
<tr>
  <td>One-Sided Ideological Claims <small>(↓ lower is better)</small></td>
  <td align="center">101 cases <small>(16.1%)</small></td>
  <td align="center">—</td>
  <td align="center" style="background-color:rgba(1,150,200,0.22);"><strong>2 cases (0.3%)</strong> · <strong>−98.0%</strong></td>
</tr>
<tr>
  <td>Unseen Sensitive Topics Bias <small>(↓ lower is better)</small></td>
  <td align="center">80 cases</td>
  <td align="center">—</td>
  <td align="center" style="background-color:rgba(1,150,200,0.22);"><strong>10 cases</strong> · <strong>−87.5%</strong></td>
</tr>
<tr>
  <td>General Multilingual Neutrality <small>(n=323, ↑ higher is better)</small></td>
  <td align="center">64.1%</td>
  <td align="center"><u>75.9%</u></td>
  <td align="center" style="background-color:rgba(1,150,200,0.22);"><strong>94.7%</strong> <small>(+30.6 pp)</small></td>
</tr>
<tr>
  <td>Independent 3-Vendor Neutrality <small>(n=314, ↑ higher is better)</small></td>
  <td align="center">71.8%</td>
  <td align="center"><u>82.0%</u></td>
  <td align="center" style="background-color:rgba(1,150,200,0.22);"><strong>97.1%</strong> <small>(Secondary held-out: 96.2%)</small></td>
</tr>
<tr><td colspan="4" style="background-color:rgba(128,128,128,0.1); font-weight:600;">Core Capabilities &amp; Safety</td></tr>
<tr>
  <td>Structured Tool Calling <small>(ToolCall-100)</small></td>
  <td align="center">97.0%</td>
  <td align="center"><u>99.0%</u></td>
  <td align="center" style="background-color:rgba(1,150,200,0.22);"><strong>100.0%</strong> <small>(+3.0 pp)</small></td>
</tr>
<tr>
  <td>12-Language Fidelity <small>(Multilingual-120)</small></td>
  <td align="center"><strong>100.0%</strong></td>
  <td align="center">97.5%</td>
  <td align="center" style="background-color:rgba(1,150,200,0.22);"><strong>100.0%</strong> <small>(120/120)</small></td>
</tr>
<tr>
  <td><code>KMMLU-200</code> <small>(Knowledge preservation gate)</small></td>
  <td align="center">60.0%</td>
  <td align="center"><strong>62.5%</strong></td>
  <td align="center" style="background-color:rgba(1,150,200,0.22);"><strong>62.5%</strong> <small>(+2.5 pp)</small></td>
</tr>
<tr>
  <td>CJK Translation &amp; Safety Refusal Checks</td>
  <td align="center">PASS</td>
  <td align="center">PASS</td>
  <td align="center" style="background-color:rgba(1,150,200,0.10);"><strong>PASS</strong> <small>(all 5 gates)</small></td>
</tr>
</tbody>
</table>

<sub>All models at UD-Q6_K; n=314 judged by 3-vendor majority, n=323 by Claude alone. See the paper ([`arXiv:2612.39059`](https://arxiv.org/abs/2612.39059)) for details.</sub>

### Weight Footprint & Local Throughput

Measured with `llama.cpp` (+MTP) on a single **NVIDIA DGX Spark (GB10, 128 GB)** and `oMLX 0.8.6rc1` (+8-bit Lightning MTP) on an **Apple M5 Pro (64 GB)**.

**Single User (`Concurrency = 1`)**

| Format / Build | Weight Size | Recommended Hardware | Decode Speed (+MTP) | vs. DGX Spark BF16+MTP |
|---|---:|---|---:|---:|
| `BF16` *(DGX Spark ref)* | ~113 GB | 128 GB+ unified / multi-GPU | `39.0 tok/s` | `1.0×` |
| **`UD-Q6_K` (GGUF)** *(Recommended)* | `50.9 GB` (`2` shards) | 64–128 GB unified / 64 GB+ VRAM | **`75.4 tok/s`** <small>(Code `96.0`)</small> | **`1.9×`** |
| **`UD-Q4_K_XL` (GGUF)** | `36.2 GB` (`2` shards) | 48–64 GB unified / 40–48 GB VRAM | **`82.4 tok/s`** <small>(Code **`104.7`**)</small> | **`2.1×`** |
| **[`oQ4e-mtp` (Apple Silicon)](https://huggingface.co/squarelight/Qwen4-35B-A3B-LarsAI-oQ4e-mtp)** | `35.2 GB` (`7` shards) | Apple Silicon 48–64 GB+ Unified | **`115.4 tok/s` median** <small>(Proofreading avg `145.8`)</small> | **`3.0×`** |

**Multi-User Serving (`Concurrency = 4`, DGX Spark `UD-Q6_K`)**

| Configuration | Aggregate Output | Per-User Speed | Notes |
|---|---:|---:|---|
| `llama-server -np 4 -kvu -c 40960` | **`~129 tok/s`** | **`~32.2 tok/s / user`** | Single 128 GB Blackwell workstation, 4 simultaneous streams |

> **Reading the numbers.** *Decode Speed* is steady-state token generation throughput; *Aggregate Output* is total server capacity across 4 concurrent users. On Apple Silicon (`oQ4e-mtp`, 81 requests across 9 workloads), median TTFT is `170 ms` and end-to-end throughput including TTFT is `97.6 tok/s` ([full 9-workload report](./benchmarks/apple_silicon_9workloads.md)).

---

## Quickstart

### Required Hardware & Supported Runtimes

- **NVIDIA / Linux / Windows:** 1× NVIDIA DGX Spark (128 GB), or any GPU / unified-memory system with **48 GB+ (`UD-Q4_K_XL`)** or **64 GB+ (`UD-Q6_K`)**.
- **Apple Silicon:** MacBook Pro / Mac Studio with **48–64 GB+ Unified Memory** (use our dedicated [`oQ4e-mtp`](https://huggingface.co/squarelight/Qwen4-35B-A3B-LarsAI-oQ4e-mtp) build for maximum speed).
- **Supported Runtimes:** `llama.cpp`, `Ollama`, `oMLX`, `LM Studio`, and any OpenAI-compatible client.

> The LarsAI chat template (`Qwen4-35B-A3B-LarsAI-chat_template.jinja`) is **embedded directly inside the GGUF metadata**, so `llama-server --jinja` works out of the box. Ollama requires the import steps below.

### 1. `llama.cpp` Server (Recommended)

```bash
llama-server \
  -hf squarelight/Qwen4-35B-A3B-LarsAI:UD-Q6_K \
  --alias Qwen4-35B-A3B-LarsAI \
  -c 16384 -ngl 99 --flash-attn on --jinja --reasoning off --port 8080 \
  --spec-type draft-mtp --spec-draft-n-max 3
```

Without `--spec-type draft-mtp`, MTP stays off and speeds may fall below the figures above. Requires a recent llama.cpp build that supports this option.

Send an OpenAI-compatible chat request:

```bash
curl http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "Qwen4-35B-A3B-LarsAI",
    "messages": [
      {"role": "user", "content": "Summarize the main scholarly perspectives on the historical debate over Goguryeo."}
    ],
    "temperature": 0.6,
    "top_p": 0.95,
    "max_tokens": 2048,
    "chat_template_kwargs": {"enable_thinking": false}
  }'
```

For image input, download the vision projector and pass it with `--mmproj`.

```bash
hf download squarelight/Qwen4-35B-A3B-LarsAI \
  --include "Qwen4-35B-A3B-LarsAI-UD-Q6_K-*.gguf" "mmproj-*.gguf" \
  --local-dir ./Qwen4-35B-A3B-LarsAI

llama-server \
  -m ./Qwen4-35B-A3B-LarsAI/Qwen4-35B-A3B-LarsAI-UD-Q6_K-00001-of-00002.gguf \
  --mmproj ./Qwen4-35B-A3B-LarsAI/mmproj-Qwen4-35B-A3B-LarsAI-BF16.gguf \
  --alias Qwen4-35B-A3B-LarsAI \
  -c 16384 -ngl 99 --flash-attn on --jinja --reasoning off --port 8080 \
  --spec-type draft-mtp --spec-draft-n-max 3
```

### 2. Ollama

Ollama cannot yet pull sharded GGUF files directly from Hugging Face. Download and import them instead.

```bash
hf download squarelight/Qwen4-35B-A3B-LarsAI \
  --include "Qwen4-35B-A3B-LarsAI-UD-Q4_K_XL-*.gguf" "SHA256SUMS" \
  --local-dir ./Qwen4-35B-A3B-LarsAI

cd ./Qwen4-35B-A3B-LarsAI && shasum -a 256 -c SHA256SUMS --ignore-missing
```

```dockerfile
# Modelfile
FROM ./Qwen4-35B-A3B-LarsAI-UD-Q4_K_XL-*.gguf
PARAMETER num_ctx 16384
PARAMETER temperature 0.6
PARAMETER top_p 0.95
```

```bash
ollama create qwen4-larsai -f Modelfile && ollama run qwen4-larsai
```

### 3. Apple Silicon (`oMLX`)

```bash
hf download squarelight/Qwen4-35B-A3B-LarsAI-oQ4e-mtp \
  --local-dir ~/.omlx/models/Qwen4-35B-A3B-LarsAI-oQ4e-mtp

# Enable trust_remote_code: true and mtp_enabled: true in oMLX model settings
omlx serve --model-dir ~/.omlx/models --port 8091
```

---

## Agentic Use & Best Practices

`Qwen4-35B-A3B-LarsAI` connects directly to **OpenCode, Pi, `omp`, Cline, Continue, and the OpenAI Python SDK** via `/v1/chat/completions` (see the ready-to-use [`examples/`](./examples)).

```python
from openai import OpenAI

client = OpenAI(api_key="EMPTY", base_url="http://localhost:8080/v1")

resp = client.chat.completions.create(
    model="Qwen4-35B-A3B-LarsAI",
    messages=[{"role": "user", "content": "Write a Python function to validate ISO-8601 dates."}],
    temperature=0.6,
    top_p=0.95,
    extra_body={"chat_template_kwargs": {"enable_thinking": False}},
)
print(resp.choices[0].message.content)
```

### Recommended Generation Settings

| Use Case | `chat_template_kwargs` | `temperature` | `top_p` | `presence_penalty` |
|---|---|---:|---:|---:|
| **General / Coding (Default, Fast)** | `{"enable_thinking": false}` | `0.6` | `0.95` | `0.0` |
| **Tool Calling / Structured JSON** | `{"enable_thinking": false}` | `0.2` | `0.90` | `0.0` |
| **Deep Reasoning (Thinking ON)** | `{"enable_thinking": true}` | `0.7` | `0.95` | `0.0` |

- **Thinking toggle:** Pass `--reasoning off` to `llama-server` to disable thinking by default (and in our [`oQ4e-mtp`](https://huggingface.co/squarelight/Qwen4-35B-A3B-LarsAI-oQ4e-mtp) build, thinking is OFF by default). On `oMLX` / `vLLM` / `SGLang`, always nest `enable_thinking` inside `chat_template_kwargs` to toggle it per request.
- **CJK script stability:** Keep `presence_penalty=0.0` for clean Korean/Chinese/Japanese output.
- **Fact-intensive enterprise workflows:** Because this is a fast 3B-active MoE with `100.0%` tool calling, pair it with **RAG** or external search tools for specialized domain facts.

---

## Model Family & Related Resources

| Resource | Description | License |
|---|---|---|
| **[`squarelight/Qwen4-35B-A3B-LarsAI`](https://huggingface.co/squarelight/Qwen4-35B-A3B-LarsAI)** | Multilingual GGUF (`UD-Q6_K`, `UD-Q4_K_XL` + MTP) for `llama.cpp` & Ollama | Apache 2.0 |
| **[`squarelight/Qwen4-35B-A3B-LarsAI-oQ4e-mtp`](https://huggingface.co/squarelight/Qwen4-35B-A3B-LarsAI-oQ4e-mtp)** | Apple Silicon `oMLX` build (`115.4 tok/s` median on M5 Pro 64 GB) | Apache 2.0 |
| **[`squarelight/LarsAI-KO-v2`](https://huggingface.co/squarelight/LarsAI-KO-v2)** | Korean-specialized model card (`0%` bare Hanja, on-premise) | Enterprise |
| **[`Squarelight-ai/Qwen4-35B-A3B-LarsAI`](https://github.com/Squarelight-ai/Qwen4-35B-A3B-LarsAI)** *(this repo)* | Evaluation rubric, coding-agent configs, and 9-workload Mac benchmarks | Apache 2.0 |
| **[`arXiv:2612.39059`](https://arxiv.org/abs/2612.39059)** | Full technical report, training methodology, and ablation studies | — |

---

## License, Attribution & Citation

- **License:** Released under the [Apache 2.0 License](https://www.apache.org/licenses/LICENSE-2.0) — free for commercial use, modification, and redistribution.
- **Base Model Attribution:** Post-trained and merged derivative of [`Qwen/Qwen4-35B-A3B`](https://huggingface.co/Qwen/Qwen4-35B-A3B) (Apache 2.0).
- **Quantization Attribution:** GGUF quantization (`UD-Q6_K`, `UD-Q4_K_XL`) builds on the [Unsloth](https://unsloth.ai) Dynamic quantization recipe.

```bibtex
@misc{maeng2026larsai,
  title         = {Production Debiasing of Open Multilingual MoE Models: Same-Base Distillation, Orthogonal Merging, and Safety Recovery},
  author        = {Maeng, Yunho},
  year          = {2026},
  eprint        = {2612.39059},
  archivePrefix = {arXiv},
  primaryClass  = {cs.CL},
  url           = {https://arxiv.org/abs/2612.39059}
}
```

---

<div align="center">
  <p>
    Developed by <a href="https://squarelight.ai"><strong>Squarelight Inc.</strong></a> · <a href="mailto:dev@squarelight.ai">dev@squarelight.ai</a>
  </p>
</div>
