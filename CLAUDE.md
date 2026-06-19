# CLAUDE.md

## 项目概述

Agnes AI 是一个 AI 视频生成项目，使用 Agnes AI API 将文本提示词转化为短视频片段（shots），并通过 ffmpeg 合成最终影片。

## 技术栈

- **语言**: Python 3
- **依赖**: `requests`, `python-dotenv`（见 `Agnes AI/requirements.txt`）
- **外部工具**: ffmpeg（视频合并）
- **API**: Agnes AI API (`https://apihub.agnes-ai.com/v1`)

## 目录结构

```
Agnes AI/
├── src/
│   ├── agnes_test.py          # API 连通性测试
│   ├── dragon_boat.py         # 龙舟节视频生成（提交任务）
│   ├── dragon_boat_tasks.json # 任务 ID 记录
│   ├── dragon_boat_results.json # 轮询结果
│   └── video_urls.json        # 视频下载 URL
├── config/
│   └── README.md              # 配置说明
├── agnes-config/
│   └── agnes-config.json      # API 密钥与模型配置
└── videos/                    # 下载的视频素材
    ├── Shot1-Hook.mp4
    ├── Shot2-Story.mp4
    ├── Shot3-VisualFeast.mp4
    └── Shot4-EmotionalHit.mp4
```

### 根目录辅助脚本

| 脚本 | 功能 |
|------|------|
| `gen_dragon_boat.py` | 生成 `dragon_boat.py` 源码 |
| `download_and_merge.py` | 下载视频 + ffmpeg 合并 |
| `poll_videos.py` | 轮询视频生成任务状态 |
| `get_urls.py` | 获取视频下载 URL |
| `retry_shots.py` | 重试失败的 shot |

## 常用命令

```powershell
# 测试 API 连通性
python "Agnes AI/src/agnes_test.py"

# 提交龙舟视频生成任务
python "Agnes AI/src/dragon_boat.py"

# 合并视频
python download_and_merge.py
```

## 编码规范

- 使用 UTF-8 编码，文件头加 `# -*- coding: utf-8 -*-`
- API 配置统一从 `agnes-config.json` 读取
- 视频生成流程：提交任务 → 记录 task_id → 轮询状态 → 获取 URL → 下载 → ffmpeg 合并
