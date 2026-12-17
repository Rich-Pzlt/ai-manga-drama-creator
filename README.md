# ai-manga-drama-creator

AI 漫剧创作工具包：从剧本到成片的流水线——剧本拆分、分镜提示词、镜头生成、配音、合成。

> A toolkit for creating AI manga/anime drama videos: script → storyboard prompts → shot generation → voiceover → assembly.

## 当前状态

**模板库 + 分镜组装 + M2 接口骨架 + 生产工艺文档已落地，默认横屏 16:9。** 先沉淀可复用的镜头提示词资产，再用组装工具批量产出分镜提示词；M2 已把 provider 无关的生成流水线形状定死，真实后端（云端 API 或本地模型）待选型后接入：

- [prompts/](prompts/README.md)：17 个镜头提示词模板（电影感剧情 7、古风 4、转场/动作/建立 6），中英双语、带变量与负面约束，含结构化 [templates.json](prompts/templates.json) 供程序调用。
- [prompts/shot-language.md](prompts/shot-language.md)：通用镜头语言骨架——提示词结构公式、时序分段、运镜词表、角色一致性、负面约束与音频写法。
- [prompts/prompt-craft.md](prompts/prompt-craft.md)：提示词工艺规范——七段式骨架、角色一致性锁定、逐秒分镜、运镜避坑 5 条与提交前清单（2026-12-15 同步自 video_prompt_craft 技能）。
- [src/assemble.py](src/assemble.py)：分镜组装工具，读分镜 JSON + templates.json，批量组装中英提示词与负面约束；缺变量逐镜头报错，不产半成品。
- [src/generate.py](src/generate.py)：M2 镜头生成接口骨架（不花钱版）。画幅钉死 16:9、必须带角色参考图、720p 成本估算、预算封顶护栏（含重跑）、失败只重跑单镜、每镜五项验收位；含 Mock 干跑与 Vidu / Seedance 两个待接真实提交的 provider 占位，Key 只从环境变量读。
- [examples/](examples/storyboard.example.json)：示例分镜《入宗门》三镜头与组装成品。
- [docs/face-and-coverage.md](docs/face-and-coverage.md)：人脸出场与镜头覆盖——背影是标点不是覆盖、景别推进、角色圣经资产分工、失败模式对策（2026-12-18 资料整理 + Flow 实测）。
- [docs/keyframe-first-workflow.md](docs/keyframe-first-workflow.md)：关键帧优先流水线——静帧锁构图与身份、视频模型只管运动，含分镜表字段、G0–G5 门禁、验收与重跑策略。
- [docs/local-video-models.md](docs/local-video-models.md)：本地视频模型选型——Wan/Hunyuan/LTX/MiniMax H3 等候选、12/16/24/32GB 显存分档、一致性栈与许可雷区，为将来本地搭建预留（数字有保质期，部署前复核）。
- [docs/ru-zongmen-face-reveal-plan.md](docs/ru-zongmen-face-reveal-plan.md)：《入宗门》露脸版四镜头方案（保留尺度、第二镜露脸）。
- 角色参考图：青衣少年三视图已生成并实测锁定有效，暂存本地待入仓（规划路径 `assets/characters/`）；v1→v2 与 Flow 版实测结论见 prompt-craft 实测记录。

模板的镜头模式改写自开源提示词库 [museaigen/awesome-muse-prompts](https://github.com/museaigen/awesome-muse-prompts)（MIT），已抽象化为带变量的通用模板，未复制原文与素材，详见 [prompts/README.md](prompts/README.md) 的致谢与版权说明。

## 目录

```text
prompts/            镜头提示词模板库（Markdown + templates.json）
  README.md         模板库说明：用法、变量约定、分类索引、版权说明
  shot-language.md  通用镜头语言骨架
  prompt-craft.md   提示词工艺规范（七段式/一致性锁定/运镜避坑）
  cinematic.md      电影感剧情模板
  ancient-chinese.md  古风模板
  transitions-action.md  转场 / 动作 / 场景建立模板
  templates.json    结构化模板数据
docs/               生产工艺文档（人脸覆盖 / 关键帧优先 / 本地模型选型 / 露脸版分镜）
src/                流水线代码（assemble.py 分镜组装 + generate.py M2 接口骨架）
examples/           示例分镜与组装成品
tests/              单元测试
outputs/            生成素材（不进仓库，见 .gitignore）
```

## 快速开始

```bash
# 用示例分镜组装横屏提示词（默认 16:9）
python3 src/assemble.py examples/storyboard.example.json -o prompts.md

# 需要竖屏时覆盖画幅，正文内嵌画幅会同步改写
python3 src/assemble.py examples/storyboard.example.json --ratio 9:16 -o prompts-vertical.md

# 跑测试
python3 -m unittest discover -s tests
```

分镜格式：`{"title": "...", "shots": [{"template": "<模板 id>", "vars": {...}}]}`，变量定义见各模板文档与 templates.json。

## 路线图

按 MVP 分段推进，每段可独立验收：

1. **M0 模板库（已完成）**：17 个模板 + 镜头语言骨架，能手工填变量生成单镜。
2. **M1 分镜组装（已完成）**：`src/assemble.py` 读 templates.json，按分镜表（模板 id + 变量）批量组装中英提示词与负面约束，默认横屏 16:9，缺变量逐镜头报错。
3. **M2 镜头生成（接口骨架已完成，真实后端待选型）**：`src/generate.py` 已定死参考图提交、预算护栏、单镜重试与五项验收；后端二选一或并行——云端 provider（安全录入 Key 后实现对应 `submit`）或本地模型（选型与显存分档见 docs/local-video-models.md，默认 Wan2.2-TI2V-5B 关键帧图生视频）。生产方式已定为关键帧优先 + 露脸覆盖，见 docs/。
4. **M3 配音与字幕**：对白/旁白合成，字幕后期叠加（生成画面保持无文字）。
5. **M4 合成成片**：按分镜顺序拼接、卡点剪辑、配乐与环境声分轨，导出成片。

## 许可

MIT，见 [LICENSE](LICENSE)。模板库致谢与版权说明见 [prompts/README.md](prompts/README.md)。
