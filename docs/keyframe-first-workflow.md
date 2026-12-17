# 关键帧优先工作流（keyframe-first-workflow）

> 2026-12-18 整理。云端与本地后端共用同一条流水线：先把贵的东西锁在静帧里审批，再让视频模型只做运动。这是本项目在 Flow 实测后定下的默认生产方式，也为将来本地部署预留接口。

## 原则

**静帧锁构图与身份，视频模型只管运动。** 凡是动起来以后改不起的东西，都在关键帧阶段定死并人工审批；视频模型只负责它擅长的部分。

| 锁在关键帧（花视频额度/GPU 时间之前审批） | 交给视频模型 |
|---|---|
| 景别与主体占比（占画面高度百分比）、位置、头顶空间、视线与屏幕方向 | 呼吸、眨眼、微表情、发丝/衣摆次级运动 |
| 脸部身份、表情起始状态、注视目标 | 两个已审批状态之间的表情过渡（首+尾帧） |
| 服装层次/颜色、发型配饰、信物握持 | 风、水、烟、背景人群运动 |
| 场景几何、光线方向/色温、色板、画风 | 一个明确的简单运镜 |
| 前中远景层次（过肩前景、主体、背景） | 该运镜带来的视差；焦点转移先小样验证 |
| 无伪文字、无多余人物、无现代物件 | 环境声（云端）或无声（本地静默模型） |

## 标准流水线

```text
角色圣经 → 分镜表 → 关键帧静帧（同画幅）→ 动态分镜/配音小样 → 视频生成 → 剪辑/音频 → 导出
   G0         G1            G2                    G1.5              G3          G4        G5
```

- **G0 角色圣经审批**：主肖像、侧面、服装、表情、场景板齐全，见 [face-and-coverage.md](face-and-coverage.md)。
- **G1 分镜表**：每镜写死景别、占比、机位、动作、对白、视线、参考图角色、后端、验收字段。分镜表字段建议见下。
- **G2 关键帧审批**：100% 放大查身份、服装、占比、伪文字。未审批的关键帧不进视频生成（标注为探索的除外）。
- **G3 运动条**：每镜设重跑上限（参考值：云端 4 条、本地 3 条），超限回 G1/G2 改分镜或关键帧，不抽卡。
- **G4 剪辑/音频**：切点、叠化、配音、字幕后期叠加；生成画面保持无文字。
- **G5 导出与披露**：规格校验、水印/来源披露按发布渠道要求。

动态分镜（关键帧 + 临时配音/音效拼成的 animatic）是云端额度与本地 GPU 时间共同的最高杠杆成本控制：节奏与覆盖先在静帧阶段定稿。

## 首帧 / 首尾帧怎么用

