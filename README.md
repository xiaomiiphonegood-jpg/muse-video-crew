# Muse 视频班组（muse-video-crew）v1

一个 skill 做全部短视频：拆解、改编、审核、提示词、出片、验片，加导演思路。
专为 Muse 设计，通用流程，任何人做任何短视频都能用，不只针对某一个片子。

```mermaid
flowchart LR
    A[① 拆解] --> B[② 改编]
    B --> C[③ 审核]
    C --> D{脚本定稿\n人工卡点}
    D --> E[④ 提示词]
    E --> F{提示词定稿\n人工卡点}
    F --> G[⑤ 出片]
    G --> H[⑥ 验片]
    H -->|没通过，打回重改| E
    H -->|通过| I[交付成片]
```

## 这是什么

把做视频的活拆成 6 个岗位，一条线走完：

1. ① 拆解：看参考，拆手法、场景、人物、台词、前 3 秒钩子
2. ② 改编：改成自己的剧本，落三列分镜表
3. ③ 审核：逐条核对卖点和合规，不过打回重改
4. ④ 提示词：六段式提示词，每段 10 秒
5. ⑤ 出片：每批最多 6 段，定妆图当图片输入锚定脸，快照接动作
6. ⑥ 验片 + 导演：抽帧看画面，跑技术检查，给思路提示

Muse 一个人分饰六岗，按顺序交接，用文件交接，不用建群，不用 @ 机器人。
人只卡两道门：脚本定稿、提示词定稿，点头了再生成，不自动连跑。

v1 是第一个公开发布的版本，在内部打磨的基础上做了通用化：
流程、数字、工具都没变，专属设定全部改成 `[占位符]`，填好的例子放在
`references/templates.md` 后面，完整案例在 `references/cases/`。

## 适合谁

- 用 Muse 做短视频的人：故事片、口播、产品片、生活流都行
- 想让人物脸、衣服、声音在多段视频里保持一致的人
- 想按流程一步步做，不想凭感觉试错的人

不适合：想换模型、想开付费 API、想一键全自动出片的人。这个 skill 只用 Muse，
不换模型、不开付费 API，人要卡两道门。

## 13 步快速开始

不用先读完全文，照着做就有成片：

1. 建项目文件夹，按“开始前备好 4 件套”放好文件
2. 写 `character.md`：按 ⓪ 的五条规矩写，每人一段锁定话 + 定妆图 + 衣服清单，年纪写两遍
3. 主动联网取材：先搜、再记、再学、再做，搜短句、台词、镜头技巧、参考视频
4. 导演先给思路：3 个开头钩子备选、3 种镜头备选、情绪节奏一句话
5. 写三列分镜表：镜头分组 / 画面描述 / 台词口播，每段 10 秒；先写成片脚本、生成任务表、剪辑表三张表
6. 按六段式模板写提示词，每段带风格锁定 + 锁脸段 + 锁音色段 + 禁止项，人物段落原样贴；生成时每段都把定妆图当图片输入
7. 给用户看脚本和提示词，等点头（两道门），再生成
8. 先试跑 2 段：一段动作最大，一段最安静的收尾，过了再批量
9. 每批最多 6 段，快照只接动作连贯，18 段分 3 批；快照约 4 小时过期，链子超过约 2 小时就从定妆图全新生成一段当新链头
10. 每段生成完立刻转录验台词，当场报“听到了几句 / 剧本写了几句”，丢的句写进下一段补；每段抽 3 帧和定妆图比
11. 一条命令出成片：`tools/build_film.py`，接点 0.3 秒叠化，字幕用逐词时间对，片尾留 0.8 秒定格
12. 音量两遍压，真峰值目标设 -3；跑导演质检，9 项里只改没通过的那一项，最多 5 轮
13. 交付时写清楚：成片、每段文件、抽帧结论、哪些要用户终验

关键数字（不要改）：每段 10 秒，每批 6 段，叠化 0.3 秒，每段最多 3 句台词，
真峰值目标 -3，质检 9 项，字幕逐词时间（开始 −0.12 秒，结束 +0.25 秒）。

## 需要什么

- Muse（视频生成）
- ffmpeg（拼接、压音量、烧字幕）：macOS 用 `brew install ffmpeg`，Ubuntu / Debian 用 `sudo apt install ffmpeg`，Windows 去 ffmpeg 官网下载后加进 PATH
- Python 3（跑 `tools/` 里的脚本），依赖一键装：

  ```bash
  pip install -r requirements.txt
  ```

  里面有 `Pillow`、`numpy`、`faster-whisper`、`av`、`imageio-ffmpeg`、`librosa` 这 6 个。文字检查还要 `tesseract`（macOS 用 `brew install tesseract`，Ubuntu 用 `sudo apt install tesseract-ocr`），不装也能跑，只是跳过文字检查。
- 不用换模型，不用开付费 API；Wav2Lip 重对嘴和说话人分辨是可选的，先装一次再用

## 怎么安装到 Muse / 怎么触发使用

