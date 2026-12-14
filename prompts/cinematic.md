# 电影感剧情模板

源仓库电影感专题实际为情绪/氛围人像，无对峙、悬疑、科幻实例；对峙与悬疑两条为明确标注的衍生模板。

共 7 个模板。变量约定见 [README.md](README.md)，通用骨架见 [shot-language.md](shot-language.md)。

### 固定机位情绪特写·单事件触发

- **ID**：`cinematic-emotion-closeup`
- **适用场景**：情绪爆点前的压抑镜、告白/重逢/诀别前一瞬
- **建议画幅/时长**：16:9 / 10s
- **来源说明**：提炼自源仓库电影感专题的固定机位特写模式，人物与场景已抽象化。

变量：

| 变量 | 说明 |
| --- | --- |
| `{character}` | 角色锚点：发型、服饰、标志配饰 |
| `{setting}` | 背景与氛围元素 |
| `{emotion_before}` | 触发前情绪状态 |
| `{trigger_action}` | 唯一触发动作，如抬眼、落泪、睁眼 |
| `{emotion_after}` | 触发后克制状态 |
| `{light}` | 光线方向与冷暖关系 |

中文模板：

```text
10秒，16:9，固定机位极近特写，一镜到底无剪辑。{character}位于{setting}，{light}。0-3秒：人物保持{emotion_before}，头部几乎不动，表情克制，不提前做触发动作。第3秒：{trigger_action}，这是全片唯一动作事件。3-10秒：保持{emotion_after}，目光与姿态稳定，不追加新动作。变化全部交给面部微表情与光影，画面无文字。
```

English template:

```text
10 seconds, 16:9, locked-off extreme close-up, one continuous take, no cuts. {character} in {setting}, {light}. 0-3s: hold {emotion_before}, head almost still, restrained expression, do not start the trigger early. At 3s: {trigger_action}, the only action event in the shot. 3-10s: hold {emotion_after}, steady gaze and posture, no additional actions. All change comes from micro-expression and light. No text in frame.
```

负面约束（中文）：禁止抽泣、大笑、夸张皱眉、嘴唇乱动、头部大幅移动、换脸、发型服装变化、镜头移动、切镜、字幕、水印、画面文字。

Negative constraints (EN): No sobbing, laughing, exaggerated frowning, random lip movement, large head movement, face change, hairstyle or costume change, camera movement, cuts, subtitles, watermark, or in-frame text.

### 风动发丝·两次对视

- **ID**：`cinematic-two-gazes`
- **适用场景**：心动、重逢、告白前一瞬
- **建议画幅/时长**：16:9 或 4:3 / 10s
- **来源说明**：提炼自源仓库电影感专题的两次对视结构，帧级细节已降级为秒级分段。

变量：

| 变量 | 说明 |
| --- | --- |
| `{character}` | 角色锚点 |
| `{setting}` | 有风的场景，如林间、海边、屋顶 |
| `{wind_element}` | 风的可见载体：发丝、衣摆、帘幕、花瓣 |
| `{gaze_target}` | 对视对象：镜头或另一角色 |
| `{color_palette}` | 限定色板与唯一暖色 |

中文模板：

```text
10秒，{color_palette}，手持感轻微晃动。{character}在{setting}，人物本身几乎不动，运动由风承担：细发先动、发束后动、衣摆与配饰按惯性延迟响应。0-3秒：低头垂眼，{wind_element}轻动。3-5秒：隔着被风吹乱的发丝第一次抬眼看向{gaze_target}。5-7秒：转头望向远处，发丝遮脸形成动感段。7-10秒：切回更近、略低机位的第二次对视，目光停留至结尾。曝光允许短暂变化后恢复。
```

English template:

```text
10 seconds, {color_palette}, subtle handheld sway. {character} in {setting}; the character barely moves and the wind carries the motion: fine strands move first, then hair masses, then hems and accessories respond with inertial delay. 0-3s: head lowered, eyes down, {wind_element} stirring. 3-5s: first gaze up at {gaze_target} through wind-blown hair. 5-7s: turn to look into the distance, hair crossing the face. 7-10s: cut to a closer, slightly lower second gaze held to the end. Brief exposure shifts may recover naturally.
```

负面约束（中文）：禁止主动撩发、大笑、挥手、说话口型、换脸、瞳孔异常、发丝穿脸、服装变色或部件消失、背景静止、频繁变焦、慢动作、字幕、水印。

Negative constraints (EN): No deliberate hair-touching, laughing, waving, speaking mouth shapes, face change, abnormal pupils, hair clipping through the face, costume color change or disappearing parts, frozen background, frequent zooming, slow motion, subtitles, or watermark.

