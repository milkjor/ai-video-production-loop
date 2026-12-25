# AI 视频生产工作流 · AI Video Production Loop

把一个短片想法拆成可拍的镜头，把失败的试片定位到具体秒数。这个中文 Codex Skill 提供 8 个制作模块、可复制的指令、项目单、镜头表和 Python 检查脚本。

**[下载完整 ZIP](https://github.com/milkjor/ai-video-production-loop/archive/refs/heads/main.zip)** · [中文使用手册](GUIDE.md) · [八模块 SOP](ai-video-production-loop/references/SOP.md) · [示例镜头表](ai-video-production-loop/assets/shots.csv)

## 第一次使用

1. 下载并解压 ZIP。在 Codex 中打开能同时看到 `README.md` 和 `ai-video-production-loop` 文件夹的目录。
2. 把下面的指令发给 Codex。第一次试用只做策划，暂时无需连接视频生成服务。
3. 打开生成的镜头表，确认最难的动作和验收标准，再决定是否试拍。双击下载包中的 `GUIDE.html` 可离线浏览 8 个场景并复制指令。

```text
读取 ai-video-production-loop/SKILL.md，策划一支 15 秒、9:16 的原创无对白短片《末班电梯》。
观众起初以为机器人在抢电梯，结尾才发现它在给小清洁车让路。
按模板把项目单、逐镜提示词、镜头表和最高风险镜头的试片单保存到 elevator/v01。
检查镜头表总时长。只生成策划文件，预算为零。
```

### 在多个项目中使用

将解压后的内层 `ai-video-production-loop` 文件夹复制到个人技能目录 `~/.codex/skills/`。Windows 默认位置为 `%USERPROFILE%\.codex\skills\`。确保复制后直接包含 `ai-video-production-loop/SKILL.md`。已有同名技能时先备份本地修改。

新开对话，输入 `$ai-video-production-loop` 并附上任务，例如“检查我给的 S02 短样，只修轮子穿模，保留已通过的机位和造型”。从 GitHub 下载的新版本可用相同方式更新。

## 你可以从哪一步开始？

| 手头的材料 | 使用模块 | 交付内容 |
|---|---|---|
| 一段参考片 | 1 参考片分析 → 2 编剧 | 时间码、审美参考卡、原创故事与节奏表 |
| 已有剧本或角色图 | 3 调度 → 4 提示词 | 镜头表、固定视觉特征、逐镜提示词 |
| 预算有限，先试一镜 | 5 试片 → 6 质检 | 单变量 A/B 测试、通过条件、局部返修单 |
| 已有样片或粗剪 | 6 质检 → 7 剪辑 | 问题时间码、保留项、剪点与复测范围 |
| 系列作品完成一集 | 8 复盘 → 1 参考库 | 版本记录、偏好页、下一集验证题 |

## 示例 · 把 15 秒短片拆成三镜

| 镜号 | 成片位置 | 动作 | 验收重点 |
|---|---|---|---|
| S01 | 0–4 秒 | 机器人冲向电梯 | 观众能看出门即将关闭 |
| S02 | 4–8 秒 | 轮缘挡住感应线，门重新打开 | 先挡线、后开门，轮子没有穿过门板 |
| S03 | 8–15 秒 | 机器人侧退让小清洁车先过 | 静音看也能读懂让路 |

优先测试 S02。如果全片第 6.2 秒门就提前弹开，先看未裁切、未变速的 S02 第 2.2 秒。原片正常就查剪点，原片也出错就只改触发顺序，保留机位与造型。

## 检查镜头表

检查器使用 Python 3 标准库。在解压后的仓库根目录运行以下命令。Windows 也可以把 `python` 换成 `py -3`。

```sh
python -X utf8 ai-video-production-loop/scripts/check_shots.py ai-video-production-loop/assets/shots.csv 15
```

示例应报告 3 镜、主轨连续、总长 15 秒。把 CSV 路径和目标秒数换成你的项目数据。交付前追加 `--delivery`，任何镜头状态未填“通过”或版本路径为空，都会返回非零退出码。示例尚未拍摄，因此会列出三个待验收镜头。

检查器验证表格结构与时间线，版本路径只检查是否填写。实际媒体文件、画面和声音需要另行回放。生成视频需自行配置可用的生成工具，费用由对应服务决定。

## 文件与参考

- [工作流入口](ai-video-production-loop/SKILL.md) 负责按任务选择模块。
- [项目单](ai-video-production-loop/assets/project.md) 记录参考、节奏、提示词、试片、返修与交付。
- [检查脚本](ai-video-production-loop/scripts/check_shots.py) 检查镜号、接缝、总时长和交付状态。
- [SOP 与资料链接](ai-video-production-loop/references/SOP.md) 收录各环节的参考项目与官方文档。外部工具按项目需要选用。
