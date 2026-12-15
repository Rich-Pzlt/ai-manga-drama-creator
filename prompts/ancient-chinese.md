# 古风与东方美学模板

源仓库古风专题仅 1 条，前三条由其拆分提炼，第四条为衍生。

共 4 个模板。变量约定见 [README.md](README.md)，通用骨架见 [shot-language.md](shot-language.md)。

### 巨物藏露显形

- **ID**：`ancient-giant-reveal`
- **适用场景**：神兽、法相、巨型机关、敌方旗舰登场
- **建议画幅/时长**：16:9（项目默认横屏，可切 9:16） / 10s
- **来源说明**：提炼自源仓库古风专题唯一一条的显形结构，神兽与人物已抽象化。

变量：

| 变量 | 说明 |
| --- | --- |
| `{giant}` | 巨物：神兽/法相/机关，含标志特征 |
| `{small_character}` | 小人物锚点，背影、唯一色彩 |
| `{landscape}` | 地标环境：峰林、云海、城墙等 |
| `{foreground_anchor}` | 前景锚点：古松、石碑、旗杆，全程不许出画 |

中文模板：

```text
10秒，16:9横屏，低机位远景，镜头基本固定、只许极轻微前推。{small_character}以背影站在画面一角，占画面高度约十分之一，{foreground_anchor}作前景锚点全程不许出画，{landscape}为中远景。0-1秒：云雾中只露{giant}的局部（双眼或一角）。1-4秒：肢体踏入画面，云层/尘土被气流推开，关节与重心联动。4-7秒：身体越过地标逼近，遮挡天空并投下移动阴影。7-9秒：全貌占满画面上部。9-10秒：俯首停在小人物前方、留空气距离不接触，定格收尾。尺度变化全部来自巨物真实位移，禁止靠推镜放大，小人物大小全程不变。
```

English template:

```text
10 seconds, 16:9 horizontal, low-angle wide shot, camera essentially locked with only a very slight push-in. {small_character} stands with back to camera in one corner, about one tenth of frame height; {foreground_anchor} anchors the foreground and must never leave frame; {landscape} fills mid and far ground. 0-1s: only part of {giant} shows through mist (eyes or one corner). 1-4s: a limb steps into frame, clouds or dust pushed aside, joints and weight shifting together. 4-7s: the body passes the landmark, covering the sky and casting a moving shadow. 7-9s: the full form fills the upper frame. 9-10s: it bows its head before the small figure, stopping with air between them, held. All scale change comes from the giant's real movement; never fake it with zoom. The small figure's size never changes.
```

负面约束（中文）：禁止眼睛复制、双脸叠化、多头多肢、毛发或材质融化、切镜、人物变大、前景锚点出画、标志发光、魔法粒子、宠物化或卡通化、静态图缩放冒充运动、字幕、水印。

Negative constraints (EN): No duplicated eyes, double-face blending, extra heads or limbs, melting fur or materials, cuts, the small figure growing, foreground anchor leaving frame, glowing emblems, magic particles, pet-like or cartoon rendering, still-image zoom faking motion, subtitles, or watermark.

### 渺小背影尺度锚·唯一色彩焦点

- **ID**：`ancient-small-back-anchor`
- **适用场景**：人物登场、面对庞大世界/势力的一刻
- **建议画幅/时长**：16:9（项目默认横屏，可切 9:16） / 8-10s
- **来源说明**：提炼自源仓库古风专题的尺度锚写法。

变量：

| 变量 | 说明 |
| --- | --- |
| `{character}` | 角色背影锚点：服饰颜色、发型、披风/衣摆 |
| `{vast_setting}` | 庞大环境 |
| `{accent_color}` | 唯一高饱和色 |
| `{wind_strength}` | 风力变化 |

中文模板：

```text
10秒，固定机位远景。{character}纯背影站在画面一角，占画面高度个位数百分比，全程不露脸、不转身、不行走。{accent_color}是全画面唯一强烈色彩，其余压低饱和。人物唯一运动是披风、发带与衣摆随风翻卷，风力{wind_strength}。{vast_setting}缓慢变化（云海流动、旗帜轻飘），人物静止形成对照。结尾保持同一构图定格。
```

English template:

```text
10 seconds, locked-off wide shot. {character} seen purely from behind in one corner of the frame, single-digit percent of frame height, never showing the face, never turning or walking. {accent_color} is the only strong color; everything else is desaturated. The figure's only motion is cloak, hair ribbon and hems in the wind, wind {wind_strength}. {vast_setting} changes slowly (drifting clouds, fluttering banners) against the figure's stillness. End held on the same composition.
```