### 环境先行的一镜到底治愈叙事

- **ID**：`cinematic-environment-one-take`
- **适用场景**：日常、回忆、旅途转场段
- **建议画幅/时长**：16:9 / 12-15s
- **来源说明**：提炼自源仓库电影感专题的环境叙事模式，情节已抽象化。

变量：

| 变量 | 说明 |
| --- | --- |
| `{character}` | 角色锚点 |
| `{environment}` | 环境：田野、河岸、山道等 |
| `{companion}` | 同行者或动物，可选 |
| `{small_action}` | 中段小动作，如停步、哼唱、伸手触碰 |
| `{mood}` | 整体情绪与色调 |

中文模板：

```text
15秒，16:9，一镜到底不切镜，{mood}。0-3秒：低机位贴近环境细节前推，{environment}先行建立，{character}从远处入画。3-7秒：镜头转到人物前方后退跟拍，{companion}同行，人物{small_action}。7-11秒：绕到侧面近景，动作完成、情绪松弛。11-15秒：镜头缓升为俯拍拉远，人物缩成环境中的一点，辽远收束。环境声优先，无对白或仅保留轻哼。
```

English template:

```text
15 seconds, 16:9, one continuous take, no cuts, {mood}. 0-3s: low camera pushes along an environmental detail, {environment} established first, {character} enters from afar. 3-7s: camera retreats in front of the character, {companion} alongside, the character does {small_action}. 7-11s: arc to a side close shot as the action completes and the mood relaxes. 11-15s: slow rising pull-back to a high wide shot, the character becoming a small point in the landscape. Ambient sound first; no dialogue or only soft humming.
```

负面约束（中文）：禁止切镜、人物或动物肢体变形、穿模、卡顿闪烁、过饱和、背景静止、文字、水印。高难度人兽互动可简化为静坐或并行。

Negative constraints (EN): No cuts, distorted limbs of character or animal, clipping, stutter, flicker, oversaturation, frozen background, text, or watermark. Simplify difficult human-animal interaction to sitting still or walking side by side.

### 氛围人像三段转头

- **ID**：`cinematic-atmosphere-portrait`
- **适用场景**：角色登场、海报式定格段
- **建议画幅/时长**：16:9 / 12s
- **来源说明**：提炼自源仓库电影感专题的氛围人像模式。

变量：

| 变量 | 说明 |
| --- | --- |
| `{character}` | 角色锚点 |
| `{setting}` | 氛围场景 |
| `{warm_accent}` | 唯一暖色点，如灯火、围巾、夕阳 |
| `{base_tone}` | 基调色，如冷蓝、青灰 |

中文模板：

```text
12秒，16:9，{base_tone}基调，暖色严格限额，只出现在{warm_accent}。{character}位于{setting}。0-4秒：中景平视，轻微手持晃动，人物看向镜头。4-8秒：转头看向远方，小幅跟拍，半脸明暗。8-12秒：转回正面，缓推至近景特写定格。低饱和，暗部保留细节，限定色板全程一致。
```

English template:

```text
12 seconds, 16:9, {base_tone} base tone with warm color strictly rationed to {warm_accent}. {character} in {setting}. 0-4s: medium shot at eye level, subtle handheld sway, character looks at camera. 4-8s: turn to look into the distance, slight follow, half-lit face. 8-12s: turn back to front, slow push into a close-up held to the end. Low saturation, shadow detail preserved, limited palette throughout.
```

负面约束（中文）：禁止美颜磨皮、过饱和、卡通感、多余手指、换装、发丝穿模、闪烁、字幕、水印。无台词无配乐时只留环境声。

Negative constraints (EN): No beauty-filter smoothing, oversaturation, cartoon look, extra fingers, costume change, hair clipping, flicker, subtitles, or watermark. If silent, keep ambient sound only.

### 生活气息跟随漫步长镜头

- **ID**：`cinematic-living-street-walk`
- **适用场景**：交代世界观、市井或宗门日常
- **建议画幅/时长**：4:3 或 16:9 / 10s
- **来源说明**：提炼自源仓库电影感专题的跟随漫步模式，具体地点已抽象化。

变量：

| 变量 | 说明 |
| --- | --- |
| `{character}` | 角色锚点 |
| `{street}` | 街道/市集/巷道细节 |
| `{destination_hint}` | 远处目的地暗示 |
| `{time_light}` | 时段光线 |

中文模板：

```text
10秒，连续长镜头不切机位，{time_light}。{character}从{street}中走出，镜头以人眼高度平缓跟随，由侧前方过渡到侧后方，观众如并行散步者。背景保留可辨认的生活细节与适度杂乱，不做过度虚化；人物中途偏头望向{destination_hint}，再继续前行。单一连续动作，不分段、不标秒，靠空间展开推进。
```

