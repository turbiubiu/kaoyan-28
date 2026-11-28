# Kaoyan Math II Bug Tracker CLI (`bugctl.py`)

用于管理考研数学二错题本（默认存放在 `math/mistakes/` 下）的轻量命令行工具，支持从剪贴板快速追加错题、查看待重算清单、标记已完成题目以及提交本地 Git 存档。

---

## 常见命令

### 1. `paste` — 从剪贴板追加错题
读取当前剪贴板（或标准输入）中的 `- [ ]` / `- [x]` 错题条目，追加到 `math/mistakes/` 下的指定章节文件：

```powershell
python tools/bugctl.py paste ch0_Chapte1_function.md
```

### 2. `todo` — 查看待重算错题
列出仍处于未完成（`- [ ]`）状态的错题；指定文件名查看单章，不加文件名则查看全部章节：

```powershell
# 查看指定章节
python tools/bugctl.py todo ch0_Chapte1_function.md

# 查看所有章节的待重算错题
python tools/bugctl.py todo
```

### 3. `done` — 标记错题已完成
闭卷重算做对后，按题号将对应条目从 `- [ ]` 改为 `- [x]`：

```powershell
python tools/bugctl.py done WU-CH01-EX01
```

### 4. `commit` — 提交错题本到本地 Git
仅针对 `math/mistakes/` 目录执行 `git add` 与本地 `git commit`（不会自动推送到远程仓库）：

```powershell
python tools/bugctl.py commit -m "ch01: log Chapter 1 mistakes"
```

### 5. `import-md` — 从本地 Markdown 文件批量合入
当错题条目已经保存在本地 `.md` 文件或目录中时，合入到 `math/mistakes/` 下的目标文件：

```powershell
python tools/bugctl.py import-md path\to\mistakes.md --out ch0_Chapte1_function.md
```

---

## 日常闭环示例

```powershell
# 1. 复制生成的错题 Markdown 后追加进章节文件
python tools/bugctl.py paste ch0_Chapte1_function.md

# 2. 查看待重算题目
python tools/bugctl.py todo ch0_Chapte1_function.md

# 3. 某道题重算通过后消单
python tools/bugctl.py done WU-CH01-EX01

# 4. 阶段性保存进度到本地 Git
python tools/bugctl.py commit -m "ch01: update progress"
```