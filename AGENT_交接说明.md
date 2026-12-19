# 交接说明（给后续接手训练的 agent 看）

> 这份文件解释「这个文件夹为什么长这样」，以及「你接手后应该怎么改、怎么同步、怎么提交」。
> 面向 agent，不面向最终用户。读完再动手。
> 注意：本文件在 `submission-1541`（发布版）分支。主干 `main` 保留原版，不含本文件。

---

## 一、这个文件夹为什么会变成这样

hawk-eye 是一个内容分析编码 Skill。2026-12-19 它在「书生·端砚」平台上架时被审核驳回过三轮，因此留下了几个平行的版本目录和一个 git 仓库。现状如下：

| 位置 | 是什么 | 状态 |
|---|---|---|
| `hawk-eye/`（主干工作区） | 日常开发入口，**保留原版** | git 分支 `main`，含原始测试样本表述 |
| `hawk-eye-提交版-20261219-1534/` | 第一个提交版快照 | ⛔ 仅留痕，含早期表述，**勿部署/勿外发** |
| `hawk-eye-提交版-20261219-1541/` | 最终成功发布版快照 | ✅ 干净发布版，git 分支 `submission-1541` |

三轮驳回与处理（按时间）：

1. `.git/index` 被判为「二进制伪装成文本」→ 把 `.git` 临时移出，最后又放回主干目录（即现在的 `hawk-eye/.git/`）。
2. `corpus/dual_run_input_20.md` 含新闻全文，被判「不适合公开发布」→ `corpus/` 整个移出部署包；它本来就在 `.gitignore` 里，从不进 git。
3. `references/samples_from_papers.md` 含「疑似涉政敏感内容」→ 在**发布版**里把测试样本措辞改写为中性表述（P05/P06/P07/P08 等），保留全部测试结构与规则字段（主码/归属/应命中规则/挑战状态一字未动）。

**关键：主干 `main` 没有被改写，仍保留原始表述**——这是刻意保留的，让主干作为开发/回归基线，与干净的发布版分支形成对照。干净版只存在于 `submission-1541` 分支和 `hawk-eye-提交版-20261219-1541/` 目录。

因此形成了三个平行目录 + 一个 git 仓库。它们在 git 层面只有 **2 个文件** 的差别（`references/rules.md`、`references/samples_from_papers.md` 的敏感词改写），其余一致；`corpus/`、`runs/` 因 `.gitignore` 从未进过 git。

---

## 二、git 分支结构（别搞混）

```
main              ← 主干，保留原版（含原始测试样本表述），日常在这里开发
submission-1534   ← 第一提交版历史快照，含早期表述，勿部署
submission-1541   ← 干净发布版，测试样本已中性化，面向公开发布
```

停止点：`main` 和 `submission-1534` 都停在 `b286f37`（原版）；`submission-1541` 在其上多了 2 个 commit（干净 refs + 说明文档）。

判断规则：

- **主干 `main` 保持原版，不要同步成干净版**——否则分支就失去意义（用户明确要求）。
- 干净版只维护在 `submission-1541`。
- `submission-1534` 是冻结的历史，不要动它、不要基于它开发。

---

## 三、训练 / 编辑流程（重点：主干保持原版，改完同步到发布分支）

你接手后要改 skill（改规则、改码表、改测试样本等），**只对主干工作区 `hawk-eye/` 动手**，然后按下面固定流程走，保证主干原版不被污染、发布分支跟上、每一步都可追溯。

### 第 0 步：确认起点干净

```bash
cd hawk-eye
git status --short          # 应为空
git branch -vv              # main 与 submission-1534 都在 b286f37；submission-1541 在其上
```

### 第 1 步：只改主干工作区

- 在主干工作区 `hawk-eye/` 编辑 `SKILL.md`、`references/*.md`、`CHANGELOG.md` 等。
- 主干**保留原版测试样本表述**——不要在主干上做内容中性化，那是发布分支的事。
- 不碰 `submission-1534`。
- 不新增任何真实语料全文：`corpus/` 已在 `.gitignore`，不要 `git add -f` 它。

### 第 2 步：commit，署名到 agent-模型

每个逻辑改动一个 commit，提交信息必须带 `Editor:` 行，写清是哪个 agent 的哪个模型：

```bash
git add <改动的文件>
git commit -m "feat(rules): 新增 R16 归属判定" -m "Editor: WorkBuddy-混元"
```

约定（见 README「贡献约定」）：`Editor: <agent>-<模型名>`。本次整理由 `WorkBuddy-混元` 完成；你换模型就把名字换掉，例如 `Editor: 书生·端砚-DeepSeek-v4.1`。**不要省略署名**——这是本仓库的硬约定。

### 第 3 步：把改动同步到发布分支 submission-1541

主干改完后，把改动同步到干净发布分支，**同时保留该分支的内容中性化**：

```bash
# 用临时 worktree 操作，避免污染主干工作区
git worktree add ../.tmp-1541 submission-1541
cd ../.tmp-1541
git merge main                      # 把主干改动合进来
# 若合并带来新的敏感表述，在此分支再次改写为中性表述，再 commit（带 Editor 署名）
cd ../hawk-eye
git worktree remove ../.tmp-1541
```

要点：**主干保留原版、发布分支保持干净**，两者靠 merge + 内容中性化来同步，而不是把主干覆盖成干净版。

> 如果这次改动是**面向公开发布**的（要重新上架平台），把 `submission-1541` 整个复制成新的 `hawk-eye-提交版-<时间戳>` 目录作为快照，再提交；否则只更新 git 分支即可。

### 第 4 步：验收后再 push

本地全部完成、逐项核对无误后才 push（见下节验收清单）。push 两个分支：

```bash
git push origin main submission-1541
```

`submission-1534` 是历史快照，**不 push**。

---

## 四、提交/发布前的验收清单

逐项打勾，全部通过才算「人工验收无误」：

- [ ] `git status --short` 为空，无未提交改动。
- [ ] `git branch -vv`：`main` 与 `submission-1534` 停在 `b286f37`（原版）；`submission-1541` 在其上。
- [ ] 主干 `main` 的 references **仍是原版**（含原始表述）——确认没被误同步成干净版。
- [ ] `submission-1541` 的 references **是干净版**（无涉政敏感表述）。
- [ ] 每个新 commit 的 `git log -1` 都带 `Editor:` 署名行。
- [ ] 全目录无二进制文件（审核曾因 `.git/index` 驳回）。
- [ ] 全目录无真实语料全文、无 `corpus/` 内容进入部署包。
- [ ] `submission-1541` 的 `references/samples_from_papers.md`、`rules.md` 无当年被点名的敏感表述。
- [ ] 测试结构完整：P01–P12 共 22 处编号、4 个章节、R1/R5/R9 等规则字段齐全。
- [ ] README「部署说明」写明不重复部署、发布用 1541 / 主干为原版二选一。

---

## 五、一句话记住

**主干留原版、发布走 1541；改主干带署名、merge 后再中性化、验收后 push；1534 是历史、别碰别发。**
