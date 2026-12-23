# 小钢炮 AI（XiaoGP AI）API 接入指南与示例

> **[官网（国内直连）](https://xiaogp.cn)** · **[Global Endpoint（海外加速）](https://xiaogp.com)** · **[模型广场与实时价格](https://xiaogp.cn/models)** · **[完整 API 文档](https://xiaogp.cn/api-docs)** · **[English README](./README_EN.md)**

**小钢炮 AI（小钢炮 / XiaoGP AI）** 是一站式 AI 模型聚合 API 中转站与在线工作台，一个 API Key（`xgp_`）即可统一调用 **25 个主流 AI 模型系列**，覆盖视频生成、图像生成、声音克隆、多模态对话大模型（LLM）与 4K/1080P 高清放大。

---

## 核心特性

- **双节点官方入口**：中国大陆直连低延迟节点 [`https://xiaogp.cn`](https://xiaogp.cn) + 海外加速节点 [`https://xiaogp.com`](https://xiaogp.com)，共用同一账户余额与 API Key。
- **原生兼容主流协议**：
  - Anthropic Messages 协议（`POST /v1/messages`），直接支持 **Claude Code / Claude Desktop / CC-Switch**（支持流式 SSE、Tool Use、Thinking、Prompt Caching）。
  - OpenAI Chat Completions 协议（`POST /v1/chat/completions`），直接支持 **Cursor / Cline / Roo Code / Cherry Studio / Dify / n8n / OpenAI SDK**。
- **多模态统一 REST API**：一套 `GET /api/groups` → `POST /api/jobs` → `GET /api/jobs/{id}` 流程即可调用视频、图像、声音克隆与高清放大模型。
- **透明按量计费、失败 ¥0 扣费**：统一积分制（`1 积分 = ¥0.10`），网页工作台与 API 共用余额、积分永不过期；生成失败或取消的任务系统自动 100% 退回积分。

---

## 支持的模型系列（25 个主流系列）

> 实时可用规格、`group_id` 与最新单价请以 [小钢炮模型广场](https://xiaogp.cn/models) 或接口 `GET /api/groups` 返回为准。

| 能力类别 | 代表模型系列 | 典型场景 |
| --- | --- | --- |
| **视频生成** | [Seedance 2.5](https://xiaogp.cn/models/seedance-2-5) / 2.5 Flash / 2.0、[Wan 3.0](https://xiaogp.cn/models/wan-3-0)、[MiniMax H3](https://xiaogp.cn/models/minimax-h3)、[Magi 2](https://xiaogp.cn/models/magi-2)、[HappyWan](https://xiaogp.cn/models/happywan)、[Muse Video](https://xiaogp.cn/models/muse-video)、[Omni Flash](https://xiaogp.cn/models/omni-flash) | 文生视频、图生视频、首尾帧/多图参考、动作复刻、原生音画同步 |
| **图像生成** | [Midjourney v9](https://xiaogp.cn/models/midjourney-v9)、[Seedream 5.5](https://xiaogp.cn/models/seedream-5-5)、[GPT Image](https://xiaogp.cn/models/gpt-image)、[Nano Banana](https://xiaogp.cn/models/nano-banana)、[Grok Imagine Image](https://xiaogp.cn/models/grok-imagine-image)、[Qwen Image](https://xiaogp.cn/models/qwen-image)、[Wan 2.7 Image](https://xiaogp.cn/models/wan-2-7-image) | 电商主图、多图融合、中文海报排版、多比例批量出图 |
| **多模态 LLM** | [Claude](https://xiaogp.cn/models/claude)（Opus / Sonnet）、[GPT](https://xiaogp.cn/models/gpt)（GPT 6.3 Astra 等）、[Gemini](https://xiaogp.cn/models/gemini)（3.8 Flash / 3 Flash） | 代码开发、长上下文分析、视觉理解、结构化 JSON、视频脚本拆解 |
| **声音克隆** | [按声合成](https://xiaogp.cn/models/voice-clone) | 参考人声克隆音色、短视频与广告配音 |
| **高清放大** | [图像 4K 放大](https://xiaogp.cn/models/image-upscale-4k)、[视频 1080P](https://xiaogp.cn/models/video-upscale-1080p) / [720P 放大](https://xiaogp.cn/models/video-upscale-720p) | 成片画质增强、高清交付 |

---

## 快速接入

先在 [小钢炮个人中心 › API 令牌](https://xiaogp.cn/account/keys) 创建以 `xgp_` 开头的 API Key。

### 1. 接入 Claude Code（Anthropic 协议）

Base URL 填 `https://xiaogp.cn`（**末尾不要加 `/v1`**；海外服务器可用 `https://xiaogp.com`）：

```bash
export ANTHROPIC_BASE_URL="https://xiaogp.cn"
export ANTHROPIC_AUTH_TOKEN="xgp_你的令牌"
claude
```

### 2. 接入 Cursor / Cline / Cherry Studio / Dify / n8n（OpenAI 协议）

- **Base URL**：`https://xiaogp.cn/v1`（海外：`https://xiaogp.com/v1`）
- **API Key**：`xgp_你的令牌`
- **查询可用模型**：`GET https://xiaogp.cn/v1/models`

Python OpenAI SDK 示例见 [`examples/openai_chat.py`](./examples/openai_chat.py)。

### 3. 调用视频 / 图像异步生成接口（Seedance 2.5、Wan 3.0、Midjourney v9 等）

完整 4 步流程（查询分组 → 上传/导入素材 → 提交任务 → 轮询结果）见 [`examples/async_media_job.py`](./examples/async_media_job.py)。

### 4. 一句话让 AI 编程助手自动完成对接

把下面这段提示词直接发给 **Claude Code、Cursor、Codex、Antigravity 或扣子 Coze**：

```text
请阅读小钢炮接入文档 https://xiaogp.cn/api-docs 。视频、图像、声音、对话与高清放大都使用现有 REST API，模型分组 ID 与实时价格以 https://xiaogp.cn/models 和 GET /api/groups 的返回为准，不要自行编造模型 ID 或固定价格。
```

---

## 常见问题（FAQ）

**Q：小钢炮 AI 中转站怎么计费？生成失败会扣费吗？**  
采用统一积分制（`1 积分 = ¥0.10`），网页工作台与 API 共用余额，充值积分永不过期。提交任务时按规则预扣，若生成失败或取消系统自动全额退回（失败任务 ¥0 扣费）。

**Q：`xiaogp.cn` 和 `xiaogp.com` 有什么区别？**  
`https://xiaogp.cn` 为中国大陆直连低延迟节点，`https://xiaogp.com` 为海外加速节点，两端均为小钢炮官方入口，共用同一账户、余额与 API Key。

**Q：生成的图片和视频结果会保存多久？**  
建议在任务完成后 14 天内及时下载保存至自有对象存储或本地。

---

## 官方资源

- 官网（国内直连）：https://xiaogp.cn
- 官网（海外加速）：https://xiaogp.com
- 模型列表与实时价格：https://xiaogp.cn/models
- 完整 API 文档：https://xiaogp.cn/api-docs
- 机器可读文档（llms.txt）：https://xiaogp.cn/llms.txt
