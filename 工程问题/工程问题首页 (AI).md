# 工程问题 (AI)

> 来源：AI 整理
> 本目录是开发环境与工具链的排错记录：装环境、跑容器、敲命令时踩过的坑都记在这里，下次遇到先查这里。回到 [[README|知识库导航]]。

## 体系结构

### Docker 与容器部署
- [[部署Docker+RAGFlow+Ollama]]：Docker Desktop + WSL、RAGFlow 本地知识库、Ollama 本地模型。**注意（2026-12-23）：Docker 数据约 34 GB 已永久删除、WSL Ubuntu 已移入回收站，此篇现为历史部署记录，本机环境已不存在，恢复需重新部署。**
- [[docker下载错误]]：镜像拉取失败的排查
- 《如何使用docker部署一个web应用》PDF：Web 应用容器化部署全流程
- [[工程问题/RAG与Obsidian知识库区别 (AI)|RAG 与 Obsidian 知识库区别]]：Obsidian 给人看、RAG 给模型检索，两者配合而非替代

### 网络与同步排错
- [[工程问题/DNS与隧道排错 (AI)|DNS 与隧道排错]]：EasyConnect 后学校域名打不开的定位过程，nslookup 对比 DNS、隧道封装原理；2026-12-24 残留清净、Clash 国内阿里 DNS/国外 Google DNS 分流并开启 TUN
- [[工程问题/Git与Obsidian同步排错 (AI)|Git 与 Obsidian 同步排错]]：克隆时本地代理端口无监听、插件 Stage 与 Commit-and-sync 的区别

### 系统与命令
- [[linux安装]]：Linux 环境搭建
- [[常用CMD命令]]：Windows 命令行常用操作

## 使用方式

- 新踩的坑按“问题 → 原因 → 解法”记一篇，文件名直接写问题本身，方便搜索。
- 与某个项目强绑定的部署问题放进对应项目目录，通用问题放这里。

### AI协作
- [[工程问题/AI协作/个人学习系统 Skill (AI)|个人学习系统 Skill]]：按我的学习习惯执行任务的规则，供别的 AI 上手
- [[工程问题/AI协作/指示promot原件 (AI)|指示promot原件]]：个性化学习指示原句（逐字保留；2026-12-25 新增笔记阅读效果、每条件一图、堆双动画、手写横线、复杂动画、HTML 动画进笔记库）