- Flow Frames 支持首帧、首+尾帧（Veo 3.1 Lite 为 4/6/8 秒档；具体模型与档位以[官方帮助](https://support.google.com/flow/answer/16352836)当前页为准，2026-12-18 查阅）。本地对应物：Wan 首尾帧模型、LTX 关键帧插值、MiniMax H3 的首尾帧模式，见 [local-video-models.md](local-video-models.md)。
- 首尾帧对的设计口径（推论）：**同机位、同光线、小变化量**。适合表情变化、45 度内转头、抬手、开门、走两三步。变化量过大（换角度+换地点）产出的是变形不是切镜，应该老老实实切。
- 镜头间转场优先：动作切、视线匹配、插入镜头桥；首尾帧变形只用在一条连续运动内部。能多生成 0.5 秒手柄就多生成，剪辑时再裁；不要指望 Extend/续写长保身份。
- 运镜同时写进提示词和首尾帧构图（尾帧就是推近后的画面）。模型不执行运镜时，关键帧本身仍能剪出一条。

## 姿态 / 表情 / 机位控制

- 静帧阶段：ControlNet/OpenPose（身体/脸/手关键点）、深度/线稿预处理控制姿态与构图（[ComfyUI 文档](https://docs.comfy.org/tutorials/controlnet/pose-controlnet-2-pass)、[预处理器](https://docs.comfy.org/tutorials/utility/preprocessors)）。
- 视频阶段：姿态/深度控制是模型专属能力（Wan VACE/Fun Control、Wan Animate 驱动视频、LTX IC-LoRA 等），选型见本地模型文档；不要假设云端工具的控制方式能平移。
- 表情：从表情表选定起始表情进关键帧；表情过渡用首尾帧，不让模型中途发明。

## 分镜表字段（建议 schema）

每镜一条记录，字段齐全才能批量生成与验收：

```yaml
id: S02
scene: sect-gate
duration_s: 4
shot_size: MS            # EWS/WS/MS/MCU/CU/ECU/OTS/insert
camera: {position: threshold-side, move: slow-push, lens_feel: 50mm}
subject_scale_pct: 45    # 主体占画面高度百分比，抽帧量测
face_scale_pct: 18       # 脸占画面高度百分比；地理镜头可为 0 并注明不验身份
characters: [qingyi]
action: turn-to-camera
dialogue: null
eyeline: off-screen-elder
references:              # 带角色标签的参考图
  - {role: hero-face, path: characters/qingyi/refs/hero.png}
  - {role: costume, path: characters/qingyi/refs/costume-front.png}
keyframe_first: projects/ru-zongmen/keyframes/approved/S02-first.png
keyframe_last: projects/ru-zongmen/keyframes/approved/S02-last.png
backend: flow-frames     # 或 wan-ti2v-5b / hunyuan15 / ltx25 / minimax-h3
model_version: "<生成时填写并锁定>"
prompt: "<逐字保存>"
negative: "<逐字保存>"
seed: null
acceptance: {identity: null, costume: null, scale: null, pseudo_text: null, motion: null, audio: null}
status: board            # board/keyframe_approved/generated/accepted
reruns: 0
cost: {credits: 0, gpu_minutes: 0, wall_minutes: 0}
```

## 验收与重跑策略

- 每项 0–2 分：脸部身份（对主肖像人工评；如用嵌入相似度，只用许可清晰的工具与虚构/已授权面孔）、服装、占比（与分镜表偏差约 ±10 个百分点内）、伪文字（焦点内无可读假字）、动作（无变形/多肢、单一运镜）、音频（对白可懂、声线一致、无多余人声）、连续性（视线/光线/屏幕方向）。英雄镜头任一项 0 分判废。
- 重跑一次只改一个变量：种子 → 提示词增量 → 关键帧 → 后端。占比/身份连败两次，回去改关键帧/参考图，不刷种子。
- 每镜设花费上限（credits 或 GPU 分钟）；保留废条的元数据（不一定留文件）做成本核算。
- 成本口径：报**每接受秒成本**，不报每生成成本。云端记 credits + 订阅摊销；本地记 GPU 分钟 + 电费估算 + 存储；另记每道门的人工分钟。

## 仓库结构建议

```text
repo/
  README.md
  docs/                      # 镜头语法、提示词、失败模式、许可矩阵（带日期）
  characters/<id>/           # bible.yaml、refs/、consent.md
  locations/<id>/            # 场景板、色板、禁用元素
  projects/<slug>/
    script.md  shotlist.yaml  storyboard/  keyframes/{approved,rejected}/
    generations/<shot>/<take>/   # 成片 + generation.json（来源记录）
    edit/  exports/  costs.csv
  workflows/                 # 各后端+显存档位的 ComfyUI 工作流，锁定节点/模型版本
  backends/                  # flow.md、wan-ti2v-5b.md 等后端说明
  schemas/                   # shotlist / generation / character 的 JSON Schema
  tools/                     # 校验分镜表、抽帧拼图、打分、成本报表
  tests/fixtures/            # 能在 480p 跑通的最小示例项目
  LICENSE  NOTICE  MODEL_LICENSES.md  ASSET_LICENSES.md
```

当前仓库还没有 characters/projects/workflows 目录；这是 M2 后端接入与本地部署时的目标结构，先以文档形式定稿，避免代码先行、约定后补。

## 本项目实测锚点（2026-12-18）

《入宗门》Flow 版：Ingredients 全身参考生成远景镜头三连败（人物占比远超分镜、牌匾伪文字、结尾转脸）；改关键帧优先后，三镜首帧先审批（人物约 12%/6%/对峙构图、无伪文字），再用 Frames 动画化，三镜一次通过并拼成 22 秒成片。代价是全程背影、无人脸——覆盖设计问题，修正方案见 [ru-zongmen-face-reveal-plan.md](ru-zongmen-face-reveal-plan.md)。
