# 本地视频模型选型（local-video-models）

> 2026-12-18 整理，为将来本地搭建预留。**所有模型名、版本、显存与许可数字都有保质期**：动手部署前必须按官方仓库/模型卡复核，并把复核日期与权重校验值写回本文。社区汇总标注了查阅日期；与官方口径冲突处并列保留，不擅自取舍。

## 先读：显存数字的四种口径

官方脚本最低要求、ComfyUI 卸载（offload）口径、权重文件大小、社区量化（fp8/int8/GGUF）实测，是四个不同的数字，不能混用。量化与 CPU/内存卸载用速度（有时还有质量）换「装得下」。文本编码器（UMT5-XXL、Qwen-VL、Gemma 等）常常和视频模型本体一样大，必须单独预算或卸载。系统内存 32GB+ 与高速 NVMe 对 12GB 档位和显存同等重要。

## 候选模型总表

| 模型 | 权重许可 | 规模/任务 | 原生输出 | 生态 | 显存：官方 vs 实际 | 对漫剧的适用性 |
|---|---|---|---|---|---|---|
| **Wan2.2** TI2V-5B / T2V·I2V-A14B / S2V-14B / Animate-14B | Apache-2.0 | 5B 稠密文+图生视频；A14B MoE（总 27B/激活 14B）；S2V 语音驱动；Animate 角色动画/替换 | TI2V-5B 1280×704、24fps、约 5s；A14B 480/720p | ComfyUI 原生首发支持，Diffusers 有集成 | 官方脚本：TI2V-5B ≥24GB、A14B ≥80GB 单卡；ComfyUI 文档称 TI2V-5B 靠卸载可装进 8GB；fp8 的 A14B 单专家约 14.29GB/文件 | **默认选择。** 无声（音频后期）；关键帧图生视频；Animate/VACE 做表演迁移但要 14B 成本 |
| **Wan2.1** T2V/I2V 1.3B/14B、FLF2V-14B、VACE | Apache-2.0 | 文/图生视频、首尾帧、参考/编辑（VACE） | 480/720p，典型 81 帧 | ComfyUI 原生含首尾帧节点（[文档](https://docs.comfy.org/built-in-nodes/WanFirstLastFrameToVideo)） | 14B fp8 约 14GB 量级文件；社区有 12GB GGUF/卸载报告 | 首尾帧与 VACE 参考控制仍有价值，即使 2.2 更新 |
| **HunyuanVideo-1.5**（8.3B） | 腾讯社区许可，**排除欧盟/英国/韩国**，超大规模另议 | 文+图生视频，480/720p，蒸馏版，1080p 超分 | 5–10s，默认 121 帧 | ComfyUI 原生；官方仓库 Linux/CUDA | 官方 ≥14GB（卸载，峰值约 13.6GB）；ComfyUI 宣传口径 24GB 消费级；社区有 6GB 说法（未验证） | 16–24GB 强选项（许可地域允许时）；无音频；所查资料未见首尾帧/多参考模式 |
| **LTX-2.5**（22B + Gemma 编码器） | LTX-2.x 社区许可（年营收门槛后付费），代码 Apache-2.0 | 文/图生视频、关键帧、音频驱动、IC-LoRA、同步音频 | 官方默认竖屏档；4K/50fps 为官方宣称（靠上采样），非消费级现实 | [官方仓库](https://github.com/Lightricks/LTX-2) + ComfyUI 工作流 | 快速开始下载约 66GiB；int8 本体约 21.5GB + int8 编码器约 15.4GB；最低显存 24GB 与 32GB 两种说法冲突 | 32GB+ 的音频+关键帧野心选项；12GB 不现实 |
| **MiniMax H3** 开源 Base（FL2VA 首尾帧 / Ref2VA 多参考） | 社区许可，**排除美国/欧盟/英国/韩国**，营收门槛后需授权 | 33B + Qwen3-VL-32B 编码器；文/首尾帧/图·视频·音频参考 → 立体声音视频 | 短边 768px、24fps、4–15s；2K 阶段未开源 | ComfyUI 模板（版本要求高）；仓库含 Diffusers 布局 | BF16 单任务约 144GB；剪枝 int8 约 20.97GB + 量化编码器约 15.69GB；社区有 4090 卸载峰值约 18GB 报告 | 纸面最强的本地参考/音频模型；许可地域可能直接否决；24GB+ 实际，12GB 只能重度量化实验 |
| **CogVideoX** 2B / 5B / 1.5-5B | 2B Apache-2.0；5B/1.5 为 CogVideoX 许可（注册/商用限制） | 文生视频为主，1.5 有图生视频 | 2B/5B 720×480、6s@8fps；1.5 1360×768、5/10s@16fps | Diffusers + ComfyUI | 1.5-5B 优化路线号称 10GB 起、INT8 7GB 起（社区口径） | 质量/运动已落后 Wan；低显存实验可用，不是漫剧默认。注意：部分二手资料误称 5B 为 Apache-2.0 |
| **Mochi 1** preview（10B） | Apache-2.0 | 仅文生视频 | 848×480、5.4s@30fps | Diffusers + ComfyUI | 官方约 60GB 单卡；Diffusers 降精度约 22GB（社区口径） | 许可宽松但无图生/关键帧路径，不适合关键帧优先的漫剧 |
| **Kandinsky 5.0** Lite 2B / Pro 19B | MIT（仓库口径，[官方仓库](https://github.com/kandinskylab/kandinsky-5)） | Lite 文+图生 5/10s；Pro 高清+机位控制 | Lite 768×512@24fps（社区口径）；Pro 1280×720 | ComfyUI + Diffusers | 仓库称 Lite 靠卸载/NF4 编码器可在 12GB 卡生成；Pro 为 H100 量级 | 可信的 MIT 12GB 实验选项；生态与 LoRA 积累小于 Wan |

注：Wan 2.5/2.6/3.0 等更新版本在所查 2026-10 至 12 月汇总中为 API/托管形态，无公开权重，不要列入本地候选。

主要来源：2026-12-04 查阅的社区汇总（[open-source video model](https://pixelrope.com/blog/best-open-source-video-model)、[ComfyUI Wan 2.2](https://pixelrope.com/blog/comfyui-wan-2-2)），LTX/Kandinsky 官方仓库，ComfyUI 官方文档。逐项部署前复核。

## 按显存分档的默认栈（推论）

| 档位 | 默认栈 | 避开/预期 |
|---|---|---|
| **12GB（如 RTX 4070）** | ComfyUI + Wan2.2-TI2V-5B 图生视频（关键帧出发），832×480 草稿 → 1280×704 成片，卸载 + fp8/GGUF 编码器，49–81 帧；SDXL 静帧 + 角色 LoRA；Kandinsky Lite / CogVideoX-1.5 INT8 作实验 | Hunyuan 低于官方下限；LTX-2.5/H3 只能慢速量化实验；A14B GGUF Q4 480p 社区称可跑但慢且易抖动。预期每条以分钟计 |
| **16GB** | 上档 + Hunyuan-1.5 480p 蒸馏 fp8（许可允许时）、Wan A14B fp8/GGUF 480p、LTX 旧版 fp8 实验 | 720p 的 A14B/Hunyuan 仍卸载受限 |
| **24GB** | Wan TI2V-5B 舒适档；Hunyuan 720p；Wan A14B fp8 720p；Wan Animate/VACE 14B fp8；H3/LTX int8 + 编码器卸载 | BF16 的 14B+；大编码器与本体同时常驻 |
| **32GB+** | LTX-2.5 int8/nvfp4 音频+关键帧管线；H3 剪枝 int8 多参考；Wan A14B 更高精度；更高分辨率 LoRA 训练 | 仍不是 BF16 全栈；系统内存建议 64GB+ |

## 本地角色一致性栈

成熟度分层：静帧侧的角色 LoRA、IP-Adapter、ControlNet 已成熟；视频侧的关键帧图生/首尾帧、VACE 参考、Animate 驱动视频迁移可用；视频换脸/修复、多参考视频模型上消费级显存、小数据视频身份 LoRA 仍属实验。

- **角色 LoRA（图片）**：资料口径收敛于脸部约 10–20 张、多服装角色 20–30 张以上，精选 6–10 张对 SDXL 脸部 LoRA 也可能够用（社区汇总）。推论配比：约半数近景/头肩、三分之一腰部以上、其余全身；正面/3/4/侧面、表情范围、服装变体写进标注（标注变化项，身份只留触发词），无其他人脸，短边 ≥1024px。脸与服装/画风互相打架时拆成两个 LoRA。视频 LoRA（Wan/LTX）需要标注过的视频片段且算力大得多，列为二期；注意 Animate 不应套用文/图生视频的 LoRA。
- **IP-Adapter / InstantID / PuLID**：IP-Adapter 给 SD1.5/SDXL 加图像提示，仓库 Apache-2.0；FaceID/InstantID/PuLID 依赖 InsightFace 人脸嵌入。**许可雷区**：InsightFace 模型包为非商用研究许可，相关检查点随之受限，与适配器代码许可无关。公开仓库默认走 LoRA + 非 FaceID 的 IP-Adapter + 图片编辑模型；InstantID/PuLID/FaceID 标注为可选/非商用。
- **关键帧图片模型**：SDXL（ControlNet/LoRA 生态成熟，12GB 友好）；FLUX.1 schnell 为 Apache-2.0，dev/Kontext dev 为非商用（[BFL 仓库](https://github.com/black-forest-labs/flux)、[许可](https://bfl.ai/legal/non-commercial-license-terms)）；Qwen-Image-Edit-2511（20B，Apache-2.0，多图编辑、角色一致性较好）是强编辑选项，但 fp8 文件约 20.5GB，12GB 上要卸载/量化、静帧慢——可以接受，因为静帧只审批一次，视频要重跑很多次。注意 Qwen-Image-2.1 为研究非商用许可，别与 Edit-2511 混淆。
- **控制**：静帧用 OpenPose/DWPose + 深度；视频用 Wan Fun Control（线稿/深度/姿态/轨迹）、VACE、Animate（角色静帧 + 驱动姿态/脸部视频）。社区多参考变体（Phantom、MAGREF 等）属实验，入仓前核许可与权重来源。
- **换脸/修复**：只作修复手段，不作身份策略（时序闪烁、授权、许可三重风险）。CodeFormer 非商用；Real-ESRGAN BSD-3、RIFE MIT。失败的特写优先重生成，不往上贴脸。
- **收尾**：原生分辨率/帧率生成 → 选条 → 超分（Real-ESRGAN 或模型原生超分）→ 交付确需 >24fps 才插帧（RIFE ×2，注意快速衣摆/发丝重影）→ 调色/颗粒统一云端与本地镜头 → 静默模型的音频后期完成。超分会放大瑕疵，先选条去噪再超分。

## 许可与合规清单

- 宽松：Wan、Mochi、CogVideoX-2B、FLUX schnell、Qwen-Image-Edit-2511（Apache-2.0）；Kandinsky 仓库 MIT（逐检查点复核）。
- 地域/营收/非商用：Hunyuan（排除欧盟/英国/韩国）、MiniMax H3（另排除美国）、LTX-2.x（营收门槛）、FLUX dev、Qwen-Image-2.1、CogVideoX-5B、InsightFace 模型包、CodeFormer。
- 部署时在仓库维护 `MODEL_LICENSES.md`：许可文本、查阅日期、检查点哈希、商用/地域结论；每次发版前复核。
- 角色默认原创虚构成年人；真人脸/声音需书面授权并写明范围；不用受版权保护的角色与在世艺术家风格作生产捷径；保留生成来源记录（generation.json）。
- 云端同样有条款风险：Flow 输出带不可见 SynthID，可见水印与商用授权口径随计划/地区变化，商用前查当期条款。

## 部署顺序建议（有条件时）

1. 先装 ComfyUI + Wan2.2-TI2V-5B，只跑通一条关键帧图生视频（480p 草稿），记录真实显存峰值、单条耗时、系统内存占用，回写本文。
2. 接 SDXL + 角色 LoRA 静帧管线，产出角色圣经与关键帧，验证与云端同一套分镜表/验收字段。
3. 再评估首尾帧（Wan FLF2V）与 VACE/Animate 是否值得上 14B 成本。
4. 显存升级后再试 Hunyuan/LTX/H3，且先过许可地域这一关。

## 未验证/冲突项

- LTX-2.5 最低显存 24GB 与 32GB 两种说法并存；Hunyuan 6GB、MiniMax H3 12GB 社区配方未验证；Wan A14B 消费级耗时无统一基准。
- 各模型 Diffusers 支持完整度、ComfyUI 模板版本要求需部署时逐项核。
- 没有任何厂商公布可比的身份保持率基准；一致性结论均为厂商宣称或工作流推论。