1. 把这个仓库下载或克隆下来，把 `muse-video-crew` 文件夹放进 Muse 的自定义 skill 目录（本机一般是 `~/workspace/custom-skills/`），和别的 skill 放一起就行。
2. 装好上面「需要什么」里的 ffmpeg、Python 依赖和 tesseract。
3. 打开 Muse，直接说第一句话，例如：

   > 用 muse-video-crew 帮我做一个 60 秒的短视频，题材是校园魔法故事，主角是两个 17 岁学生。

   Muse 会按 skill 里的 13 步带你走：先备好 4 件套、写人物定稿、联网取材，再写脚本和提示词给你点头，点头了才生成。

也可以直接说“按 muse-video-crew 的流程做视频”，再把你的分镜、人物、台词发给它。

## 工具列表（都在 `tools/` 里）

| 工具 | 干什么 |
|---|---|
| `tools/director.py` | 技术质检，9 项检查循环 |
| `tools/extract_frames.py` | 每段抽 3 帧（2 秒、5 秒、8 秒） |
| `tools/inspect_continuity.py` | 挑中间帧，续拍用 |
| `tools/edit_video.py` | 按帧剪辑，先校验再渲染 |
| `tools/build_film.py` | 一条命令拼片、烧字幕、压响度、跑质检 |
| `tools/transcribe.py` | 逐词转录，验台词 |
| `tools/verify_subs.py` | 字幕和新转录对一遍 |
| `tools/voice_check.py` | 每句基频，查声音串没串 |

常用命令示例（先 `pip install -r requirements.txt`）：

```bash
# 一条命令拼片：按 segments.txt 里的顺序拼，接点 0.3 秒叠化，烧字幕，压响度，跑质检
python3 tools/build_film.py --segments segments.txt --out film.mp4 --srt film-corrected.srt --check check.json --log loop_log.md

# 只看干跑结果，不真的渲染（先核对接点时间对不对）
python3 tools/build_film.py --segments segments.txt --out film.mp4 --dry-run

# 逐词转录一段，验台词（输出 out/a1.json 和 out/a1.srt）
python3 tools/transcribe.py segments/a1.mp4 out/a1
```

`segments.txt` 是一行一个视频路径，按成片顺序写；`transcribe.py` 要用装了 faster-whisper 的 Python 环境跑。

## 文件怎么放

```
muse-video-crew/
  SKILL.md                  # 主文件：13 步、六岗、⓪ 五条规矩、质检、字幕、口型修复
  README.md                 # 本文件
  LICENSE                   # MIT
  skill.yaml                # skill 描述
  requirements.txt          # Python 依赖
  references/
    roles.md                # 六个岗位说明书
    templates.md            # 占位模板 + 填好的例子
    cases/                  # 案例卡，每做完一个项目写一张
  tools/                    # 8 个脚本，见上表
```

项目文件夹固定这样放：

```
workspace/<项目名>/
  shotlist.md            # 原始分镜 / 需求
  character.md           # ⓪ 人物定稿 + 定妆图
  references/materials.md  # ① 联网取材记下的短句和技巧（项目文件夹里的，不是 skill 自身的 references/）
  optimized-prompts.md   # ④ 交出的提示词
  segments/              # ⑤ 交出的每段视频
  <项目>-180s.mp4        # 拼接好的成片
  check.json             # ⑥ 的检查表
  loop_log.md            # ⑥ 的检查日志
  subtitles-<版本>-corrected.srt  # ⑥ 对好的字幕
```

## 案例

完整案例卡在 `references/cases/`：

- `magic-academy-ep01.md`：《魔法学院 EP01》180 秒，18 段，3 批，v4 终版 174.6 秒，质检 9/9
- `magic-academy-v4-batch1.md`：v4 第一批 6 段，一次过 4 段，重做 2 段，重做率 33%，第二批 6/6 一次过

每做完一个项目，按 5 行格式写一张自己的案例卡：哪里好了、哪里偏了、怎么修的、下次改什么。

## 许可证

MIT，见 `LICENSE`。

## 诚实说明

- 图片锚定能大幅改善换脸，但不是 100%：每段都把定妆图当图片输入，实测脸稳住了，
  但还要每段抽 3 帧和定妆图比，对不上就重做那一段。不要承诺“脸一定不会变”。
- 口型和动态要人眼终验：工具看不见、听不见口型和动态细节，没验过的要明说，
  交用户终验，不要编“口型对上了”。
- Wav2Lip 只限研究和个人用，README 禁止商用；发给别人用要写明这一点。

## English summary

muse-video-crew is a single skill for making short videos with Muse: six roles in one
pipeline (breakdown, adaptation, review, prompts, generation, QC + director notes),
with character lock, image anchoring, word-level subtitles and a 9-check technical QC.
It is a generic workflow for any short video, not tied to one project. Follow the
13-step quick start in SKILL.md. MIT licensed.

欢迎大家收藏，觉得有用就点个 Star

If you find it useful, please star it.