负面约束（中文）：禁止露脸、转身、行走、人物变大、多处高饱和色、衣发静止、镜头大幅移动、字幕、水印。不露脸即无变脸风险，不要追加面部描写。

Negative constraints (EN): No face reveal, turning, walking, figure growing, multiple saturated colors, frozen cloth or hair, large camera moves, subtitles, or watermark. No face means no face-change risk; do not add facial description.

### 俯首不接触的对视定格·音画阶梯

- **ID**：`ancient-bow-standoff`
- **适用场景**：神明/师尊/宿敌压迫式收尾
- **建议画幅/时长**：16:9（项目默认横屏，可切 9:16） / 10s
- **来源说明**：提炼自源仓库古风专题的收尾与音画同步写法。

变量：

| 变量 | 说明 |
| --- | --- |
| `{powerful}` | 强者：神兽、师尊、宿敌 |
| `{character}` | 弱者角色锚点 |
| `{setting}` | 对峙空间 |
| `{music_ladder}` | 配乐阶梯：乐器与情绪爬升方式 |

中文模板：

```text
10秒，固定机位。{powerful}向{character}缓缓俯首或逼近，停在差一点接触的距离，留明确空气间隙，全程不接触。{character}不退一步，唯一动作是衣发随气流增强而翻卷。配乐按画面分段同步爬升：{music_ladder}，结尾收束为长音与余韵。环境声（风、衣料、远处水声）作辅助，无对白时明确写无对白。最后1秒定格在对视瞬间。
```

English template:

```text
10 seconds, locked-off camera. {powerful} slowly bows or leans toward {character}, stopping just short of contact with a clear air gap, never touching. {character} does not step back; the only motion is cloth and hair stirred by rising airflow. Music climbs in steps synced to the picture: {music_ladder}, resolving into a long held tone with reverb tail. Ambient sound (wind, cloth, distant water) supports; state explicitly if there is no dialogue. Final second held on the locked gaze.
```

负面约束（中文）：禁止实际接触、人物后退或跪拜、咆哮、现代流行或电子配乐、魔法粒子、发光特效、切镜、字幕、水印。

Negative constraints (EN): No actual contact, retreating or kneeling, roaring, modern pop or electronic score, magic particles, glowing effects, cuts, subtitles, or watermark.

### 宗门/古镇三层纵深建立（衍生）

- **ID**：`ancient-sect-establishing-derived`
- **适用场景**：新地图开场：宗门、边塞、古镇（由纪实三层纵深 + 古风元素衍生）
- **建议画幅/时长**：16:9（项目默认横屏，可切 9:16） / 10s
- **来源说明**：衍生模板：源仓库古风仅 1 条，此模板由纪实专题三层纵深结构嫁接古风元素。

变量：

| 变量 | 说明 |
| --- | --- |
| `{foreground}` | 近景尺度物：石兽、旗杆、老树、摊位 |
| `{character}` | 中景人物背影 |
| `{landmark}` | 远景地标：山门、雪山、塔楼 |
| `{path}` | 引导线：石板路、台阶、长街 |

中文模板：

```text
10秒，一镜到底，慢速手持前移带呼吸感微颤。沿{path}向深处推进：近景{foreground}提供尺度与前景遮挡，中景{character}背对镜头缓步前行定方向，远景{landmark}定地理坐标。动态分层：旗帜或衣摆轻飘、远处人影小幅活动、云雾缓慢流动。阴天漫射或清晨侧光，冷灰或青绿基调，唯一暖色留给人物服饰或灯火。
```

English template:

```text
10 seconds, one take, slow handheld push forward with breathing micro-shake. Advance along {path}: foreground {foreground} gives scale and partial occlusion, midground {character} walks away from camera setting direction, background {landmark} fixes the geography. Layered motion: banners or hems flutter, distant figures move slightly, mist drifts. Overcast diffuse light or early side light, cool grey or teal base, the single warm accent reserved for costume or lamplight.
```

负面约束（中文）：禁止艳丽高光、塑料平滑感、人物转身露脸、前景物出画后又出现、建筑变形、字幕、水印。

Negative constraints (EN): No garish highlights, plastic smoothness, character turning to face camera, foreground objects leaving and re-entering, warped architecture, subtitles, or watermark.
