# 转场、动作与场景建立模板

转场 3 种、舞蹈骨架 1 种（两种舞句风格）、场景建立 2 种；源纪实专题实际无航拍与延时，舞蹈专题无全身舞与舞台跟拍。

共 6 个模板。变量约定见 [README.md](README.md)，通用骨架见 [shot-language.md](shot-language.md)。

### 前景遮挡隐藏硬切变装

- **ID**：`transition-occlusion-cut`
- **适用场景**：同场景身份切换、昼夜切换、回忆切回
- **建议画幅/时长**：16:9（项目默认横屏，可切 9:16） / 10s
- **来源说明**：提炼自源仓库转场专题的遮挡硬切模式，空间与造型已抽象化。

变量：

| 变量 | 说明 |
| --- | --- |
| `{character}` | 角色锚点，不变项 |
| `{space}` | 同一空间及固定布局 |
| `{occluder}` | 竖向遮挡物：门框、柱子、屏风、树干 |
| `{before_look}` | 切前造型与光线 |
| `{after_look}` | 切后造型与光线 |
| `{cut_time}` | 切点秒数，如 3.9 |

中文模板：

```text
10秒，手持感轻微晃动，全片只有一次隐藏硬切，切点约{cut_time}秒。{character}在{space}中，{before_look}。0-{cut_time}秒：人物走向{occluder}，手抬至近脸高握住并推动它，遮挡物近距离掠过镜头，带自然运动模糊；切前人物居中、低头。切点瞬间替换为{after_look}，人物位置、低头角度与空间几何完全不变。切后缓抬头直视镜头，镜头缓慢前漂收紧景别，小幅动作收尾。拒绝渐变、溶解、闪光与魔法粒子。
```

English template:

```text
10 seconds, subtle handheld sway, exactly one hidden hard cut at about {cut_time}s. {character} in {space}, {before_look}. 0-{cut_time}s: the character walks toward {occluder}, raises a hand to face height, grips and pushes it; the occluder sweeps close past the lens with natural motion blur; before the cut the character is centered, head lowered. At the cut, instantly switch to {after_look} with position, head angle and spatial geometry unchanged. After the cut, slowly raise the head to camera as the shot drifts closer, ending with small movements. No dissolves, fades, flashes or magic particles.
```

负面约束（中文）：禁止额外剪辑、缓慢换装、闪光转场、换脸、多余手、手指变形、切后残留旧造型部件、空间几何变化、悬浮配饰、字幕、水印。音频二选一写明：无音乐只留环境拟音，或卡点音乐。

Negative constraints (EN): No extra cuts, slow costume change, flash transition, face change, extra hands, distorted fingers, leftover pieces of the old look, changing spatial geometry, floating accessories, subtitles, or watermark. State audio explicitly: ambient foley only, or beat-synced music.

### 动作触发的分阶段变身

- **ID**：`transition-staged-transformation`
- **适用场景**：觉醒、变身、身份揭示
- **建议画幅/时长**：16:9（项目默认横屏，可切 9:16） / 10s
- **来源说明**：提炼自源仓库转场专题的分阶段变装模式，造型已抽象化。

变量：

| 变量 | 说明 |
| --- | --- |
| `{character}` | 角色锚点，不变项：五官、身材比例 |
| `{trigger}` | 触发动作：甩头、抬头、转身、拔剑 |
| `{stage1}` | 第一级变化：发型 |
| `{stage2}` | 第二级变化：妆容/气场/纹饰 |
| `{stage3}` | 第三级变化：服装与场景 |
| `{final_look}` | 完成态造型与光线 |

中文模板：

```text
10秒，一镜到底。{character}以未觉醒状态开场，静止蓄势。0-2.5秒：建立初始状态。2.5-4秒：{trigger}，{stage1}完成。4-6秒：{stage2}。6-7秒：{stage3}。7-10秒：慢动作或稳定镜头展示{final_look}，环境动态元素作背景。每级只变一类元素，人物五官与身材比例全程不变，变化靠动作动势串联，不靠闪光。
```

English template:

```text
10 seconds, one continuous take. {character} opens in the unawakened state, still and gathering. 0-2.5s: establish the initial state. 2.5-4s: {trigger}, {stage1} completes. 4-6s: {stage2}. 6-7s: {stage3}. 7-10s: slow motion or steady shot presenting {final_look}, environmental motion in the background. Each stage changes only one category; facial features and body proportions never change; motion momentum links the stages, not flashes.
```

负面约束（中文）：禁止五官变形、身体比例变化、手指畸形、一帧全换、闪光转场、字幕、水印。服装设计服从角色身份，不做身体凝视式描写。

Negative constraints (EN): No facial distortion, body proportion change, distorted fingers, all-at-once change in one frame, flash transition, subtitles, or watermark. Costume serves character identity; no body-gaze description.

### 旋转甩镜转场

- **ID**：`transition-whip-spin`
- **适用场景**：视角切换、情绪爆发、登场亮相
- **建议画幅/时长**：16:9（项目默认横屏，可切 9:16） / 10s
- **来源说明**：提炼自源仓库转场专题的甩镜模式，街拍美学已改为剧情机位。

变量：

| 变量 | 说明 |
| --- | --- |
| `{character}` | 角色锚点 |
| `{space}` | 同一空间 |
| `{light}` | 光线，转换前后一致 |
| `{beat_time}` | 触发秒数，整秒重拍点 |

中文模板：

```text
10秒，16:9横屏，一镜到底。{character}在{space}中行走，{light}。0-{beat_time}秒：低机位跟拍上半身，明确禁止提前转身或甩镜。第{beat_time}秒整秒重拍触发约一圈快速旋转甩镜，画面依次掠过地面、远景与天空并短暂倒转，靠运动模糊遮蔽机位变化。旋转后落到新的机位与景别，人物、服装、空间、光线全部不变，以甩发或转身动作承接残余动势。后段用小动作填满，避免静止。音乐卡点时甩镜必须落在重拍。
```

English template:

```text
10 seconds, 16:9 horizontal, one continuous take. {character} walks through {space}, {light}. 0-{beat_time}s: low-angle follow of the upper body; explicitly no early turn or whip. At {beat_time}s on the downbeat, a fast roughly full-circle whip spin sweeps past ground, distance and sky with a brief inversion; motion blur hides the camera change. Land in a new angle and shot size with character, costume, space and light unchanged; a hair toss or turn absorbs the residual momentum. Fill the tail with small actions, never stillness. If music-driven, the whip must land on the beat.
```

负面约束（中文）：禁止换脸、服装变化、转场后人物变样、甩镜迟到或提前、肢体手指错误、建筑扭曲、闪烁、硬切、低清、字幕、水印。

Negative constraints (EN): No face change, costume change, character looking different after the transition, late or early whip, limb or finger errors, warped architecture, flicker, hard cuts, low resolution, subtitles, or watermark.

### BPM 上半身卡点舞骨架

- **ID**：`action-bpm-upper-body-dance`
- **适用场景**：横屏卡点段、角色才艺展示；全身舞蹈/打斗只借分段原则
- **建议画幅/时长**：16:9（项目默认横屏，可切 9:16） / 10s
- **来源说明**：提炼自源仓库舞蹈专题的两种舞句骨架；源中无全身舞蹈或舞台跟拍。

变量：

| 变量 | 说明 |
| --- | --- |
| `{character}` | 角色锚点与服装材质反馈，如亮片、流苏、宽袖 |
| `{bpm}` | 节拍数，如 138 |
| `{style}` | 舞句风格：错拍型或悬停延展型 |
| `{background}` | 锁定背景 |

中文模板：

```text
10秒，16:9横屏，24fps，按{bpm} BPM 编排，固定平视机位，头顶保留约五分之一留白，一镜到底。{character}半身表演，{background}锁定。双脚固定、骨盆稳定、仅上半身参与。按1.5-2秒一个舞句分段，每组动作只执行一次、不循环：{style}。重拍干脆制动、弱拍释放，头发与服装材质随惯性响应。动作持续到最后一帧。成片可静音生成、后期配乐，或写明音乐类型，二选一。
```

English template:

```text
10 seconds, 16:9 horizontal, 24fps, choreographed to {bpm} BPM, locked-off eye-level camera, about one fifth headroom, one continuous take. {character} performs upper-body only against locked {background}. Feet planted, pelvis stable. Segment into 1.5-2 second phrases, each executed once, never looped: {style}. Hard stops on downbeats, release on offbeats; hair and costume material respond with inertia. Motion continues to the final frame. Either generate silent for later music, or state the music type — pick one.
```

