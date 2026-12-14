# ai-manga-drama-creator

AI 漫剧创作工具包：从剧本到成片的流水线——剧本拆分、分镜提示词、镜头生成、配音、合成。

> A toolkit for creating AI manga/anime drama videos: script → storyboard prompts → shot generation → voiceover → assembly.

## 当前状态

**模板库先行。** 代码尚未开工，先沉淀可复用的镜头提示词资产：

- [prompts/](prompts/README.md)：17 个镜头提示词模板（电影感剧情 7、古风 4、转场/动作/建立 6），中英双语、带变量与负面约束，含结构化 [templates.json](prompts/templates.json) 供程序调用。
- [prompts/shot-language.md](prompts/shot-language.md)：通用镜头语言骨架——提示词结构公式、时序分段、运镜词表、角色一致性、负面约束与音频写法。

模板的镜头模式改写自开源提示词库 [museaigen/awesome-muse-prompts](https://github.com/museaigen/awesome-muse-prompts)（MIT），已抽象化为带变量的通用模板，未复制原文与素材，详见 [prompts/README.md](prompts/README.md) 的致谢与版权说明。

## 目录

```text
prompts/            镜头提示词模板库（Markdown + templates.json）
  README.md         模板库说明：用法、变量约定、分类索引、版权说明
  shot-language.md  通用镜头语言骨架
  cinematic.md      电影感剧情模板
  ancient-chinese.md  古风模板
  transitions-action.md  转场 / 动作 / 场景建立模板
  templates.json    结构化模板数据
```

后续代码目录（规划）：`src/` 流水线代码，`outputs/` 生成素材（不进仓库，见 .gitignore）。

## 路线图

按 MVP 分段推进，每段可独立验收：

1. **M0 模板库（当前）**：17 个模板 + 镜头语言骨架，能手工填变量生成单镜。
2. **M1 分镜组装**：读 templates.json，按分镜表（模板 id + 变量）批量组装提示词，输出生成任务清单。
3. **M2 镜头生成**：接一个视频生成模型 API，单镜生成 + 一致性小样验证 + 失败重试。
4. **M3 配音与字幕**：对白/旁白合成，字幕后期叠加（生成画面保持无文字）。
5. **M4 合成成片**：按分镜顺序拼接、卡点剪辑、配乐与环境声分轨，导出成片。

## 许可

MIT，见 [LICENSE](LICENSE)。模板库致谢与版权说明见 [prompts/README.md](prompts/README.md)。
