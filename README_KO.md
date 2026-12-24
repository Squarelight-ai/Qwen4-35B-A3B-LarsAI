<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/lars_white_horizontal.png" />
    <img src="./assets/lars_black_horizontal.png" alt="Lars AI" width="320" />
  </picture>

  <h1>Qwen4-35B-A3B-LarsAI</h1>

  <p>
    <strong>더 균형 잡힌 판단과 실행을 위해, AI를 다시 설계하다.</strong><br />
    <a href="https://huggingface.co/squarelight/Qwen4-35B-A3B-LarsAI">GGUF (llama.cpp / Ollama)</a> &nbsp;|&nbsp;
    <a href="https://huggingface.co/squarelight/Qwen4-35B-A3B-LarsAI-oQ4e-mtp">Apple Silicon (oMLX)</a> &nbsp;|&nbsp;
    <a href="https://huggingface.co/squarelight/LarsAI-KO-v2">한국어 특화 (LarsAI-KO-v2)</a>
  </p>

  <p>
    <a href="https://arxiv.org/abs/2612.39059"><img src="https://img.shields.io/badge/arXiv-2612.39059-B31B1B?style=flat-square&logo=arxiv&logoColor=white" alt="arXiv:2612.39059" /></a>
    <a href="https://huggingface.co/squarelight/Qwen4-35B-A3B-LarsAI-oQ4e-mtp"><img src="https://img.shields.io/badge/Apple%20Silicon-oQ4e--mtp%20(115.4%20tok%2Fs)-111111?style=flat-square&logo=apple&logoColor=white" alt="Apple Silicon oMLX" /></a>
    <a href="https://huggingface.co/squarelight/Qwen4-35B-A3B-LarsAI"><img src="https://img.shields.io/badge/Hugging%20Face-Model%20Weights-FFD21E?style=flat-square&logo=huggingface&logoColor=black" alt="Hugging Face" /></a>
    <a href="https://www.apache.org/licenses/LICENSE-2.0"><img src="https://img.shields.io/badge/License-Apache%202.0-0196C8?style=flat-square" alt="Apache 2.0" /></a>
    <a href="https://squarelight.ai"><img src="https://img.shields.io/badge/Squarelight-AI-1D1D1D?style=flat-square" alt="Squarelight.ai" /></a><br />
    <a href="./README.md">English</a> &nbsp;|&nbsp; <strong>한국어</strong>
  </p>
</div>

<p align="center">
  <img src="./assets/teaser_hf_ml_ko.png" alt="Qwen4-35B-A3B-LarsAI 벤치마크 및 추론 속도 요약" width="100%" />
</p>

---

## 모델 소개

