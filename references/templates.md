# 模板

下面全是占位模板：`[ ]` 里填你自己的内容。填好的例子在每节后面，标明是“例子”，
不要把例子当成默认设定。完整案例见 `references/cases/`。

## 人物定稿 character.md（人物一致性五条规矩）

```markdown
# 人物定稿

## [主角 A]
锁定段落（每段提示词原样贴，不改写）：
[主角 A 英文名] MUST be exactly the same person: [年龄、脸型、头发、眼睛、肤色、身材，
例如 a 17-year-old boy, young teenage face, short messy black hair, pale skin],
NOT an adult man, NOT older, NOT mature-looking, NOT [不要演成的年纪，例如 30 years old],
same face, same age. Wearing [默认衣服，例如 a dark blue robe with thin copper trim,
white shirt inside], holding [随身道具，例如 a plain wooden wand].
锁音色：[主角 A 英文名] speaks in a [主角 A 的声音，例如 young teenage boy's voice, male voice,
lower pitch, a little nervous], NEVER a female voice.
定妆图：ref-still.png（[你的定妆图：脸、头发、衣服、年纪都清楚，不要背影、侧脸]）

## [主角 B]
锁定段落（每段提示词原样贴，不改写）：
[主角 B 英文名] MUST be exactly the same person: [年龄、脸型、头发、眼睛、肤色、身材，
例如 a 17-year-old girl, young face, long black hair in a low ponytail].
Wearing [默认衣服], carrying [随身道具].
锁音色：[主角 B 英文名] speaks in a [主角 B 的声音，例如 young teenage girl's voice, female voice,
clear and calm], NEVER a male voice.
定妆图：ref-still.png（和主角 A 共用同一张同框图）
```

### 填好的例子：《魔法学院》顾迟、沈青

```markdown
## 顾迟
Gu Chi MUST be exactly the same person: a 17-year-old boy, young teenage face,
short messy black hair, pale skin, NOT an adult man, NOT older, NOT mature-looking,
NOT 30 years old, same face, same age. Wearing a dark blue academy robe with thin
copper trim, white shirt inside, holding a plain wooden wand.
锁音色：Gu Chi speaks in a young teenage boy's voice, male voice, lower pitch,
a little nervous, NEVER a female voice.

## 沈青
Shen Qing MUST be exactly the same person: a 17-year-old girl, young face,
long black hair in a low ponytail, dark blue academy robe with thin copper trim,
carrying a brown leather notebook with a burnt black corner.
锁音色：Shen Qing speaks in a young teenage girl's voice, female voice,
clear and calm, NEVER a male voice.
定妆图：ref-still.png（两人同框那一帧）
```

### 衣服锁定表

| 人物 | 默认衣服 | 什么时候换 |
|---|---|---|
| [主角 A] | [默认衣服] | 只有剧情要求才换 |
| [主角 B] | [默认衣服] | 只有剧情要求才换 |

例子：《魔法学院》顾迟是深蓝袍子加铜边，白衬衫在里面，木魔杖；沈青是深蓝袍子加铜边，棕色皮笔记本，烧黑一角。

### 定妆图检查清单

- 脸、头发、衣服、年纪都清楚
- 不是背影，不是侧脸
- 多人同框共用一张 `ref-still.png`，单人特写再各补一张
- 侧面、背面图是已合并、未实测，先拿一段背影戏实测，验过再当默认做法
- 重做只回这张图，不拿刚生成的画面当参考

### 风格行怎么写

好的，不超过 25 个词，风格里不写人物：
```
[你的风格，例如 Photorealistic live-action film, real actors, NOT animation, NOT anime,
NOT ink wash, NOT watercolor, NOT CGI look. [你的场景，例如 Cold grey morning light,
stone hall of a western magic academy.]]
```

坏的，人物塞进风格里：
```
Soft pastel anime art style with warm light. Main character: a lanky boy, age 16,
with messy black hair...（不要这样写）
```

