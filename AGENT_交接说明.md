# 交接说明（给后续接手训练的 agent 看）

> 这份文件解释「这个文件夹为什么长这样」，以及「你接手后应该怎么改、怎么同步、怎么提交」。
> 面向 agent，不面向最终用户。读完再动手。

---

## 一、这个文件夹为什么会变成这样

hawk-eye 是一个内容分析编码 Skill。2026-12-19 它在「书生·端砚」平台上发布skill 时，被审核驳回过三轮，因此留下了几个平行的版本目录和一个 git 仓库。现状如下：

| 位置 | 是什么 | 状态 |
|---|---|---|
| `hawk-eye/`（本目录，主干工作区） | 日常开发与部署的唯一入口 | ✅ 可部署，git 分支 `main` |
| `hawk-eye-提交版-20261219-1534/` | 第一个提交版快照 | ⛔ 仅留痕，含早期测试样本表述，**勿部署/勿外发** |
| `hawk-eye-提交版-20261219-1541/` | 最终成功发布版快照 | ✅ 与 `main` 内容等价，git 分支 `submission-1541` |

三轮驳回与处理（按时间）：

1. `.git/index` 被判为「二进制伪装成文本」→ 把 `.git` 临时移出，最后又放回本目录（即现在的 `.git/`）。
2. `corpus/dual_run_input_20.md` 含新闻全文，被判「不适合公开发布」→ `corpus/` 整个移出部署包；它本来就在 `.gitignore` 里，从不进 git。
3. `references/samples_from_papers.md` 含「疑似涉政敏感内容」→ 改写测试样本措辞（P05/P06/P07/P08 等），把政治对立表述换成中性表述，但**保留全部测试结构与规则字段**（主码/归属/应命中规则/挑战状态一字未动）。

因此形成了三个平行目录 + 一个 git 仓库。它们在 git 层面只有 **2 个文件** 的差别（`references/rules.md`、`references/samples_from_papers.md` 的敏感词改写），其余一致；`corpus/`、`runs/` 因 `.gitignore` 从未进过 git。

**一句话**：`hawk-eye/` 是主干，`1534` 是历史驳回版，`1541` 是发布版；主干和 1541 内容相同，二选一部署即可。

---

## 二、git 分支结构（别搞混）

```
main              ← 主干，日常在这里改，可部署
submission-1541   ← 与 main 指向同一 commit，发布版别名
submission-1534   ← 历史快照，含早期表述，勿部署
```

在本地用 `git branch -vv` 核对。判断规则：

- `main` 与 `submission-1541` 应当**永远指向同一个 commit**。
- 任何改动都先落在 `main`，再让 `submission-1541` 跟上来（见下）。
- `submission-1534` 是冻结的历史，不要动它、不要基于它开发。

---

## 三、训练 / 编辑流程（重点：同时更新主干和最新分支）

你接手后要改 skill（改规则、改码表、改测试样本等），**只对主干工作区 `hawk-eye/` 动手**，然后按下面固定流程走，保证主干和最新分支一致、每一步都可追溯。

### 第 0 步：确认起点干净

```bash
cd hawk-eye
git status --short          # 应为空
git branch -vv              # main 与 submission-1541 应指向同一 commit
```

### 第 1 步：只改主干工作区

- 编辑 `SKILL.md`、`references/*.md`、`CHANGELOG.md` 等。
- 不碰 `submission-1534`。
- 不新增任何真实语料全文：`corpus/` 已在 `.gitignore`，不要 `git add -f` 它。

### 第 2 步：commit，署名到 agent-模型

每个逻辑改动一个 commit，提交信息必须带 `Editor:` 行，写清是哪个 agent 的哪个模型：

```bash
git add <改动的文件>
git commit -m "feat(rules): 新增 R16 归属判定" -m "Editor: WorkBuddy-混元"
```

约定（见 README「贡献约定」）：`Editor: <agent>-<模型名>`。本次整理由 `WorkBuddy-混元` 完成；你换模型就把名字换掉，例如 `Editor: 书生·端砚-DeepSeek-v4.1`。**不要省略署名**——这是本仓库的硬约定。

### 第 3 步：让最新分支跟上主干

改完 commit 后，把 `submission-1541` 快进到 `main` 的同一 commit：

```bash
git branch -f submission-1541 main
```

这样 `main` 与 `submission-1541` 再次指向同一 commit，「二选一部署」依然成立。

> 如果这次改动是**面向公开发布**的（要重新上架平台），把主干工作区整个复制成新的 `hawk-eye-提交版-<时间戳>` 目录作为快照，再提交；否则只更新 git 分支即可。

### 第 4 步：验收后再 push

本地全部完成、逐项核对无误后才 push（见下节验收清单）。push 是两个分支一起推：

```bash
git push origin main submission-1541
```

`submission-1534` 是历史快照，**不 push**（它在远端不存在也无所谓；若需保留远端历史另行决定）。

---

## 四、提交/发布前的验收清单

逐项打勾，全部通过才算「人工验收无误」：

- [ ] `git status --short` 为空，无未提交改动。
- [ ] `git branch -vv` 显示 `main` 与 `submission-1541` 同一 commit。
- [ ] 每个新 commit 的 `git log -1` 都带 `Editor:` 署名行。
- [ ] 全目录无二进制文件（审核曾因 `.git/index` 驳回）。
- [ ] 全目录无真实语料全文、无 `corpus/` 内容进入部署包。
- [ ] `references/samples_from_papers.md`、`references/rules.md` 无涉政敏感表述（当年被点名的词：叛徒/可耻/忘恩负义/人类命运共同体/中华崛起/西方媒体/谷爱凌/全红婵/Bellingcat）。
- [ ] 测试结构完整：P01–P12 共 22 处编号、4 个章节、R1/R5/R9 等规则字段齐全。
- [ ] README「部署说明」写明不重复部署、主干或 1541 二选一。

---

## 五、一句话记住

**改主干、带署名、同步 1541、验收后再 push；1534 是历史、别碰别发。**
