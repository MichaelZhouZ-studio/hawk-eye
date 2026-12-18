# 项目简介（可直接复制到各处）

> 本文件是各种长度的对外介绍，按使用场景取用。改动后请同步 README 首段。

---

## 一、GitHub「About」框（一句话，≤350 字符）

**中文版（推荐）**
```
面向内容分析的编码 Skill：每个标签都落到一句原文并给段句定位，拿不准的进"挑战清单"交人裁决，输出可对账的编码表与方法节文字。不替你判罚，只让判罚可回看。
```

**English**
```
An evidence-grounded coding skill for content analysis: every label links to a verbatim quote and a paragraph/sentence locator; uncertain cases go to a human-reviewed challenge list instead of being guessed.
```

---

## 二、三句话版（发群、写海报、口头介绍）

> 做内容分析的人几乎都卡在同一步：两三百条报道要逐条打标签，而方法节还得写清楚"我是怎么编的"。
> 鹰眼把这一步做成**可审计的记录**——每个标签附原文落点与段句定位，拿不准的显式交还给人，三张表的数字必须互相对得上。
> 它不替代你的判断，它让你的判断可被复核。

---

## 三、一段版（120–160 字，用于 README 首段、作业提交、课程展示）

> **鹰眼（hawk-eye）是一个面向内容分析的编码 Skill。** 你把采集好的语料和一张编码表交给它，它逐条打标签，但每一条都必须落到一句原文并给段句定位；写不出证据的、命中边界规则的、两次运行不一致的，一律进入"挑战清单"交你裁决，而不是硬猜。最后它交出四样东西：可直接进 Excel 的编码长表、双分母的汇总、三等式对账、以及一段能贴进论文方法节的文字。适用于体育赛事报道、社媒帖文等中文文本的框架与话语分析。

---

## 四、关键信息速查（做海报/答辩用）

| 项目 | 内容 |
|---|---|
| 名称 | 鹰眼 / hawk-eye |
| 一句话 | 每个标签，都有落点 |
| 定位 | 研究流程中"打标签"这一步的编码落点器 |
| 核心机制 | 落点强制 · 挑战清单 · 对账三等式 |
| 输入 | 编码表（6 项/码）+ 语料（item_id + text）+ 四项开工参数 |
| 输出 | 编码长表 / 汇总 / 对账 / 方法节草稿 |
| 明确不做 | 发明码表、主题模型、出图、读图读视频、算 α/κ、立场判决、因果与治理建议 |
| 技术形态 | 纯提示词 + 契约（prompt-only），不需要训练、不需要代码执行 |
| 版本 | v0.2.0 |
| 许可 | MIT（语料不在许可范围） |

---

## 五、谁该用 / 谁不该用

| 适合 | 不适合 |
|---|---|
| 有编码表、有一批中文文本，要逐条编码 | 没有编码表，想让 AI 自己"发现类别" |
| 要在论文方法节交代编码过程与可靠性 | 只想要一张好看的词云或框架图 |
| 课程论文、毕业设计、期刊投稿的内容分析 | 需要统计检验、结构方程、因果推断 |
| 体育舆情、赛事报道、运动员形象研究 | 要判定"哪家媒体更偏/更客观" |

---

## 六、Topics（GitHub 仓库标签）

`content-analysis` · `framing-analysis` · `qualitative-coding` · `sports-journalism` · `communication-research` · `agent-skill` · `prompt-engineering` · `chinese` · `research-tool` · `reproducibility`

---

## 七、引用

```bibtex
@software{hawk_eye_2026,
  title  = {hawk-eye: 编码落点器（内容分析编码 Skill）},
  author = {MichaelZhouZ-studio},
  year   = {2026},
  note   = {v0.2.0},
  url    = {https://github.com/MichaelZhouZ-studio/hawk-eye}
}
```