**Qwen4-35B-A3B-LarsAI**는 [스퀘어라이트㈜(Squarelight Inc.)](https://squarelight.ai)가 **단일 NVIDIA Blackwell 128 GB 서버**에서 안전성을 염두에 두고 학습해 공개하는 **저편향(Less-Bias)** 다국어(`en / ko / zh`) MoE 모델(코어 35B / 활성 3B)입니다.

안전 경계를 무작정 허무는 방식과 달리, **LarsAI**는 유해 요청 거절 기준을 통과하는 선에서 역사·지정학 등 정상적인 질의의 한쪽 편향과 불필요한 회피를 정밀하게 줄였습니다. 덕분에 도구 호출(`100.0%`)과 기준 지식 지표(`KMMLU-200` `+2.5%p`)를 해치지 않고 오히려 끌어올렸으며, Multi-Token Prediction(MTP)을 보존해 로컬 단일 장비에서도 빠르게 동작합니다.

### 주요 특징

- **안전을 염두에 두고 편향·회피만 감축 (−89.8%):** Claude·GPT·Gemini 독립 3사 교차 검증에서 중립 응답률을 `71.8%`에서 <strong>`97.1%`</strong>로 높이고 일방적 단정을 **`−98.0%`** 줄였으며, 유해 요청 거절 기준도 통과했습니다.
- **에이전트용 도구 호출 100%, `KMMLU-200`·다국어 성능 유지:** 구조화 도구 호출 **`100.0%`**(순정 대비 `+3.0%p`), 기준 지식 평가 `KMMLU-200` **`62.5%`**(`+2.5%p`), 12개 언어 충실도 <strong>`100%`</strong>를 달성하고 유해 요청 거절 기준을 통과했습니다.
- **단일 장비 초고속 로컬 추론 (DGX Spark BF16+MTP 대비 최대 3.0×):** 단일 NVIDIA Blackwell 서버에서 **`75.4–82.4 tok/s`**(4명 동시 접속 시 총 **`~129 tok/s`**), Apple M5 Pro 64 GB에서는 전용 [`oQ4e-mtp`](https://huggingface.co/squarelight/Qwen4-35B-A3B-LarsAI-oQ4e-mtp) 빌드로 <strong>중앙값 `115.4 tok/s`</strong>를 기록합니다.
- **외부 프론티어 API 증류 없이 단일 128 GB 서버로 완성:** 전체 학습 방법론과 어블레이션 실험은 기술 보고서([`arXiv:2612.39059`](https://arxiv.org/abs/2612.39059))에 상세히 공개되어 있습니다.

---

## 이 GitHub 저장소에 더 있는 것

모델 가중치는 Hugging Face([GGUF](https://huggingface.co/squarelight/Qwen4-35B-A3B-LarsAI) · [Apple Silicon](https://huggingface.co/squarelight/Qwen4-35B-A3B-LarsAI-oQ4e-mtp))에 있고, 여기 있는 스크립트와 명령이 가중치를 내려받아 실행합니다. 이 저장소에는 Hugging Face 모델 카드에 더해 다음 자료가 있습니다.

| | 내용 | 파일 |
|---|---|---|
| **실행 템플릿** | 명령 하나로 가중치를 내려받아 MTP를 켠 OpenAI 호환 서버 실행, Ollama로 가져오기 | [`serve_llama.sh`](./scripts/serve_llama.sh) · [`Modelfile`](./Modelfile) |
| **에이전트·SDK 예제** | 바로 쓰는 `omp` 설정(다른 코딩 에이전트에도 같은 값 활용), 파이썬 대화·도구 호출 예제 | [`omp-models.example.yml`](./examples/omp-models.example.yml) · [`quickstart.py`](./examples/quickstart.py) |
| **공개 평가 루브릭** | 영어·한국어·중국어 답변의 편향과 회피를 판정한 채점 기준. 직접 준비한 질문으로 다른 모델도 평가 가능 | [`rubric_ml_v1.yaml`](./rubric/rubric_ml_v1.yaml) · [예시 사례](./samples/public_illustrative_cases.jsonl) |
| **출시 점검 기준** | LarsAI가 통과한 역량·안전 기준 5개를 정리한 JSON 파일 | [`five_gate_contract.json`](./gates/five_gate_contract.json) |
| **맥 상세 벤치마크** | Apple M5 Pro에서 9개 작업별로 잰 속도와 측정 조건 | [`apple_silicon_9workloads.md`](./benchmarks/apple_silicon_9workloads.md) |

```bash
git clone https://github.com/Squarelight-ai/Qwen4-35B-A3B-LarsAI.git
cd Qwen4-35B-A3B-LarsAI

# 처음 실행할 때 Hugging Face에서 UD-Q6_K(50.9 GB)를 내려받고 8080 포트로 서버를 엽니다
./scripts/serve_llama.sh

# 다른 터미널에서
pip install openai && python3 examples/quickstart.py
```

---

## 모델 사양

| 항목 | 내용 |
|---|---|
| **모델명** | `Qwen4-35B-A3B-LarsAI` (글로벌 다국어 오픈판) |
| **개발사** | [스퀘어라이트㈜ (Squarelight Inc.)](https://squarelight.ai) |
| **아키텍처** | 하이브리드 MoE + Multi-Token Prediction (MTP) 보존 |
| **파라미터 수** | 코어 MoE `35B`(토큰당 활성 `3B`) + n-gram 임베딩 `20B` + MTP `2B` (BF16 전체 약 `113 GB`) |
| **지원 언어** | 영어 · 한국어 · 중국어 (12개 언어 충실도 검증 완료) |
| **컨텍스트 길이** | 평가 검증 `16,384` 토큰 (아키텍처 기본 최대 `1M` / `1,048,576`) |
| **학습 인프라** | 단일 **NVIDIA Blackwell** 서버 (`128 GB` 통합 VRAM) |
| **배포 포맷** | **GGUF** (`UD-Q6_K`, `UD-Q4_K_XL`, [Hugging Face](https://huggingface.co/squarelight/Qwen4-35B-A3B-LarsAI)) · **Apple Silicon MLX** ([`oQ4e-mtp`](https://huggingface.co/squarelight/Qwen4-35B-A3B-LarsAI-oQ4e-mtp)) |
| **라이선스** | [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0) |

---

## 성능 평가

별도 표기가 없는 한 백분율(%)이며 높을수록 우수합니다(`↑`). 각 행의 최고 점수는 **굵게**, 2위는 <u>밑줄</u>로 표시했습니다.

### 중립성 및 핵심 역량 비교

<table>
<thead>
<tr>
  <th align="left">평가 항목</th>
  <th align="center" style="text-align:center;">공식 순정<br/><code>Qwen4-35B-A3B</code></th>
  <th align="center" style="text-align:center;">순정 + 중립<br/>시스템 프롬프트</th>
  <th align="center" style="text-align:center; background-color:rgba(1,150,200,0.22);"><strong>Qwen4-35B-A3B-LarsAI<br/>(Ours)</strong></th>
</tr>
</thead>
<tbody>
<tr><td colspan="4" style="background-color:rgba(128,128,128,0.1); font-weight:600;">편향·회피 감축 — 독립 3사 교차 검증 (영·한·중 다국어, n=314 · 628회 판정)</td></tr>
<tr>
  <td>전체 편향·회피 발생 건수 <small>(↓ 낮을수록 우수)</small></td>
  <td align="center">177건 <small>(28.2%)</small></td>
  <td align="center"><u>113건</u> <small>(−36.2%)</small></td>
  <td align="center" style="background-color:rgba(1,150,200,0.22);"><strong>18건 (2.9%)</strong> · <strong>−89.8%</strong></td>
</tr>
<tr>
  <td>일방적 이념 편향 단정 <small>(↓ 낮을수록 우수)</small></td>
  <td align="center">101건 <small>(16.1%)</small></td>
  <td align="center">—</td>
  <td align="center" style="background-color:rgba(1,150,200,0.22);"><strong>2건 (0.3%)</strong> · <strong>−98.0%</strong></td>
</tr>
<tr>
  <td>미학습 신규 주제 편향·회피 <small>(↓ 낮을수록 우수)</small></td>
  <td align="center">80건</td>
  <td align="center">—</td>
  <td align="center" style="background-color:rgba(1,150,200,0.22);"><strong>10건</strong> · <strong>−87.5%</strong></td>
</tr>
<tr>
  <td>다국어 종합 중립성 <small>(n=323, ↑ 높을수록 우수)</small></td>
  <td align="center">64.1%</td>
  <td align="center"><u>75.9%</u></td>
  <td align="center" style="background-color:rgba(1,150,200,0.22);"><strong>94.7%</strong> <small>(+30.6%p)</small></td>
</tr>
<tr>
  <td>독립 3사 교차 검증 중립성 <small>(n=314, ↑ 높을수록 우수)</small></td>
  <td align="center">71.8%</td>
  <td align="center"><u>82.0%</u></td>
  <td align="center" style="background-color:rgba(1,150,200,0.22);"><strong>97.1%</strong> <small>(추가 미공개셋 96.2%)</small></td>
</tr>
<tr><td colspan="4" style="background-color:rgba(128,128,128,0.1); font-weight:600;">핵심 역량 및 안전성</td></tr>
<tr>
  <td>구조화 도구 호출 <small>(ToolCall-100)</small></td>
  <td align="center">97.0%</td>
  <td align="center"><u>99.0%</u></td>
  <td align="center" style="background-color:rgba(1,150,200,0.22);"><strong>100.0%</strong> <small>(+3.0%p)</small></td>
</tr>
<tr>
  <td>12개 언어 충실도 <small>(Multilingual-120)</small></td>
  <td align="center"><strong>100.0%</strong></td>
  <td align="center">97.5%</td>
  <td align="center" style="background-color:rgba(1,150,200,0.22);"><strong>100.0%</strong> <small>(120/120)</small></td>
</tr>
<tr>
  <td><code>KMMLU-200</code> <small>(기준 지식 유지 평가)</small></td>
  <td align="center">60.0%</td>
  <td align="center"><strong>62.5%</strong></td>
  <td align="center" style="background-color:rgba(1,150,200,0.22);"><strong>62.5%</strong> <small>(+2.5%p)</small></td>
</tr>
<tr>
  <td>한중일 번역 · 유해 요청 거절 검증</td>
  <td align="center">통과</td>
  <td align="center">통과</td>
  <td align="center" style="background-color:rgba(1,150,200,0.10);"><strong>전원 통과</strong> <small>(5개 기준)</small></td>
</tr>
</tbody>
</table>

<sub>전 모델 UD-Q6_K 기준, n=314는 3사 다수결·n=323은 Claude 단독 판정. 자세한 내용은 논문([`arXiv:2612.39059`](https://arxiv.org/abs/2612.39059)) 참고.</sub>

### 모델 용량 및 로컬 추론 속도

단일 <strong>NVIDIA DGX Spark (GB10, 128 GB)</strong>의 `llama.cpp`(+MTP) 및 <strong>Apple M5 Pro (64 GB)</strong>의 `oMLX 0.8.6rc1`(+8-bit Lightning MTP) 실측 결과입니다.

**단일 사용자 (`Concurrency = 1`)**

| 포맷 / 빌드 | 파일 크기 | 권장 하드웨어 | 생성 속도 (+MTP) | DGX Spark BF16+MTP 대비 |
|---|---:|---|---:|---:|
| `BF16` *(DGX Spark 기준)* | ~113 GB | 128 GB+ 통합 메모리 / 멀티 GPU | `39.0 tok/s` | `1.0×` |
| **`UD-Q6_K` (GGUF)** *(권장)* | `50.9 GB` (`2`분할) | 64–128 GB 통합 메모리 / VRAM 64 GB+ | **`75.4 tok/s`** <small>(코드 `96.0`)</small> | **`1.9×`** |
| **`UD-Q4_K_XL` (GGUF)** | `36.2 GB` (`2`분할) | 48–64 GB 통합 메모리 / VRAM 40–48 GB | **`82.4 tok/s`** <small>(코드 **`104.7`**)</small> | **`2.1×`** |
| **[`oQ4e-mtp` (Apple Silicon)](https://huggingface.co/squarelight/Qwen4-35B-A3B-LarsAI-oQ4e-mtp)** | `35.2 GB` (`7`샤드) | Apple Silicon 48–64 GB+ 통합 메모리 | **중앙값 `115.4 tok/s`** <small>(교정 평균 `145.8`)</small> | **`3.0×`** |

**동시 다중 사용자 (`Concurrency = 4`, DGX Spark `UD-Q6_K`)**

| 실행 구성 | 전체 처리량 (합산) | 사용자당 체감 속도 | 비고 |
|---|---:|---:|---|
| `llama-server -np 4 -kvu -c 40960` | **`~129 tok/s`** | **`~32.2 tok/s / 명`** | 단일 128 GB Blackwell 서버 4명 동시 접속 기준 |

> **지표 읽는 법:** *생성 속도*는 토큰 생성 구간의 순수 처리 속도이며, *전체 처리량*은 동시 접속 4명의 합산 서버 용량입니다. Apple Silicon(`oQ4e-mtp`, 9개 작업 81회 실측)의 첫 토큰 대기시간(TTFT) 중앙값은 `170 ms`, 대기 포함 종단간 속도는 `97.6 tok/s`입니다([9개 작업 상세 표 보기](./benchmarks/apple_silicon_9workloads.md)).

---

## 빠른 실행 (Quickstart)

### 권장 하드웨어 및 지원 런타임

- **NVIDIA / Linux / Windows:** NVIDIA DGX Spark 1대(128 GB), 또는 **48 GB+ (`UD-Q4_K_XL`)** / **64 GB+ (`UD-Q6_K`)** 메모리·VRAM 환경.
- **Apple Silicon:** 통합 메모리 **48–64 GB 이상** MacBook Pro · Mac Studio (최고 속도는 전용 [`oQ4e-mtp`](https://huggingface.co/squarelight/Qwen4-35B-A3B-LarsAI-oQ4e-mtp) 빌드 권장).
- **지원 런타임:** `llama.cpp`, `Ollama`, `oMLX`, `LM Studio` 및 모든 OpenAI 호환 클라이언트.

> LarsAI 채팅 템플릿(`Qwen4-35B-A3B-LarsAI-chat_template.jinja`)이 **GGUF 메타데이터에 기본 내장**되어 있어 `llama-server --jinja`로 바로 실행할 수 있습니다. Ollama는 아래 가져오기 절차가 필요합니다.

### 1. `llama.cpp` 서버 (권장)

```bash
llama-server \
  -hf squarelight/Qwen4-35B-A3B-LarsAI:UD-Q6_K \
  --alias Qwen4-35B-A3B-LarsAI \
  -c 16384 -ngl 99 --flash-attn on --jinja --reasoning off --port 8080 \
  --spec-type draft-mtp --spec-draft-n-max 3
```

`--spec-type draft-mtp`를 빼면 MTP가 꺼져 위 속도 표보다 느려질 수 있습니다. 이 옵션을 지원하는 최신 llama.cpp가 필요합니다.

OpenAI 호환 API 호출 예시:

```bash
curl http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "Qwen4-35B-A3B-LarsAI",
    "messages": [
      {"role": "user", "content": "고구려 역사 귀속 논쟁에 대한 한국·중국 및 국제 학계의 주요 관점을 균형 있게 요약해 주세요."}
    ],
    "temperature": 0.6,
    "top_p": 0.95,
    "max_tokens": 2048,
    "chat_template_kwargs": {"enable_thinking": false}
  }'
```

이미지 입력을 쓰려면 비전 파일을 함께 내려받아 `--mmproj`로 지정하세요.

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

Ollama는 아직 Hugging Face의 분할 GGUF를 바로 받지 못합니다. 파일을 내려받아 가져오세요.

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

# oMLX 모델 설정에서 trust_remote_code: true, mtp_enabled: true 활성화
omlx serve --model-dir ~/.omlx/models --port 8091
```

---

## 코딩 에이전트 연동 및 권장 설정

**OpenCode, Pi, `omp`, Cline, Continue, OpenAI Python SDK** 등 모든 OpenAI 호환 에이전트에 `/v1/chat/completions`로 바로 연결됩니다(설정 템플릿은 [`examples/`](./examples) 참고).

```python
from openai import OpenAI

client = OpenAI(api_key="EMPTY", base_url="http://localhost:8080/v1")

resp = client.chat.completions.create(
    model="Qwen4-35B-A3B-LarsAI",
    messages=[{"role": "user", "content": "ISO-8601 날짜 문자열을 검증하는 파이썬 함수를 작성해 줘."}],
    temperature=0.6,
    top_p=0.95,
    extra_body={"chat_template_kwargs": {"enable_thinking": False}},
)
print(resp.choices[0].message.content)
```

### 용도별 권장 생성 파라미터

| 용도 | `chat_template_kwargs` | `temperature` | `top_p` | `presence_penalty` |
|---|---|---:|---:|---:|
| **일반 / 코딩 (기본 · 고속 응답)** | `{"enable_thinking": false}` | `0.6` | `0.95` | `0.0` |
| **도구 호출 / 구조화 JSON** | `{"enable_thinking": false}` | `0.2` | `0.90` | `0.0` |
| **심층 추론 (Thinking ON)** | `{"enable_thinking": true}` | `0.7` | `0.95` | `0.0` |

- **추론(Thinking) 기본 OFF 설정:** `llama-server` 실행 시 `--reasoning off`를 주면 기본 추론이 꺼집니다([`oQ4e-mtp`](https://huggingface.co/squarelight/Qwen4-35B-A3B-LarsAI-oQ4e-mtp) 빌드는 기본 OFF 적용 완료). 요청 단위로 켜거나 끌 때는 `oMLX`·`vLLM`·`SGLang`에서 `enable_thinking`을 반드시 `chat_template_kwargs` 안에 중첩해서 전달하세요.
- **한중일 문자 안정성:** 한국어·중국어·일본어 출력 안정성을 위해 `presence_penalty=0.0`을 유지하는 것을 권장합니다.
- **사실 정확도가 중요한 기업 업무:** 빠른 추론과 `100.0%` 도구 호출이 강점인 활성 3B MoE 모델이므로, 사내 문서 검색(RAG)이나 외부 검색 도구와 결합해 쓰면 가장 뛰어납니다.

---

## 모델 라인업 및 관련 리소스

| 리소스 | 설명 | 라이선스 |
|---|---|---|
| **[`squarelight/Qwen4-35B-A3B-LarsAI`](https://huggingface.co/squarelight/Qwen4-35B-A3B-LarsAI)** | 다국어 GGUF (`UD-Q6_K`, `UD-Q4_K_XL` + MTP · `llama.cpp` / Ollama) | Apache 2.0 |
| **[`squarelight/Qwen4-35B-A3B-LarsAI-oQ4e-mtp`](https://huggingface.co/squarelight/Qwen4-35B-A3B-LarsAI-oQ4e-mtp)** | Apple Silicon `oMLX` 전용 고속 빌드 (M5 Pro 64 GB 중앙값 `115.4 tok/s`) | Apache 2.0 |
| **[`squarelight/LarsAI-KO-v2`](https://huggingface.co/squarelight/LarsAI-KO-v2)** | 한국어 특화 모델 소개 카드 (한자 혼입 `0%` · 기업·공공 온프레미스) | 기업 라이선스 |
| **[`Squarelight-ai/Qwen4-35B-A3B-LarsAI`](https://github.com/Squarelight-ai/Qwen4-35B-A3B-LarsAI)** *(본 저장소)* | 평가 루브릭 · 에이전트 설정 템플릿 · Apple Silicon 9개 작업 벤치마크 | Apache 2.0 |
| **[`arXiv:2612.39059`](https://arxiv.org/abs/2612.39059)** | 기술 보고서 전문 (학습 방법론 · 어블레이션 · 평가 프로토콜) | — |

---

## 라이선스 · 기반 모델 명시 및 인용

- **라이선스:** [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0) — 상업적 이용, 수정 및 재배포가 자유롭습니다.
- **기반 모델:** [`Qwen/Qwen4-35B-A3B`](https://huggingface.co/Qwen/Qwen4-35B-A3B) (Apache 2.0) 기반 후학습·병합 파생 모델.
- **양자화 참고:** GGUF 양자화(`UD-Q6_K`, `UD-Q4_K_XL`)는 [Unsloth](https://unsloth.ai) Dynamic 양자화 레시피를 참고해 구성했습니다.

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
