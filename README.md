# 法律期间管理 Skills

[![GitHub stars](https://img.shields.io/github/stars/SimbaCD/legal-period-manager-skills?style=social)](https://github.com/SimbaCD/legal-period-manager-skills/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/SimbaCD/legal-period-manager-skills?style=social)](https://github.com/SimbaCD/legal-period-manager-skills/forks)

## ⭐ Star History

下面的图来自 Star History，用于展示本仓库 GitHub stars 随时间的变化。新仓库或新项目一开始图表可能比较空，等有 stars 后会自然显示曲线。

<p align="center">
  <a href="https://star-history.com/#SimbaCD/legal-period-manager-skills&Date">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=SimbaCD/legal-period-manager-skills&type=Date&theme=dark" />
      <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=SimbaCD/legal-period-manager-skills&type=Date" />
      <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=SimbaCD/legal-period-manager-skills&type=Date" />
    </picture>
  </a>
</p>

四个轻量级的 AI Skills，帮助法律从业者自动计算和管理案件期限。

## 📋 项目简介

法律工作中的期间管理是一项高频、重复且容易出错的任务。错过答辩期、举证期限或上诉期可能导致严重后果。

这个项目提供了四个 Skills（结构化的 AI 提示词），可以：

- 自动识别法律文书
- 根据现行法律法规计算期间
- 处理节假日顺延等特殊规则
- 生成期间表和待办清单
- 统一管理所有案件的期限

## 🎯 四个 Skills

### 1. 诉讼管家

处理民事诉讼文书，计算诉讼期间。

**适用场景：**

- 收到法院传票、受理通知书
- 收到判决书，需要计算上诉期

**计算期间：**

- 答辩期（15日/30日）
- 举证期限（不少于15日）
- 一审审限（简易3个月/普通6个月）
- 上诉期（判决15日/裁定10日）

**法律依据：**

- 《民事诉讼法》（2023年修正）
- 《最高人民法院关于适用〈中华人民共和国民事诉讼法〉的解释》（2022年修正）
- 《关于民事诉讼证据的若干规定》（2019年修正）

### 2. 执行管家

处理执行文书，管理保全措施期限。

**适用场景：**

- 收到执行通知书
- 收到查封/冻结裁定书
- 管理多个执行案件的保全措施

**计算期间：**

- 冻结银行存款（不超过1年）
- 查封动产（不超过2年）
- 查封不动产（不超过3年）
- 冻结其他财产权（不超过3年）

**特色功能：**

- 到期前30天自动提醒续封/续冻

**法律依据：**

- 《民事诉讼法》（2023年修正）
- 《最高人民法院关于适用〈中华人民共和国民事诉讼法〉的解释》第487条（2022年修正）

### 3. 劳动仲裁管家

处理劳动仲裁文书，计算仲裁期间。

**适用场景：**

- 收到仲裁受理通知书
- 收到开庭通知书
- 收到仲裁裁决书

**计算期间：**

- 仲裁时效（1年）
- 答辩期（10日）
- 仲裁审理期限（45日，可延长15日）
- 起诉期限（15日）

**法律依据：**

- 《中华人民共和国劳动争议调解仲裁法》（2008年施行）
- 《劳动人事争议仲裁办案规则》（2017年施行）
- 《中华人民共和国劳动法》（2018年修正）

### 4. 待办管家

统一管理所有案件的期限，按紧急程度分类展示。

**功能：**

- 查看今日待办
- 已过期警告
- 紧急期限（7天内）
- 近期任务（30天内）
- 统计信息

**使用场景：**

- 每天早上查看当日工作安排
- 检查是否有即将到期或已过期的期限

## 🚀 安装方法

### 方法1：AI Coding 软件（推荐）

适用于 Claude Code、Trae、Cursor 等支持 Skills 的 AI Coding 软件。

**安装步骤：**

1. 本仓库的技能文件结构是：`skills/<技能名>/skill.md`
2. 复制到对应软件的 skills 目录（按你的工具选一种）：

   - **Claude Code（目录结构）**：把整个 `skills/<技能名>/` 目录复制过去

     - macOS/Linux: `~/.claude/skills/<技能名>/skill.md`
     - Windows: `%USERPROFILE%\.claude\skills\<技能名>\skill.md`
   - **Codex CLI（文件结构）**：把 `skill.md` 复制并重命名为 `SKILL.md`

     - macOS/Linux: `~/.codex/skills/<技能名>/SKILL.md`
     - Windows: `%USERPROFILE%\.codex\skills\<技能名>\SKILL.md`
   - **其他工具**：请按该工具的 skills 目录约定自行适配（核心就是把 `skill.md` 放进它能扫描到的位置）。
3. 重启软件或重新加载 skills

### 可选：一键安装脚本

在仓库根目录运行：

- 安装到 Codex CLI：`python scripts/install.py --target codex`
- 安装到 Claude Code：`python scripts/install.py --target claude`

> 脚本会把 `skills/<技能名>/skill.md` 复制到目标目录，并在覆盖前自动备份 `*.bak-时间戳`。

### 方法2：Coze 平台

Coze 版本：暂未上线（后续补链接）。

## 📖 使用方法

### 基本使用流程

1. **处理法律文书**

   - 在 AI Coding 软件中 @ 一份法院文书（传票、通知书等）
   - 输入 "运行诉讼管家"（或执行管家、劳动仲裁管家）
   - 自动生成期间表，保存在文书同一文件夹
2. **查看待办事项**

   - 输入 "运行待办管家"
   - 查看今天要做什么，哪些快到期了

### 输出文件

**本地文件：**

- 在文书所在文件夹生成期间表（Markdown格式）
- 文件名：`[案号]_期间表.md` / `[案号]_保全措施期限表.md` / `[案号]_仲裁期间表.md`

**全局任务中心：**

- 所有期限汇总到 `tasks.json` 文件（JSON 更适合后续自动化/统计/二次开发）
- 待办管家会从 `tasks.json` 读取并按紧急程度分类展示

## ⚠️ 注意事项

1. **仅供参考**：计算结果仅供参考，具体以法院/仲裁委通知为准
2. **提前准备**：涉及重要期限时，建议提前准备，避免临近截止日期
3. **数据安全**：所有数据保存在本地，注意备份
4. **人工审核**：自动计算的期限需要人工审核确认

## 🤝 反馈指南

欢迎提交 Issue 和 Pull Request！

如果你：

- 发现了 bug
- 有改进建议
- 发现法律依据有更新

都欢迎反馈给我。

## 📄 许可证

MIT License

## 🙏 致谢

感谢所有使用和改进这些 Skills 的朋友。

---

**免责声明**：本项目提供的 Skills 仅作为辅助工具，不构成法律意见。使用者应当根据具体情况进行专业判断。

## 📮 关于作者

Base 成都，诉讼律师，探索 AI 在法律工作中的应用。

**公众号：AI歧路花园**

欢迎关注公众号，获取更多法律 AI 相关内容和工具分享。

<div align="center">
  <img src="公众号二维码.jpg" alt="公众号二维码" width="200"/>
  <p>扫码关注公众号</p>
</div>

**联系方式：**

- 公众号：AI歧路花园
- 邮箱：lawyermiradu@gmail.com

欢迎交流。