## 锁脸段（每段提示词里单独一段，放在风格锁定后面）

```
[锁脸，最重要] [主角 A 英文名] MUST be exactly the same person as in the previous segment:
[主角 A 的锁定段落]. [主角 B 英文名] MUST be exactly the same [主角 B，例如 17-year-old girl] as before:
[主角 B 的锁定段落].
Keep both faces identical to the previous segment in every shot.
```

### 填好的例子：《魔法学院》

```
[锁脸，最重要] Gu Chi MUST be exactly the same person as in the previous segment:
a 17-year-old boy, young teenage face, short messy black hair, pale skin,
youthful face, NOT an adult man, NOT older, NOT mature-looking, NOT 30 years old,
same face, same age. Shen Qing MUST be exactly the same 17-year-old girl as before:
long black hair in a low ponytail, young face, dark blue academy robe with thin
copper trim, carrying a brown leather notebook with a burnt black corner.
Keep both faces identical to the previous segment in every shot.
```

## 三列分镜表

| 镜头分组 | 画面描述 | 台词口播 |
|---|---|---|
| [时间，景别，例如 0-3 秒，特写] | [画面，例如关键道具特写] | [主角 B]：“[你的台词]。” |
| [时间，景别，例如 3-6 秒，中景] | [画面，例如主角 A 和主角 B 在[你的地点]，主角 B 把[道具]推过去] | [主角 A]：“[你的台词]。” |
| [时间，景别，例如 6-10 秒，中景] | [画面，例如[你的转折]] | [主角 B]：“[你的台词]。” |

三列固定不动，换项目只换里面的内容。

### 填好的例子：《魔法学院》A1

| 镜头分组 | 画面描述 | 台词口播 |
|---|---|---|
| 0-3 秒，特写 | 魔杖尖，一粒火星在杖尖跳 | 沈青：“顾迟，慢点念，按口诀来。” |
| 3-6 秒，中景 | 顾迟和沈青在工作台边，沈青把课本推过去 | 顾迟：“焰心术……稳住。” |
| 6-10 秒，中景 | 火星跳上沈青的笔记，纸边焦黑，她愣住 | 沈青：“我的笔记……” |

## 生成任务表（每段一行，快照号和快照生成时间都要记）

| 段 | 提示词文件 | 快照号（接续上一段） | 快照生成时间 | 生成结果 | 转录（听到几句 / 剧本几句） |
|---|---|---|---|---|---|
| [段，例如 A1] | [提示词文件] | 全新生成（定妆图） | [时间] | [一次过 / 重做] | [听到几句 / 剧本几句] |
| [段，例如 B1] | 同上 | [上一段的快照号] | [时间] | [一次过 / 重做] | [听到几句 / 剧本几句，丢的句补进下一段] |

快照约 4 小时就过期：接续前先看“快照生成时间”那一列，
链子超过约 2 小时就不要再接旧快照，改成从定妆图全新生成一段当新链头。
一批 6 段一次连续做完，不要隔几小时再接。

### 填好的例子：《魔法学院》v4 第一批

| 段 | 提示词文件 | 快照号（接续上一段） | 快照生成时间 | 生成结果 | 转录（听到几句 / 剧本几句） |
|---|---|---|---|---|---|
| A1 | optimized-prompts-v4-batch1.md | 全新生成（定妆图） | 13:43 | 一次过 | 3/3 |
| B1 | 同上 | A1 的快照号 | 13:45 | 一次过 | 2/4，丢的两句补进 B2 |

## 台词写法（一句只一个意思，关键词放句首）

坏的，逗号连了两个意思，头尾都可能丢：
```
[主角 A]：“[你的台词前半截]，[你的台词后半截]。”（只说了前半截）
[主角 A]：“[关键词][你的台词后半截]！”（丢了句首的关键词）
[主角 B]：“[你的台词前半截]，[你的台词后半截]。”（整截后半截没说）
```

