# 苍穹外卖项目 · Gitee 版本管理

> 来源：AI 整理

> 本文说明如何在 IntelliJ IDEA 中使用 Git + Gitee 管理「苍穹外卖」项目的代码版本，覆盖从零接入、日常迭代、分支与回滚、故障排查的完整流程。

## 0. 文档信息

| 项目 | 内容 |
| --- | --- |
| 适用对象 | 苍穹外卖（Spring Boot + Maven 后端 / 前后端分离）项目 |
| 前置条件 | 已安装 Git 2.x 与 IntelliJ IDEA；有 Gitee 账号 |
| 验证环境 | Windows + Git 2.40.1.windows.1 + IDEA（Git 集成 + Gitee 插件） |
| 阅读收益 | 能独立完成「本地写代码 → 提交 → 推送到 Gitee → 拉取他人改动」的闭环 |

**修订记录**

| 版本 | 变更 |
| --- | --- |
| v1 | 原始笔记：3 条要点 |
| v2 | 重写为技术文档；**纠正**原第 1 条错误（Gitee 不是 GitHub 推出的）；补充术语、流程、排错与验收清单 |

---

## 1. 先纠正一个事实

| 原始表述 | 正确表述 |
| --- | --- |
| 「Gitee 是 GitHub 推出的远程代码仓库」 | Gitee（码云）由**开源中国（OSChina）**运营，与 GitHub 是两家独立公司的产品，底层同样基于 Git |

两者关系是「同协议、不同平台」：

- **Git**：分布式版本控制工具，运行在本地，负责记录版本历史。
- **Gitee**：代码托管平台，负责存放 Git 仓库的**远程副本**，并提供协作功能（Pull Request、Issue、Release）。
- 因此同一份代码可以同时推送到 Gitee 与 GitHub，只需配置两个远程地址。

选择 Gitee 的现实理由：国内网络访问稳定，克隆/推送速度明显优于 GitHub。

---

## 2. 核心概念（先看懂这张图，再动手）

```
工作区            暂存区            本地仓库            远程仓库
(磁盘上的代码)    (Index)          (.git 目录)         (Gitee)
     |               |                 |                   |
     |--- git add -->|                 |                   |
     |               |-- git commit -->|                   |
     |               |                 |--- git push ----->|
     |               |                 |<-- git fetch -----|
     |<---------- git pull = fetch + merge --------------- |
```

四个区域的对应关系，以及 IDEA 中的操作入口：

| 区域 | 含义 | 命令 | IDEA 入口 |
| --- | --- | --- | --- |
| 工作区 | 你正在编辑的文件 | — | 编辑器中直接改 |
| 暂存区 | 本次提交要包含的改动 | `git add <file>` | Commit 窗口中**勾选**文件 |
| 本地仓库 | 本机保存的版本历史 | `git commit -m "..."` | Commit 按钮 |
| 远程仓库 | Gitee 上的副本 | `git push` | `Ctrl+Shift+K` / Git → Push |

关键区分（最容易混淆的两组）：

- **`commit` 与 `push`**：commit 只写入本地历史，Gitee 上看不到；必须 push 之后远程才有这条记录。
- **`fetch` 与 `pull`**：fetch 只把远程更新下载到本地仓库，**不改动你的工作区**；pull = fetch + merge，会直接改动工作区，可能产生冲突。

**关于「IDEA 集成了 Gitee 的 API」**：需要修正一点——日常的「提交/拉取」走的是标准 Git 协议（HTTPS 或 SSH），并不是 Gitee 的 REST API；Gitee 插件提供的是账号绑定、在 Gitee 上创建仓库、分享项目、克隆、创建 PR 这类**远程操作便利**。理解这一点，排错时才知道该查 Git 配置还是查插件账号。

---

## 3. 环境准备

### 3.1 Gitee 侧