负面约束（中文）：禁止重复绕手、反复耸肩、循环舞句、机械抽搐、慢动作、脚步移动、换脸、变装、身材变化、镜头移动、字幕、水印。

Negative constraints (EN): No repeated hand circles, repeated shrugging, looped phrases, mechanical twitching, slow motion, foot movement, face change, costume change, body change, camera movement, subtitles, or watermark.

### 跟随移动主体展开街道

- **ID**：`establishing-follow-street`
- **适用场景**：日常段、赶路、进城、回忆建立镜头
- **建议画幅/时长**：4:3 或 16:9 / 10s
- **来源说明**：提炼自源仓库纪实专题的跟拍模式，地域细节已抽象化。

变量：

| 变量 | 说明 |
| --- | --- |
| `{character}` | 移动主体与交通方式：步行、骑行、乘舟 |
| `{street}` | 街道环境细节 |
| `{season_light}` | 季节与光线 |
| `{glance_target}` | 中途偏头看的目标 |

中文模板：

```text
10秒，连续长镜头，正常速度，{season_light}。镜头与{character}同速并行，机位由侧前方缓移到侧面、再到侧后方，带轻微克制手持起伏。人物是移动锚点，{street}的细节随行进依次进入画面，环境真实、略显杂乱，避免空旷摆拍。动作链推进：入画、行进、衣发受风、偏头看向{glance_target}、继续目视前方。不按秒分段。
```

English template:

```text
10 seconds, one continuous long take at normal speed, {season_light}. The camera moves at the same speed as {character}, drifting from front-side to side to back-side with restrained handheld rise and fall. The character is the moving anchor; details of {street} enter frame in sequence, lived-in and slightly messy, never empty or staged. Action chain: enter frame, travel, cloth and hair in the wind, glance at {glance_target}, continue forward. No second-by-second segmentation.
```

负面约束（中文）：禁止过度磨皮、夸张虚化、过度饱和、僵硬摆拍、慢动作、突然切镜、换脸、肢体畸形、交通工具变形、运动不一致、穿模、字幕、水印。

Negative constraints (EN): No excessive smoothing, exaggerated blur, oversaturation, stiff posing, slow motion, sudden cuts, face change, distorted limbs, deformed vehicle, inconsistent motion, clipping, subtitles, or watermark.

### 前中远三层纵深慢推

- **ID**：`establishing-three-layer-push`
- **适用场景**：新地图开场、异域/边塞/宗门建立镜头
- **建议画幅/时长**：16:9 / 10s
- **来源说明**：提炼自源仓库纪实专题的三层纵深模式；源专题实际无航拍与延时条目。

变量：

| 变量 | 说明 |
| --- | --- |
| `{foreground}` | 近景尺度物 |
| `{character}` | 中景人物背影 |
| `{landmark}` | 远景地标 |
| `{path}` | 引导线道路 |
| `{atmosphere}` | 光线与空气感 |

中文模板：

```text
10秒，16:9，一镜到底，慢速手持前移带呼吸感微颤。沿{path}向深处推进：近景{foreground}定尺度与前景遮挡，中景{character}背对镜头缓步前行定方向，远景{landmark}定地理坐标。{atmosphere}。动态分层：前景物小幅活动、旗帜或衣摆轻飘、远处云雾流动。不按秒分段，靠纵深层次建立空间。
```

English template:

```text
10 seconds, 16:9, one take, slow handheld push forward with breathing micro-shake. Advance along {path}: foreground {foreground} sets scale and occlusion, midground {character} walks away setting direction, background {landmark} fixes geography. {atmosphere}. Layered motion: small foreground movement, fluttering banners or hems, drifting distant mist. No second segmentation; depth layers build the space.
```

负面约束（中文）：禁止艳丽俗气高光、塑料平滑感、建筑变形、人物转身露脸、前景物消失又出现、字幕、水印。

Negative constraints (EN): No garish highlights, plastic smoothness, warped architecture, character turning to face camera, foreground objects vanishing and reappearing, subtitles, or watermark.
