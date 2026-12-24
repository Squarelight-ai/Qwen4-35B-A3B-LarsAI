# Apple Silicon 9-Workload Throughput Benchmark (`Qwen4-35B-A3B-LarsAI-oQ4e-mtp`)

Measured on **Apple M5 Pro (64 GB Unified Memory)** with **`oMLX 0.8.6rc1`** (resident load, 8-bit Lightning MTP enabled, `thinking=False`, cache & memory guard off, single-stream, `temperature=0.7 / top_p=0.8 / top_k=20`, max `512` tokens).

- **Protocol:** 9 distinct workloads × 3 prompts × 3 shuffled runs = **81 equal-weight requests** (after 1 warmup).
- **Overall Server Decode Speed:** **`115.4 tok/s` median** · **`111.4 tok/s` arithmetic mean** (`3.0×` vs. `BF16`+MTP on a DGX Spark, `39.0 tok/s`).
- **Latency & End-to-End:** Median TTFT **`170 ms`** · aggregate throughput including TTFT **`97.6 tok/s`** (`20/81` runs reached the 512-token cap; tool calls measured through argument generation).

| Workload | Mean (tok/s) | Median (tok/s) |
|---|---:|---:|
| Korean proofreading | **145.8** | **136.1** |
| JSON extraction | **133.7** | **137.0** |
| Code edits (`diff`) | **121.6** | **123.4** |
| Tool call generation | **120.1** | **118.2** |
| Python generation | **117.9** | **118.1** |
| Korean summarization | 96.7 | 97.2 |
| English analysis | 94.1 | 93.9 |
| English-to-Korean translation | 90.0 | 92.4 |
| Korean long-form writing | 82.2 | 81.5 |
| **Overall (81 requests)** | **111.4** | **115.4** |

## Quantization Build Spec (`oQ4e-mtp`)
- **Base Weights:** Merged `Qwen4-35B-A3B-LarsAI` BF16 (same merged weights as GGUF `UD-Q6_K` / `UD-Q4_K_XL`).
- **Calibration:** 1,024-sample `imatrix` (`99.96%` MoE expert coverage) + 40-layer sensitivity allocation (`4.79 bpw`, `625` precision boosts).
- **Code Refinement:** 722 tensors refined via `oQe` Hessian optimization (`−9.1%` Hessian quantization error, `0` skipped layers).
- **Speculative Decoding:** 8-bit Lightning MTP head preserved (`~35.2 GB` on disk / `~33.2 GB` loaded footprint).