English template:

```text
10 seconds, one continuous long take, {time_light}. {character} walks out into {street}; the camera follows smoothly at eye height from front-side to back-side, like a companion strolling alongside. Keep recognizable lived-in background detail and moderate clutter, no excessive blur. Midway, the character glances toward {destination_hint}, then walks on. One continuous action, no segment timing; space unfolding carries the shot.
```

负面约束（中文）：禁止过度磨皮、夸张虚化、僵硬摆拍、慢动作、突然切镜、变脸、肢体畸形、背景扭曲、字幕、水印、界面元素。

Negative constraints (EN): No excessive smoothing, exaggerated blur, stiff posing, slow motion, sudden cuts, face change, distorted limbs, warped background, subtitles, watermark, or UI elements.

### 双人对峙·对视升级（衍生）

- **ID**：`cinematic-confrontation-derived`
- **适用场景**：对峙、质问、宿敌重逢（源仓库无对峙实例，由两次对视结构衍生）
- **建议画幅/时长**：16:9 / 10s
- **来源说明**：衍生模板：源仓库电影感专题无对峙实例，由其两次对视结构改编为双人版。

变量：

| 变量 | 说明 |
| --- | --- |
| `{character_a}` | 角色 A 锚点 |
| `{character_b}` | 角色 B 锚点 |
| `{setting}` | 对峙空间与两人距离 |
| `{tension_object}` | 两人之间的张力物：武器、信物、桌案等 |
| `{line_or_silence}` | 一句台词或全程沉默 |

中文模板：

```text
10秒，16:9。{character_a}与{character_b}在{setting}相对而立，{tension_object}位于两人之间。0-3秒：A 低头垂眼，B 静止注视，环境声压低。3-5秒：A 抬眼与 B 第一次对视，镜头缓推。5-7秒：B 转头回避或垂眼，A 不动。7-10秒：更近景别第二次对视，{line_or_silence}，停在未爆发的瞬间收尾。正反打时保持轴线与视线方向一致。
```

English template:

```text
10 seconds, 16:9. {character_a} and {character_b} face each other in {setting}, {tension_object} between them. 0-3s: A looks down, B watches in stillness, ambient sound drops. 3-5s: A raises their eyes for the first locked gaze, slow push-in. 5-7s: B looks away or down; A does not move. 7-10s: closer second gaze, {line_or_silence}, ending on the unreleased moment. Keep screen axis and eyelines consistent in shot-reverse-shot.
```

负面约束（中文）：禁止抢跑动作、夸张表情、口型与台词不一致、视线方向错误、换脸、服装变化、频繁切镜、字幕、水印。

Negative constraints (EN): No premature action, exaggerated expressions, lip-sync mismatch, wrong eyeline direction, face change, costume change, frequent cuts, subtitles, or watermark.

### 悬疑·静止中一处细节异变（衍生）

- **ID**：`cinematic-suspense-detail-derived`
- **适用场景**：悬疑、异象、危险逼近（源仓库无悬疑实例，由单事件触发结构衍生）
- **建议画幅/时长**：16:9 / 10s
- **来源说明**：衍生模板：源仓库无悬疑实例，由其单事件触发特写结构改编。

变量：

| 变量 | 说明 |
| --- | --- |
| `{character}` | 角色锚点 |
| `{setting}` | 静止空间 |
| `{detail}` | 将异变的细节：烛火、影子、门缝光、镜中倒影 |
| `{change}` | 异变方式：熄灭、移动、变色、消失 |

中文模板：

```text
10秒，16:9，固定机位。{character}在{setting}中静止，画面其余元素全部冻结。0-6秒：只有呼吸与极细微环境动静，{detail}保持正常。第6秒：{detail}{change}，这是全片唯一变化。6-10秒：人物缓缓转头看向异变处，不尖叫、不后退，停在意识到不对劲的瞬间。光线随异变同步微调，其余不变。
```

English template:

```text
10 seconds, 16:9, locked-off camera. {character} stays still in {setting}; everything else in frame is frozen. 0-6s: only breathing and faint ambient motion, {detail} remains normal. At 6s: {detail} {change} — the only change in the shot. 6-10s: the character slowly turns toward it, no screaming or retreating, ending on the moment of realization. Light shifts subtly with the change; nothing else moves.
```

负面约束（中文）：禁止提前异变、多处同时变化、跳吓、夸张表情、镜头移动、切镜、闪光特效、字幕、水印。

Negative constraints (EN): No early change, no multiple simultaneous changes, no jump scare, exaggerated expressions, camera movement, cuts, flash effects, subtitles, or watermark.
