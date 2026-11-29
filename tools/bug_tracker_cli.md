# Kaoyan Math II Bug Tracker CLI (`bugctl.py`)

用于管理考研数学二错题本（默认存放在 `math/mistakes/` 下）的轻量命令行工具，支持从剪贴板快速追加错题（自动内容指纹防重 + 题号冲突自动加 `-HHMMSS` 时间戳）、按题号删除或按章清空条目、查看待重算清单、查看隐藏答案与解析、标记已完成题目以及提交本地 Git 存档。

---

## 常见命令

### 1. `paste` — 从剪贴板追加错题
读取当前剪贴板（或标准输入）中的 `- [ ]` / `- [x]` 错题条目（含 `<!-- ANS: ... -->` 或 `<!-- ANS:START ... ANS:END -->` 隐藏答案块），追加到 `math/mistakes/` 下的指定章节文件。遇到内容重复的错题会自动跳过（防止误操作连续执行两次 `paste` 导致双倍重复）；若仅题号冲突则自动附加 `-HHMMSS` 时间戳后缀：

```powershell
python tools/bugctl.py paste ch0_Chapte1_function.md
```

### 2. `todo` — 查看待重算错题
列出仍处于未完成（`- [ ]`）状态的错题（终端输出已做基础数学符号可读化处理）；指定文件名查看单章，不加文件名则查看全部章节：

```powershell
# 查看指定章节
python tools/bugctl.py todo ch0_Chapte1_function.md

# 查看所有章节的待重算错题
python tools/bugctl.py todo

# 按标签过滤或限制显示条数
python tools/bugctl.py todo --tag "#极限" --limit 5
```

### 3. `ans` — 查看隐藏答案与解析
错题默认将最终答案与关键解析存放在 HTML 注释块中，在 VS Code / GitHub 预览时自动隐藏以保证闭卷重算。重算完成后，按题号在终端调出答案与解析进行核对；若需查看复杂公式的完整渲染效果，可配合 `--open` 在 VS Code 中打开对应 `.md` 文件后按 `Ctrl+Shift+V` 预览：

```powershell
# 在所有章节中查找并显示指定题号的答案
python tools/bugctl.py ans WZX-CH02-001-120500

# 可选：限定在指定章节文件中查找
python tools/bugctl.py ans WZX-CH02-001-120500 ch0_Chapte2_limit_of_function.md

# 在 VS Code 中定位打开该题所在的章节文件
python tools/bugctl.py ans WZX-CH02-001-120500 --open
```

### 4. `done` — 标记错题已完成
闭卷重算做对后，按题号将对应条目从 `- [ ]` 改为 `- [x]`（并自动更新重算记录）：

```powershell
python tools/bugctl.py done WZX-CH02-001-120500
```

### 5. `rm` — 删除指定错题或清空章节条目
按题号删除指定章节文件中的单条或多条错题，或使用 `--clear` 清空指定章节文件中的全部错题条目（保留文件顶部标题）：

```powershell
# 删除指定文件里的单条或多条错题
python tools/bugctl.py rm WZX-CH02-001-120500 --file ch0_Chapte2_limit_of_function.md
python tools/bugctl.py rm ID1 ID2 --file ch0_Chapte1_function.md

# 清空指定章节文件中的全部错题条目（保留顶部标题）
python tools/bugctl.py rm --file ch0_Chapte1_function.md --clear
```

### 6. `commit` — 提交错题本到本地 Git
仅针对 `math/mistakes/` 目录执行 `git add` 与本地 `git commit`（不会自动推送到远程仓库）：

```powershell
python tools/bugctl.py commit -m "ch01: log Chapter 1 mistakes"
```

### 7. `import-md` — 从本地 Markdown 文件批量合入
当错题条目已经保存在本地 `.md` 文件或目录中时，合入到 `math/mistakes/` 下的目标文件（同样支持自动内容去重与题号冲突加时间戳）：

```powershell
python tools/bugctl.py import-md path\to\mistakes.md --out ch0_Chapte1_function.md
```

---

## 日常闭环示例

```powershell
# 1. 复制生成的错题 Markdown（含隐藏答案块）后追加进章节文件
python tools/bugctl.py paste ch0_Chapte1_function.md

# 2. 查看待重算题目（或直接打开 .md 预览闭卷重算，答案默认不可见）
python tools/bugctl.py todo ch0_Chapte1_function.md

# 3. 算完后在终端调出答案与解析核对（复杂公式可加 --open 在 VS Code 预览查看）
python tools/bugctl.py ans W