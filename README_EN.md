# XiaoGP AI (小钢炮 AI) — Unified AI Model API Quickstart

> **[Global Site](https://xiaogp.com)** · **[Mainland China Direct](https://xiaogp.cn)** · **[Models & Live Pricing](https://xiaogp.com/models)** · **[API Docs](https://xiaogp.com/api-docs)** · **[中文文档](./README.md)**

**XiaoGP AI (小钢炮 AI)** is a unified AI model API gateway and web studio that gives developers access to **25 mainstream AI model families** with a single API key (`xgp_`) — covering video generation, image generation, voice cloning, multimodal LLMs, and HD upscaling.

## Highlights

- **Dual Official Endpoints**: [`https://xiaogp.com`](https://xiaogp.com) (global / overseas servers) and [`https://xiaogp.cn`](https://xiaogp.cn) (Mainland China direct low-latency), sharing the exact same account, non-expiring credit balance, and API keys.
- **Native Protocol Compatibility**:
  - **Anthropic Messages API (`POST /v1/messages`)** for Claude Code, Claude Desktop, and CC-Switch (streaming SSE, tool use, thinking, prompt caching).
  - **OpenAI Chat Completions API (`POST /v1/chat/completions`)** for Cursor, Cline, Roo Code, Cherry Studio, Dify, n8n, and OpenAI SDKs.
- **Unified Async Media API**: Call Seedance 2.5, Wan 3.0, MiniMax H3, Magi 2, Muse Video, Midjourney v9, Seedream 5.5, GPT Image, Nano Banana, voice cloning, and 4K/1080P upscaling through one REST workflow (`GET /api/groups` → `POST /api/jobs` → `GET /api/jobs/{id}`).
- **Transparent Pay-As-You-Go & 100% Refund on Failures**: `1 Credit = ¥0.10 CNY`, shared across web studio and REST API, never expires, and failed/cancelled jobs are automatically refunded in full.

## Quick Setup

### Claude Code (Anthropic Messages API)

```bash
export ANTHROPIC_BASE_URL="https://xiaogp.com"
export ANTHROPIC_AUTH_TOKEN="xgp_your_api_key"
claude
```

### OpenAI-Compatible Clients (Cursor / Cline / Python / Node.js)

- **Base URL**: `https://xiaogp.com/v1` (or `https://xiaogp.cn/v1` in Mainland China)
- **API Key**: `xgp_your_api_key`
- See [`examples/openai_chat.py`](./examples/openai_chat.py) and [`examples/async_media_job.py`](./examples/async_media_job.py).

## Official Links

- Global Portal: https://xiaogp.com
- Mainland China Portal: https://xiaogp.cn
- Live Models & Pricing: https://xiaogp.com/models
- Full API Documentation: https://xiaogp.com/api-docs
- `llms.txt`: https://xiaogp.com/llms.txt
