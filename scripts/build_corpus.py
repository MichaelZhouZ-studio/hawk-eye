#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
hawk-eye 阶段 A：体育语料转换与抽样
- 读 体育/*.txt（THUCNews 体育类，数字命名，第 1 行标题，其余正文）
- 生成 corpus/sports_200.jsonl（固定种子 20261218）
- 生成 corpus/golden_candidates_raw.md（从 200 篇中再抽 20 篇，供人工标注）
- 生成 corpus/_stats.json（批次统计，用于阶段 A 报告）

用法（在仓库根目录执行）：
    python scripts/build_corpus.py
    python scripts/build_corpus.py --src "D:/2026/12月/AI加速营/skill构建/体育" --n 200 --seed 20261218

注意：输出写入 corpus/（已在 .gitignore 中排除），不要把语料提交到仓库。
"""

import argparse
import io
import json
import os
import random
import re
import sys

ENCODINGS = ("utf-8", "utf-8-sig", "gb18030", "gbk")


def read_text(path):
    for enc in ENCODINGS:
        try:
            with io.open(path, "r", encoding=enc) as f:
                return f.read(), enc
        except (UnicodeDecodeError, LookupError):
            continue
    return None, None


def split_title_body(raw):
    """第 1 个非空行为标题，其余为正文。返回 (title, body, paras)。"""
    lines = [ln.rstrip() for ln in raw.replace("\r\n", "\n").replace("\r", "\n").split("\n")]
    lines = [ln for ln in lines if ln.strip() != ""]
    if not lines:
        return "", "", 0
    title = lines[0].strip()
    body_lines = [ln.strip() for ln in lines[1:]]
    return title, "\n".join(body_lines), len(body_lines)


def sort_key(path):
    stem = os.path.splitext(os.path.basename(path))[0]
    digits = re.sub(r"\D", "", stem)
    return (int(digits) if digits else 10 ** 12, stem)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", default="体育", help="语料目录")
    ap.add_argument("--out", default="corpus", help="输出目录")
    ap.add_argument("--n", type=int, default=200, help="抽样篇数")
    ap.add_argument("--seed", type=int, default=20261218, help="随机种子（金标准抽样）")
    ap.add_argument("--cand", type=int, default=20, help="金标准候选篇数")
    ap.add_argument("--preview", type=int, default=200, help="候选预览字数")
    args = ap.parse_args()

    src = os.path.abspath(args.src)
    out = os.path.abspath(args.out)
    os.makedirs(out, exist_ok=True)

    if not os.path.isdir(src):
        sys.exit("[FATAL] 语料目录不存在：%s" % src)

    files = [p for p in os.listdir(src) if p.lower().endswith(".txt")]
    files = [os.path.join(src, p) for p in files]
    files.sort(key=sort_key)
    total = len(files)
    if total == 0:
        sys.exit("[FATAL] 目录内没有 .txt：%s" % src)

    # ---- 读取全部（只为统计与抽样做准备，不落原文）----
    records, enc_counter, bad = [], {}, []
    for p in files:
        raw, enc = read_text(p)
        if raw is None:
            bad.append(os.path.basename(p))
            continue
        enc_counter[enc] = enc_counter.get(enc, 0) + 1
        title, body, paras = split_title_body(raw)
        text = (title + "\n" + body).strip() if title else body.strip()
        records.append({
            "item_id": os.path.splitext(os.path.basename(p))[0],
            "source": "NA",
            "date": "NA",
            "title": title,
            "text": text,
            "char_len": len(text),
            "n_paragraphs": paras,
        })

    n_take = min(args.n, len(records))
    rng = random.Random(args.seed)
    picked = rng.sample(records, n_take)
    picked.sort(key=lambda r: sort_key(r["item_id"] + ".txt"))

    jsonl_path = os.path.join(out, "sports_%d.jsonl" % n_take)
    with io.open(jsonl_path, "w", encoding="utf-8") as f:
        for r in picked:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    # ---- 从 200 篇里再抽 20 篇做金标准候选（独立 RNG，种子 +1，规则可复现）----
    rng2 = random.Random(args.seed + 1)
    cand = rng2.sample(picked, min(args.cand, len(picked)))
    cand.sort(key=lambda r: sort_key(r["item_id"] + ".txt"))

    cand_path = os.path.join(out, "golden_candidates_raw.md")
    with io.open(cand_path, "w", encoding="utf-8") as f:
        f.write("# 金标准候选（原始预览，未标注）\n\n")
        f.write("> 生成参数：seed=%d（候选抽样用 seed+1）｜n=%d｜候选=%d\n" % (args.seed, n_take, len(cand)))
        f.write("> 本文件只含预览片段，供标注参考；请勿提交至仓库。\n\n")
        for r in cand:
            snippet = r["text"][: args.preview].replace("\n", " / ")
            f.write("## %s\n" % r["item_id"])
            f.write("- 标题：%s\n" % (r["title"] or "（未能识别，见正文首行）"))
            f.write("- 字数：%d ｜ 段落数：%d\n" % (r["char_len"], r["n_paragraphs"]))
            f.write("- 预览：%s\n\n" % snippet)

    lens = sorted(r["char_len"] for r in records)
    stats = {
        "src": src,
        "total_txt": total,
        "parsed_ok": len(records),
        "unreadable": bad,
        "encoding_hist": enc_counter,
        "empty_text": sum(1 for r in records if r["char_len"] == 0),
        "missing_title": sum(1 for r in records if not r["title"]),
        "short_lt100": sum(1 for r in records if r["char_len"] < 100),
        "char_len_min": lens[0] if lens else 0,
        "char_len_median": lens[len(lens) // 2] if lens else 0,
        "char_len_max": lens[-1] if lens else 0,
        "sampled": n_take,
        "seed": args.seed,
        "candidates": len(cand),
        "jsonl": os.path.relpath(jsonl_path),
        "candidates_md": os.path.relpath(cand_path),
    }
    with io.open(os.path.join(out, "_stats.json"), "w", encoding="utf-8") as f:
        json.dump(stats, f, ensure_ascii=False, indent=2)

    print(json.dumps(stats, ensure_ascii=False, indent=2))
    if n_take < args.n:
        print("[WARN] 样本不足：请求 %d，实际 %d（已用全部）" % (args.n, n_take))


if __name__ == "__main__":
    main()