好的，拆成两句短的，或改成一句，关键词放句首：
```
[主角 A]：“[前半截]。”
[主角 A]：“[后半截]。”（拆成两段说，或挪到下一段补）
```

### 填好的例子：《魔法学院》

坏的：
```
沈青：“算了，你越帮越忙。”（只说了“算了”）
顾迟：“那声音越来越近了！”（丢了句首的“那声音”）
沈青：“禁制厅的人来了，你先别说。”（整截“你先别说”没说）
```

好的：
```
沈青：“算了。”
顾迟：“你越帮越忙。”（拆成两段说，或挪到下一段补）
顾迟：“那声音越来越近了！”（关键词“那声音”在句首还是丢了就拆句）
```

## 六段式提示词（每段一段）

```
[时长/画幅] 10 秒，[你的画幅，例如 16:9，横屏]
[风格锁定] [你的风格行，不超过 25 个词]
[一句话场景] [你的场景一句话]
人物：[主角 A：年龄、头发、肤色、衣服、随身道具、表情、姿态]。[主角 B：同上。]
场景：[你的场景，例如地点、建筑、光线、氛围]。
剧情/节拍：0-2 秒：…… 2-5 秒：…… 5-10 秒：……
镜头语言：[你的镜头，例如开场特写，后拉成中景，手持感很轻，稳定，不跳切。]
声音：[你的声音，例如环境音、动作音效、音乐]。
对白语言：[你的语言，例如简体中文，普通话]。
对白：[主角 B]：“[你的台词]。”
限制：不要换脸，不要衣服变形，不要手指畸形，不要粒子爆炸，不要满屏发光，不要居中大标题，不要渐变底。
```

### 填好的例子：《魔法学院》

```
[时长/画幅] 10 秒，16:9，横屏
[风格锁定] Photorealistic live-action film, real actors, NOT animation, NOT anime, NOT ink wash, NOT watercolor, NOT CGI look. Same cold-grey light, same faces, same robes as the previous segment.
[一句话场景] 冷灰色清晨，魔法学院石廊，先特写魔杖尖，再拉开看到练习厅。
人物：Gu Chi: 17-year-old boy, messy black hair, pale skin, dark blue academy robe with thin copper trim, white shirt underneath, holding a plain wooden wand, nervous expression, hunched shoulders. Shen Qing: 17-year-old girl, long black hair in a low ponytail, dark blue academy robe with thin copper trim, calm expression, carrying a brown leather notebook with a burnt black corner.
场景：西式魔法学院，石头走廊，拱窗，铜灯，冷灰晨光，空气里有薄雾。
剧情/节拍：0-2 秒：特写魔杖尖…… 2-5 秒：拉开…… 5-10 秒：……
镜头语言：开场特写，后拉成中景，手持感很轻，稳定，不跳切。
声音：走廊脚步声，轻微的火星噼啪声，轻音乐，120 BPM。
对白语言：简体中文，普通话。
对白：沈青：“顾迟，慢点念，按口诀来。”
限制：不要换脸，不要衣服变形，不要手指畸形，不要粒子爆炸，不要满屏发光，不要居中大标题，不要渐变底。
```

## 导演思路清单（开工前先写 3 行）

```
钩子备选：
1. [你的钩子 1，例如特写关键道具]
2. [你的钩子 2，例如一句台词]
3. [你的钩子 3，例如场景先亮再出人]
镜头备选：
1. [你的镜头 1，例如特写开场，后拉成中景]
2. [你的镜头 2，例如过肩拍]
3. [你的镜头 3，例如低角度拍，显高大]
情绪节奏：[你的情绪节奏，例如前半段紧张，后半段松一口气]，[你的高潮/亮点只出现一次，留在最后]。
```

### 填好的例子：《魔法学院》

```
钩子备选：
1. 特写魔杖尖，一粒火星跳
2. 沈青一句“顾迟，慢点念”
3. 禁制符文墙先亮，再出人
镜头备选：
1. 特写开场，后拉成中景
2. 过肩拍沈青，看顾迟
3. 低角度拍石廊，显高大
情绪节奏：前半段紧张，后半段松一口气，剑气只出现一次，留在最后。
```