1. 注册并登录 [gitee.com](https://gitee.com)。
2. 生成**私人令牌**（Gitee 已不支持用登录密码做 Git 认证）：
   `设置 → 安全设置 → 私人令牌 → 生成新令牌`，至少勾选 `projects` 权限，**立即复制保存**（只显示一次）。
3. 建议为学习项目创建**私有仓库**：注意个人账号下所有私有仓库的协作人数合计上限为 5 人（公有仓库不限）。
4. 记录仓库容量限制，避免中途踩坑（社区版，据 [Gitee 产品配额说明](https://help.gitee.com/questions/Gitee%E4%BA%A7%E5%93%81%E9%85%8D%E9%A2%9D%E8%AF%B4%E6%98%8E)）：

   | 配额项 | 社区版上限 |
   | --- | --- |
   | Git 单仓库容量 | 500 MB |
   | 单文件大小 | 50 MB |
   | 用户总仓库容量 | 5 GB |
   | 仓库数量 | 1000 个（公私有不限） |

   > 结论：**绝不要把 `target/`、`node_modules/`、`.jar`、视频等二进制文件提交进仓库**，否则很快撞上限额并导致推拉被锁定。

### 3.2 IDEA 侧

1. 安装插件：`Settings → Plugins → Marketplace` 搜索 **Gitee** 并安装，重启 IDE。
   （新版 IDEA 不再内置该插件，必须手动安装；若菜单里看不到 Gitee，先查这里。）
2. 绑定账号：`Settings → Version Control → Gitee → Add Account`。
   - 优先使用 **OAuth 登录**（浏览器一键授权，免管理令牌）；
   - 若只能手动填写，用户名填 Gitee 用户名，密码填上一步的**私人令牌**，不是登录密码。
3. 确认 Git 可用：`Settings → Version Control → Git`，`Path to Git executable` 应通过 Test 检测（如 `git.exe`）。

**验证**：`Settings → Version Control → Gitee` 中显示已登录账号，且无红色报错。

---

## 4. 首次接入：把本地项目推上 Gitee

### 4.1 先写 `.gitignore`（顺序很重要）

必须在**第一次 commit 之前**创建，否则 `target/`、`.idea/` 会被提交，之后清理要麻烦得多。

在项目根目录新建 `.gitignore`：

```gitignore
# ---------- 构建产物 ----------
target/
build/
out/
dist/
*.class
*.jar
*.war

# ---------- 前端（npm / Vite） ----------
node_modules/
dist/
.vite/
npm-debug.log*
yarn-error.log*
pnpm-debug.log*

# ---------- IDE ----------
.idea/
*.iml
*.ipr
*.iws
.vscode/
*.swp

# ---------- 日志与系统文件 ----------
logs/
*.log
*.tmp
.DS_Store
Thumbs.db

# ---------- 敏感配置（数据库 / Redis 密码） ----------
**/application-dev.yml
**/application-local.yml
```

> **安全提示**：苍穹外卖的 `application-dev.yml` 里通常写着 MySQL、Redis、OSS 的真实密码。这类凭证一旦推送到远程，即使后续删除文件，**历史提交中仍然可以查到**。正确做法：忽略该文件，另提交一份 `application-dev.yml.example`（值留空）作为模板，并在 README 说明如何填写。

### 4.2 创建仓库并推送

任选一种方式：

**方式 A：在 IDEA 中一步完成（推荐首次使用）**

1. 菜单 `VCS → Import into Version Control → Share Project on Gitee`。
2. 填写仓库名（如 `sky-take-out`）、描述，选择**私有**。
3. 在随后弹出的 Commit 窗口中填写提交信息，点击 **Add**（或 Push）。

**方式 B：先建远程仓库，再关联本地**

1. Gitee 网页 `新建仓库`：**不要**勾选「使用 Readme 初始化仓库」，避免产生无关历史（若已勾选，见第 8 节问题 3）。
2. IDEA 中 `VCS → Enable Version Control Integration → Git`，或终端执行：

```bash
git init
git remote add origin https://gitee.com/<用户名>/sky-take-out.git
git add .
git commit -m "chore: 初始化苍穹外卖项目"
git branch -M main
git push -u origin main
```

**首推验证清单**：

- [ ] 终端 `git remote -v` 输出 `origin` 指向 `gitee.com/<用户名>/sky-take-out`
- [ ] Gitee 网页仓库首页能看到刚才的提交信息
- [ ] 远程文件列表中**没有** `target/`、`.idea/`、`*.iml`
- [ ] 远程文件列表中**没有** `application-dev.yml`

---

## 5. 日常迭代工作流

### 5.1 标准四步（每次写完一小块功能就做一次）

| 步骤 | 操作 | IDEA | 命令 |
| --- | --- | --- | --- |
| 1. 拉取 | 同步他人改动，避免冲突 | `Ctrl+T`（Update Project） | `git pull` |
| 2. 暂存 | 只勾选本次相关的文件 | Commit 窗口勾选框 | `git add <file>` |
| 3. 提交 | 写清提交信息 | Commit 按钮 | `git commit -m "..."` |
| 4. 推送 | 同步到 Gitee | `Ctrl+Shift+K` | `git push` |

要点：

- **拉取放在最前面**，改代码之前先同步；「先拉后推」能消除绝大多数 `push rejected`。
- **提交粒度要小**：一个功能点一次提交，而不是攒一整天。回滚时才能精确撤销。
- **勾选而非全选**：`Commit` 窗口的文件列表要逐个确认，避免把调试用的临时改动一起提交。

### 5.2 提交信息规范（Conventional Commits）

格式：`<类型>(<范围>): <简短描述>`

| 类型 | 用途 | 苍穹外卖示例 |
| --- | --- | --- |
| `feat` | 新功能 | `feat(employee): 新增员工分页查询接口` |
| `fix` | 修缺陷 | `fix(order): 修复订单状态并发更新丢失` |
| `docs` | 文档 | `docs(readme): 补充 Redis 配置说明` |
| `refactor` | 重构（不改行为） | `refactor(controller): 抽取统一返回结果封装` |
| `perf` | 性能优化 | `perf(dish): 为分类查询增加缓存` |
| `test` | 测试 | `test(user): 补充登录单元测试` |
| `chore` | 构建/依赖/杂项 | `chore(maven): 升级 Spring Boot 版本` |

**反面示例**：`update`、`修改`、`111`、`提交一下`——三个月后无法从历史中定位任何东西。

### 5.3 分支策略（单人学习项目可简化）

```
main   ──●────────────●────────────●──►   只放能跑通的版本，打 Tag 发布
          \          /              /
dev        ●───●───●──────────────●──►   集成分支，日常开发合到这里
              \  /      \        /
feature/xxx    ●─●        ●──────●        单个功能，从 dev 切出，完成合回 dev
hotfix/xxx                                线上紧急修复，从 main 切出，合回 main + dev
```

- 分支命名：`feature/employee-crud`、`fix/order-status`、`hotfix/login-npe`。
- 单人开发最小可用方案：`main` + 需要时临时开 `feature/*`；但**不要把 `main` 当草稿本**，保证 `main` 任意一点都能启动。
- 合并到 `main` 前建议在 Gitee 上发 Pull Request 自查一次 diff（即使只有自己，也是一次代码复习）。

---

## 6. 版本发布与标记

每完成一个阶段（如「完成订单模块」），打一个附注标签，方便随时回到可运行的里程碑：

```bash
git tag -a v1.0 -m "完成菜单管理与员工管理模块"
git push origin v1.0          # 推送单个标签
git push origin --tags        # 推送全部标签
```

IDEA：`Git → New Tag`，勾选推送到远程。

之后可在 Gitee 网页基于该 Tag 创建 **Release**，写明本版本包含的功能与已知问题——这既是学习记录，也是向别人展示项目进度最直接的方式。

查看与切换：

```bash
git tag                       # 列出所有标签
git checkout v1.0             # 切换到该版本（只读检查）
git checkout main             # 看完切回来
```

---

## 7. 撤销与回滚对照表（按场景选命令，别背命令）

| 场景 | 命令 | IDEA 操作 | 是否改写历史 | 风险 |
| --- | --- | --- | --- | --- |
| 放弃某文件未暂存的修改 | `git restore <file>` | 右键文件 → Git → Rollback | 否 | 改动**永久丢失** |
| 把文件移出暂存区（保留改动） | `git restore --staged <file>` | Commit 窗口取消勾选 | 否 | 无 |
| 修改最后一次提交的信息/内容 | `git commit --amend` | Commit 窗口勾选 `Amend` | 是 | **仅未推送时安全** |
| 撤销一个已推送的提交（保留历史） | `git revert <sha>` | 右键提交 → Revert Commit | 否（生成反向提交） | 无，共享分支首选 |
| 撤销本地未推送的提交，保留改动 | `git reset --soft HEAD~1` | Git → Reset Current Branch，选 Soft | 是 | 仅本地安全 |
| 彻底回退到某提交，丢弃其后改动 | `git reset --hard <sha>` | 同上，选 Hard | 是 | **危险**，未推送改动物理消失 |
| 误删分支/提交后找回 | `git reflog` | Git → Show Reflog | 否 | 无 |
| 临时保存未完成改动 | `git stash` / `git stash pop` | Git → Uncommitted Changes → Stash | 否 | 注意 pop 时可能冲突 |

**一条铁律**：只要提交已经 push 到共享分支，就只用 `revert`，不要用 `reset`。

---

## 8. 故障排查表

| # | 现象 | 原因 | 处理 | 验证方式 |
| --- | --- | --- | --- | --- |
| 1 | `Authentication failed` / `403` | Gitee 不支持账号密码认证；令牌过期或权限不足 | 用**私人令牌**作为密码，或改用 OAuth / SSH | `git ls-remote origin` 能列出引用 |
| 2 | `! [rejected] ... (non-fast-forward)` | 远程有你本地没有的提交 | 先 `git pull`（或 Update Project），解决冲突后再 push | `git status` 显示 `up to date` |
| 3 | `fatal: refusing to merge unrelated histories` | 远程仓库初始化过 README，与本地历史无共同祖先 | `git pull origin main --allow-unrelated-histories` | 能正常合并并 push |
| 4 | `.gitignore` 写了却不生效 | 文件**已被跟踪**，忽略规则只对新文件有效 | `git rm -r --cached target .idea`，再 commit | `git status` 不再出现这些目录 |
| 5 | 不确定某文件为何被忽略 | 规则来源不明 | `git check-ignore -v <路径>` 打印命中的规则 | 输出具体 `.gitignore` 行号 |
| 6 | push 被拒，提示文件/仓库超限 | 提交了大文件或二进制产物，超出 50 MB / 500 MB | 从历史中移除（`git filter-repo` 或 BFG），参考 [仓库体积过大如何减小](https://help.gitee.com/repository/base/%E4%BB%93%E5%BA%93%E4%BD%93%E7%A7%AF%E8%BF%87%E5%A4%A7%EF%BC%8C%E5%A6%82%E4%BD%95%E5%87%8F%E5%B0%8F) | 仓库设置页体积回落至配额内 |
| 7 | 警告 `LF will be replaced by CRLF` | Windows 与 Linux 换行符差异 | `git config --global core.autocrlf true`，或在仓库加 `.gitattributes` | 警告消失，diff 不再整文件变动 |
| 8 | 中文文件名显示为 `\346\226\207...` | Git 默认对非 ASCII 路径转义 | `git config --global core.quotepath false` | `git status` 正常显示中文 |
| 9 | 提交信息中文乱码 | 编码配置缺失 | `git config --global i18n.commitEncoding utf-8`；`git config --global i18n.logOutputEncoding utf-8` | `git log` 中文正常 |
| 10 | IDEA 里找不到 Gitee 菜单 | 插件未安装/未启用，或未重启 | `Settings → Plugins` 安装 Gitee 后重启 IDE | 菜单 `VCS → Import into Version Control` 出现 Gitee 项 |
| 11 | 推送/克隆超时 | 网络或代理问题 | 配置代理，或改用 SSH 通道 | `ssh -T git@gitee.com` 返回欢迎信息 |

**SSH 通道配置（一次性，免去反复输令牌）**：

```bash
ssh-keygen -t ed25519 -C "你的邮箱"        # 一路回车，默认路径 ~/.ssh/id_ed25519
cat ~/.ssh/id_ed25519.pub                  # 复制全部内容
# Gitee → 设置 → 安全设置 → SSH 公钥 → 粘贴保存
ssh -T git@gitee.com                       # 验证：返回欢迎信息即为成功
git remote set-url origin git@gitee.com:<用户名>/sky-take-out.git
```

---

## 9. 冲突处理

冲突的产生条件是：**你和远程修改了同一个文件的同一处**。Git 无法替你判断哪边正确，必须人工决定。

**处理流程（IDEA）**：

1. `Ctrl+T` 拉取时报冲突 → 点击 **Merge**。
2. 打开三窗格合并工具：左＝你的版本，右＝远程版本，中间＝合并结果。
3. 对每个冲突块点 `>>` / `<<` 采纳一侧，或手工编辑中间窗格。
4. 全部处理完点 **Apply**，随后 commit 这次合并，再 push。

**命令行下的冲突标记**：

```
<<<<<<< HEAD
    本地这一侧的代码
=======
    远程那一侧的代码
>>>>>>> origin/main
```

处理完必须删除 `<<<<<<<`、`=======`、`>>>>>>>` 三行，然后在 IDEA 中确认文件没有红色标记。

**预防手段**（比解决更重要）：

- 开始写代码前先 pull；写完一个功能点立刻 push，缩短分叉时间。
- 按模块分工（如一人负责员工管理、一人负责订单），减少同文件并发修改。
- 大改动前开独立分支，减小冲突面。

---

## 10. 验收清单（做完这些，说明版本管理闭环已跑通）

- [ ] `git remote -v` 显示 `origin` 指向 Gitee 仓库
- [ ] `git status` 输出 `nothing to commit, working tree clean`
- [ ] 随意修改一个文件 → 在 IDEA 中变蓝（已修改）→ commit → push → Gitee 网页 1 分钟内可见该提交
- [ ] `git log --oneline -5` 的提交列表与 Gitee 提交历史一致
- [ ] 远程仓库中不存在 `target/`、`.idea/`、`*.iml`、`application-dev.yml`
- [ ] 至少打过 1 个 Tag（如 `v1.0`），且 Gitee 上能看到该 Release
- [ ] 完成一次「故意制造冲突 → 解决 → push」的演练
- [ ] 用 `git revert` 撤销过一次已推送的提交，并确认 Gitee 历史完整保留

---

## 11. 速查卡

```bash
# 状态与历史
git status                     # 当前改动状态
git log --oneline --graph -10  # 最近 10 条，带分支图
git diff                       # 工作区 vs 暂存区
git diff --staged              # 暂存区 vs 本地仓库

# 提交与推送
git add <file>                 # 暂存指定文件
git commit -m "feat(x): ..."   # 提交
git push                       # 推送到远程
git pull --rebase              # 拉取并把本地提交叠到最新之上（历史更整洁）

# 分支
git switch -c feature/xxx      # 新建并切到分支
git switch main                # 切回 main
git merge feature/xxx          # 合并分支
git branch -d feature/xxx      # 删除已合并的本地分支

# 远程
git remote -v                  # 查看远程地址
git fetch --prune              # 拉取并清理已删除的远程分支引用
```

---

## 12. 参考资料

- [Gitee 产品配额说明](https://help.gitee.com/questions/Gitee%E4%BA%A7%E5%93%81%E9%85%8D%E9%A2%9D%E8%AF%B4%E6%98%8E)
- [Gitee 帮助中心 · 仓库体积过大如何减小](https://help.gitee.com/repository/base/%E4%BB%93%E5%BA%93%E4%BD%93%E7%A7%AF%E8%BF%87%E5%A4%A7%EF%BC%8C%E5%A6%82%E4%BD%95%E5%87%8F%E5%B0%8F)
- [Pro Git 中文版（Git 官方书）](https://git-scm.com/book/zh/v2)
- [Conventional Commits 提交信息规范](https://www.conventionalcommits.org/zh-hans/v1.0.0/)