## 中间帧怎么挑（续拍用）

- 先排除：错脸、模糊脸、服装变形、手指、道具穿帮、说话半句。
- 再比较：脸能不能认人；服装和肢体能不能定位；背景有没有锚点；
  景别给后续动作留没留空间；姿势能不能作为静态起点。
- 不要默认尾帧，不要固定第 5 秒。选脸、衣服、手、背景、动作都清楚的那一帧。
- 记下索引 k、时间戳、前段取出边界 k+1、为什么选它。

## 检查表 check.json（按实际成片改数字）

```json
{
  "width": [你的宽，例如 1280],
  "height": [你的高，例如 720],
  "fps": [你的帧率，例如 24],
  "duration": [你的最终时长，例如 174.6],
  "duration_tol": 0.5,
  "lufs": -16,
  "lufs_tol": 3.0,
  "true_peak_max": -1.0,
  "max_silence_s": 0.6,
  "no_black_frames": true,
  "max_frozen_s": 1.0,
  "loop": false,
  "max_size_mb": 100,
  "checkpoints": [],
  "expect_text": [{"t": [你的关键文字出现的时间，例如 173.0], "contains": "[你的关键文字，例如“禁制未合”]"}]
}
```

注意：总时长 = 各段相加 − 接点数 × 0.3（叠化吃的）。
duration 要写实测的最终时长，不要写各段相加的理论时长。
文字检查需要 tesseract，没装就别写 expect_text；
装好后[你的关键文字]在指定时间必须能 OCR 读出来。
结尾故意黑下去的画面不算黑帧毛病，写进检查日志里说明。

### 填好的例子：《魔法学院》180 秒 v4 终版

```json
{
  "width": 1280,
  "height": 720,
  "fps": 24,
  "duration": 174.6,
  "duration_tol": 0.5,
  "lufs": -16,
  "lufs_tol": 3.0,
  "true_peak_max": -1.0,
  "max_silence_s": 0.6,
  "no_black_frames": true,
  "max_frozen_s": 1.0,
  "loop": false,
  "max_size_mb": 100,
  "checkpoints": [],
  "expect_text": [{"t": 173.0, "contains": "禁制未合"}]
}
```

18 段 × 10 秒、17 个接点各叠化 0.3 秒是 180 − 5.1 = 174.9 秒，
再加 0.8 秒冻帧尾巴、截掉片尾黑垫，实测 174.6 秒。

## 音量两遍压（真峰值修法）

第一遍只量，不压，记下 input_tp：

```
ffmpeg -i 成片.mp4 -vn -af "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json" -f null -
```

第二遍用两遍模式，目标 TP 设 -3（AAC 编码会把峰值顶上去约 1 分贝）：

```
ffmpeg -i 成片.mp4 -af "loudnorm=I=-16:TP=-3.0:LRA=11:measured_I=<第一遍的 input_i>:measured_TP=<第一遍的 input_tp>:measured_LRA=<第一遍的 input_lra>:measured_thresh=<第一遍的 input_thresh>:offset=0.00:linear=true" -c:v copy -c:a aac -b:a 192k 成片-final.mp4
```

再量一遍确认 input_tp 到 -1 以下。只压一遍量出来会是 +0.4，过不了。

## 字幕烧录

只烧没有自带字幕的段，烧之前先把对好的 SRT 里属于自带字幕段的句删掉。

```
ffmpeg -i 成片-loudnorm.mp4 -vf "subtitles=字幕-corrected.srt:force_style='Fontname=Noto Sans CJK SC,Fontsize=26,PrimaryColour=&HFFFFFF,OutlineColour=&H000000,BorderStyle=1,Outline=2,Shadow=0,Alignment=2,MarginV=28'" -c:a copy 成片-subs.mp4
```
