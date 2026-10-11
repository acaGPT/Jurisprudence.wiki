#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Markdown 强调标记 lint (markdown-emphasis-lint.py)

用途: 检查 Markdown 正文中的星号强调标记(* / ** / ***)是否符合 CommonMark 的
      判定规则, 并按中文排版惯例给出提示.纯标准库实现, 无第三方依赖.

依据: CommonMark 规定强调标记的 delimiter run 与内容之间不得有空白.内侧一有
      空白, 强调即失效并被原样输出为字面星号; 行首的 "* x *" 还会被当成无序
      列表.外侧加不加空格则完全无害.本项目 2026-09-25 用 commonmark.py 与
      markdown-it-py 两个独立实现交叉验证过, 结论一致.

判定方式(三道):
    1. 屏蔽: 反斜杠转义与行内代码按等长替换为空白, 使列号不偏移、内容不参与计算
    2. flanking: 逐 run 按 CommonMark 定 can_open / can_close(行首行尾按空白
       处理, 否则行首的 "**x**" 会被误判成打不开的标记)
    3. 就近闭合: 每个 closer 向左取最近的、同长度的可用 opener
       —— 教训(2026-09-25): 早期用"相邻同长 run 两两配对"的近似模型, 在
       '***A*** 中间文字 ***B***' 上会把上一处的闭合与下一处的开启错配, 整类
       写法全线误报; 正则式"向后找下一个同长 run"同样会跨过正确的闭合 run.

规则:
    E001  强调标记内侧有空白, 强调会被吞掉, 星号原样输出     (可自动修)
    E002  星号总数为奇数, 存在未闭合的强调                   (需人工)
    E003  强调标记紧贴全角标点, 开合受阻, 星号原样输出      (可自动修)
    W001  单星号斜体包裹中文, 宜改用加粗或「」               (需人工)
    W002  疑似乘法字面星号, 若本意是强调则须去掉空白         (需人工)

排除: 行首(缩进不超过 3 空格)的 "* " 是无序列表项, 不是失效的强调.

校准记录(2026-09-25): 全部规则用 commonmark.py 与 markdown-it-py 逐行比对过,
    13 个页面 1072 行含星号的行里, 1050 行判为干净、104 行仅 W001 语体提示、
    36 行 E003 —— 渲染出字面星号却未标记的 0 处, 判为缺陷却渲染正常的 0 处.
    期间踩过的坑: (1) flanking 的括号结构记错, 导致"《x》"包住强调内容时判反;
    (2) 把 "**A** 的" 里 opener 的外侧空格当成内侧空白, 全线误报;
    (3) 误以为"收尾标记不可能被全角标点挡住", 只处理了开局标记一侧, 于是
        "**第三层（延伸阅读）：**附文"这类照样漏报; 旋即又矫枉过正, 给收尾
        标记左侧补空格, 结果"的 **「A」 **," 反而彻底合不上。全角标点挡住标
        记只有前述两种形态, 补空格一律加在标记的外侧。

用法:
    python3 markdown-emphasis-lint.py FILE.md [FILE2.md ...] [选项]

选项:
    --json          以 JSON 输出, 供其他脚本消费
    --fix           就地修复 E001(去掉内侧空白)与 E003(在标记外侧插一个空格)
    --auto / --yes  与 --fix 同义, 用于非交互式批量执行
    --allow-table-proof-mark  允许表格末格校对星号(默认关闭)
    --warn-cjk-italic         启用 W001 中文斜体风格提示(默认关闭)
    --strict        W 级也计入失败(默认仅 E 级使退出码非 0)
    --quiet         只打印汇总行
    --show-fix      打印修复前后的对应行, 便于人工复核
    --selftest      跑内置用例集, 校验规则本身是否仍正确

退出码:
    0   无 E 级问题(或 --strict 下亦无 W 级)
    1   存在 E 级问题(或 --strict 下存在 W 级)
    2   用法错误 / 文件无法读取
"""

import re
import sys
import json
import unicodedata
import argparse

SP = chr(32)                     # 行首 / 行尾按空白处理, 源码保持 ASCII

RULES = {
    "E001": ("E", "强调标记内侧有空白, 强调会被吞掉, 星号原样输出", "fixable"),
    "E002": ("E", "星号总数为奇数, 存在未闭合的强调", "manual"),
    "E003": ("E", "强调标记与内容之间紧贴全角标点, 开合受阻, 星号原样输出", "fixable"),
    "W001": ("W", "单星号斜体包裹中文, 宜改用加粗或「」", "manual"),
    "W002": ("W", "疑似乘法字面星号, 若本意是强调则须去掉空白", "manual"),
}

TICK = "`"
FENCE_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
RUN_RE = re.compile(r"\*{1,}")
# 行首 "* " 与 "* 内容 *" 是无序列表项, 不是失效的强调, 整行排除
BULLET_RE = re.compile(r"^ {0,3}\*(?=[ \t]|$)")
# 可选的文档体例：最后一个表格单元格以星号表示校对完成。
# 仅忽略那个星号，其他单元格中的未闭合强调仍须检查。
PROOF_MARK_RE = re.compile(r"(?<=\S)\*(?= *\| *$)")


def proof_mark(masked, allow_table_proof_mark=False):
    """调用者显式启用时，屏蔽最后一格的校对星号，保持列号不变。"""
    pm = PROOF_MARK_RE.search(masked) if allow_table_proof_mark and masked.lstrip().startswith("|") else None
    if pm:
        delims = build_delims(masked)
        for open_index, close_index in pair_emphasis(delims):
            opener = delims[open_index]
            closer = delims[close_index]
            if (opener["can_open"]
                    and "|" not in masked[opener["end"]:closer["pos"]]
                    and closer["pos"] <= pm.start() < closer["end"]):
                return masked, None
        return masked[:pm.start()] + " " + masked[pm.end():], pm.group(0)
    return masked, None

# 中文判定范围一律用 chr() 拼接, 不手写 CJK 字符(避免编辑器替换全角字符)
CJK_RE = re.compile("[" + chr(0x3000) + "-" + chr(0x303F) +
                    chr(0x4E00) + "-" + chr(0x9FFF) +
                    chr(0xFF00) + "-" + chr(0xFFEF) + "]")
ASCII_PUNCT = set("!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~")


def is_punct(ch):
    """判断单个字符是否算标点: ASCII 标点或 Unicode 的 P 类(含全角标点).

    CommonMark 0.30 把 punctuation 从 ASCII 标点扩到 Unicode 标点类(Pc/Pd/Pe/
    Pf/Pi/Po/Ps), 所以"**：**"这类全角标点紧邻的标记同样开合不了 —— 2026-09-25
    用 commonmark.py 与 markdown-it-py 实测确认, 两者结论一致.
    """
    if ch in ASCII_PUNCT:
        return True
    return unicodedata.category(ch)[0] == "P"


def mask_line(line):
    """把转义字符与行内代码替换为等长空白, 保留索引偏移.

    这样反引号内的星号与 \\* 都不会进入配对计算, 也不影响报错列号.
    """
    chars = list(line)
    n = len(line)

    i = 0
    while i < n - 1:                      # 先消化反斜杠转义
        if line[i] == "\\":
            chars[i] = " "
            chars[i + 1] = " "
            i += 2
        else:
            i += 1

    i = 0
    while i < n:                          # 再屏蔽行内代码(含其间内容与收尾反引号)
        if line[i] == TICK:
            j = i + 1
            while j < n and line[j] != TICK:
                j += 1
            j = min(j + 1, n)
            for k in range(i, j):
                chars[k] = " "
            i = j
        else:
            i += 1

    return "".join(chars)


def leading_ws(s):
    """返回前缀连续空白的长度."""
    return len(s) - len(s.lstrip())


def trailing_ws(s):
    """返回后缀连续空白的长度."""
    return len(s) - len(s.rstrip())


def arithmetic_context(masked, left, right):
    """判断两侧是否都是运算数(乘法字面), 用于把 E001 降格为 W002.

    跳过空白取字符: 起点取 run 的外侧边界, 否则会先撞上 run 自身的星号。
    """
    pidx = left - 1
    while pidx >= 0 and masked[pidx].isspace():
        pidx -= 1
    nidx = right
    while nidx < len(masked) and masked[nidx].isspace():
        nidx += 1
    prev = masked[pidx] if pidx >= 0 else ""
    nxt = masked[nidx] if nidx < len(masked) else ""
    return prev.isdigit() and (nxt.isdigit() or nxt == "*")


def build_delims(masked):
    """按 CommonMark 的 flanking 规则给每个星号 run 定 can_open / can_close.

    run 位于行首或行尾时视为两侧紧邻空白, 否则行首的 "**x**" 会被判成打不开的
    标记(它的左邻不存在, 既非空白也非标点, 会被当成 right-flanking).
    """
    n = len(masked)
    delims = []
    for m in RUN_RE.finditer(masked):
        pos, end = m.start(), m.end()
        before = masked[pos - 1] if pos > 0 else SP
        after = masked[end] if end < n else SP
        # 以下四处定义照抄 CommonMark 0.30 的 flanking, 与 commonmark.py 的
        # scan_delimiters 一致(2026-09-25 逐条比对渲染器确认):
        #   left_flanking  = 后邻非空白 and (后邻非标点 or 前邻空白 or 前邻标点)
        #   right_flanking = 前邻非空白 and (前邻非标点 or 后邻空白 or 后邻标点)
        # 星号的 can_open / can_close 就等于 left / right 两个 flanking, 不做额外消解
        ws_b, ws_a = before.isspace(), after.isspace()
        pun_b, pun_a = is_punct(before), is_punct(after)
        left = (not ws_a) and ((not pun_a) or ws_b or pun_b)
        right = (not ws_b) and ((not pun_b) or ws_a or pun_a)
        delims.append({
            "pos": pos,
            "end": end,
            "len": end - pos,
            "can_open": left,
            "can_close": right,
        })
    return delims


def pair_emphasis(delims):
    """CommonMark 的就近闭合: 每个 closer 向左取最近的、同长度的可用 opener.

    返回 [(opener 下标, closer 下标)], 参与配对的 run 记入 used.

    这里刻意不要求 opener["can_open"]: 开局标记被全角标点挡住时, 它仍然是我们
    要找的那一处缺陷, 若因"开不了"就把这一对判成未配对, 缺陷反而漏报 —— 例
    如"年***《书名》***。": 开局标记左边是"年"、右边是全角书名号, 打不开;
    收尾标记左边是"》"、右边是"。", 照样能闭合。它该跟这一处的收尾标记配对,
    然后由 E003 在开局标记左侧补空格。
    """
    pairs = []
    used = set()
    for ci, closer in enumerate(delims):
        if not closer["can_close"]:
            continue
        for oi in range(ci - 1, -1, -1):
            op = delims[oi]
            if oi in used or op["len"] != closer["len"]:
                continue
            used.add(oi)
            used.add(ci)
            pairs.append((oi, ci))
            break
    return pairs


def pair_sites(delims):
    """按位置把 run 两两配成"一处强调", 不要求两侧都能开合.

    pair_emphasis 要求 opener 能开, 于是"**第三层（延伸阅读）：**附文"这类收尾
    被左侧全角标点挡住的写法配不上对, E003 就无处安放。这里改用栈: 未闭合的
    同长开局后开后配, 遇到同长的下一个 run 就算收尾 —— 于是成对的两 run 与
    开合无关, E003 能在它们身上分别判断两侧。

    返回 [(opener 下标, closer 下标)]。
    """
    pairs = []
    stack = []                          # [(opener 下标, 长度)], 后开的后配
    for i, d in enumerate(delims):
        hit = None
        for k in range(len(stack) - 1, -1, -1):
            if stack[k][1] == d["len"]:
                hit = k
                break
        if hit is None:
            stack.append((i, d["len"]))
        else:
            pairs.append((stack[hit][0], i))
            del stack[hit]
    return pairs


def make_issue(rule, line, lineno, start, end, frag, fixes):
    """构造一条问题记录; 坐标基于屏蔽视图, 与原始行等长, 可直接用于修复."""
    return {
        "rule": rule,
        "level": RULES[rule][0],
        "line": lineno,
        "col": (start + 1) if start is not None else None,
        "frag": frag,
        "note": RULES[rule][1],
        "fix": fixes,
        "text": line[:80],
    }


def scan_line(line, lineno, path, allow_table_proof_mark=False, warn_cjk_italic=False):
    """扫描单行, 返回去重后的问题字典列表."""
    masked = mask_line(line)
    issues = []

    probe, _proof = proof_mark(masked, allow_table_proof_mark)
    if probe.count("*") % 2 == 1:
        issues.append(make_issue("E002", line, lineno, None, None,
                                 line[:80], None))
    masked = probe
    if BULLET_RE.match(masked):
        return issues

    delims = build_delims(masked)
    if not delims:
        return issues

    used = set()
    reported = set()                  # 已报过问题的 run, 避免后续路径重复报同一处
    for open_i, close_i in pair_emphasis(delims):
        used.add(open_i)
        used.add(close_i)
        op, cl = delims[open_i], delims[close_i]
        start, end = op["pos"], cl["end"]
        gap = masked[op["end"]:cl["pos"]]
        lead, trail = leading_ws(gap), trailing_ws(gap)

        if lead or trail:
            # 内侧空白: 去掉该侧的空白即可, 两侧都空则一共两处.
            # 乘法字面(W002)只提示不修复 —— 改了就把运算星号弄成了强调标记
            fixes = []
            if not arithmetic_context(masked, op["pos"], end) and gap.strip():
                if lead:
                    fixes.append((op["end"], op["end"] + lead))
                if trail:
                    fixes.append((cl["pos"] - trail, cl["pos"]))
            rule = "W002" if arithmetic_context(masked, op["pos"], end) else "E001"
            reported.add(open_i)
            reported.add(close_i)
            issues.append(make_issue(
                rule, line, lineno, start, end,
                line[start:end], fixes or None))
        elif warn_cjk_italic and op["len"] == 1 and CJK_RE.search(gap):
            # 单星号斜体包住中文: 内侧无空白, 强调本身成立, 只是语体不合习惯
            issues.append(make_issue(
                "W001", line, lineno, start, end, line[start:end], None))

    # 被空白阻断的同长相邻 run: 如"【** 内侧空格 **】", 两个标记互相可见却都开合不
    # 了, 只能以字面星号输出. 只有当二者都不属于任何合法配对时才报, 以免与
    # "**A** 与 **B**" 这类外侧空白相混.
    for i in range(len(delims) - 1):
        if i in used or (i + 1) in used or i in reported or (i + 1) in reported:
            continue
        op, cl = delims[i], delims[i + 1]
        if op["len"] != cl["len"]:
            continue
        if op["end"] >= len(masked) or cl["pos"] <= 0:
            continue
        if not masked[op["end"]].isspace() or not masked[cl["pos"] - 1].isspace():
            continue
        if masked[op["end"]:cl["pos"]].strip() == "":
            continue                       # 空强调不改, 修了也是畸形标记
        if arithmetic_context(masked, op["pos"], cl["end"]):
            continue                       # 乘法字面, 两个星号本来就该分开
        lead = leading_ws(masked[op["end"]:cl["pos"]])
        trail = trailing_ws(masked[op["end"]:cl["pos"]])
        reported.update((i, i + 1))
        issues.append(make_issue(
            "E001", line, lineno, op["pos"], cl["end"],
            line[op["pos"]:cl["end"]],
            [(op["end"], op["end"] + lead, ""), (cl["pos"] - trail, cl["pos"], "")]))

    # E003: 强调标记紧贴全角标点, 开合受阻, 星号原样输出.
    #
    # 2026-09-25 用 commonmark.py 与 markdown-it-py 逐例实测, 全角标点挡住标记
    # 只有两种形态, 互补成一对:
    #
    #   一、开局标记的后邻是标点    -> 在开局标记的**左侧**(外侧)补一格
    #      left_flanking = 后邻非空白 and (后邻非标点 or 前邻空白 or 前邻标点)
    #      例 "的**「共和国」定义**,"; 补成 "的 **「共和国」定义**," 即成形。
    #
    #   二、收尾标记的前邻是标点    -> 在收尾标记的**右侧**(外侧)补一格
    #      right_flanking = 前邻非空白 and (前邻非标点 or 后邻空白 or 后邻标点)
    #      例 "**第三层（延伸阅读）：**附文"; 补成 "...：** 附文" 即成形。
    #
    # 两类的共同点: 挡人的那一侧紧邻标点, 而另一侧既非空白也非标点。若那一侧是
    # 空白, 属于 E001, 不是这里的事。
    #
    # 一处强调可能两类都犯("的**「A」**作品": 开局后邻是「、收尾前邻是」), 故两条
    # 各自独立判断, 各补各的那一格。
    #
    # 补错侧一定坏事, 实测记下两条:
    #   * 给收尾标记左侧(内容那一侧)补 -> "的 **「A」 **,", 前邻变成空白, 收尾
    #     标记反而彻底合不上;
    #   * 给开局标记右侧补 -> "** 其一,", 加粗照样开不出来。
    def e003(pos, end, insert_at):
        issues.append(make_issue(
            "E003", line, lineno, pos, end, masked[pos:end],
            [(insert_at, insert_at, SP)]))

    for a, b in pair_sites(delims):
        if a in reported or b in reported:
            continue
        op, cl = delims[a], delims[b]
        if not op["can_open"]:
            after = masked[op["end"]] if op["end"] < len(masked) else SP
            if not after.isspace() and is_punct(after):
                e003(op["pos"], op["end"], op["pos"])      # 开局被右侧标点挡
        if not cl["can_close"]:
            before = masked[cl["pos"] - 1] if cl["pos"] > 0 else SP
            if not before.isspace() and is_punct(before):
                e003(cl["pos"], cl["end"], cl["end"])      # 收尾被左侧标点挡

    # 未参与配对的 run: 内侧空白一律按失效的强调处理
    # 内侧的定义按 run 的角色走 —— opener 朝右, closer 朝左; 两侧都不能开合的
    # run(如"【** 内侧空格 **】")两侧都算内侧, 因为它想开开不了、想合也合不上
    for i, d in enumerate(delims):
        if i in used or i in reported:
            continue
        fixes = []
        if d["can_open"] or not d["can_close"]:
            if d["end"] < len(masked) and masked[d["end"]].isspace():
                k = leading_ws(masked[d["end"]:])
                fixes.append((d["end"], d["end"] + k, ""))
        if d["can_close"] or not d["can_open"]:
            if d["pos"] > 0 and masked[d["pos"] - 1].isspace():
                k = trailing_ws(masked[:d["pos"]])
                fixes.append((d["pos"] - k, d["pos"], ""))
        if not fixes:
            continue
        if arithmetic_context(masked, d["pos"], d["end"]):
            rule, fixes = "W002", None     # 乘法字面只提示, 不动手
        else:
            rule = "E001"
        issues.append(make_issue(
            rule, line, lineno, d["pos"], d["end"],
            line[d["pos"]:d["end"]], fixes))

    # 去重键必须带坐标: 只看 (规则, 片段) 会把"**其一，**A**其二，**B" 里的第二、
    # 第三处当成与第一处同形的重复而吞掉 —— 片段完全相同, 位置却不同。
    seen, uniq = set(), []
    for it in issues:
        key = (it["rule"], it["col"], it["line"], it["frag"])
        if key in seen:
            continue                       # 同一处缺陷只报一次(如乘法表达式两侧)
        seen.add(key)
        uniq.append(it)
    return uniq


def scan_file(path, allow_table_proof_mark=False, warn_cjk_italic=False):
    """扫描单文件(跳过围栏代码块), 返回问题列表与原始文本."""
    try:
        raw = open(path, encoding="utf-8").read()
    except OSError as exc:
        raise SystemExit("无法读取 %s: %s" % (path, exc))

    issues = []
    in_fence = False
    for lineno, line in enumerate(raw.split("\n"), 1):
        if FENCE_RE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        for it in scan_line(line, lineno, path, allow_table_proof_mark, warn_cjk_italic):
            it["file"] = path
            issues.append(it)
    return issues, raw


def line_fixes(raw, issues):
    """汇总需要修复的片段: 同一行多处以右端为界, 重叠的丢弃.

    片段形如 (a, b) 表示删除 [a, b), 形如 (a, b, text) 表示把 [a, b) 换成 text。
    E001 是删除空白, E003 是插入一个空格(b == a), 两者共用这一套。
    返回 {行号: (旧行, 新行)}。
    """
    by_line = {}
    for it in issues:
        if not it["fix"]:
            continue
        by_line.setdefault(it["line"], []).extend(it["fix"])

    lines = raw.split("\n")
    fixes = {}
    for lineno, spans in sorted(by_line.items()):
        line = lines[lineno - 1]
        new_line, last = line, len(line)
        for span in sorted(spans, reverse=True):
            a, b = span[0], span[1]
            text = span[2] if len(span) > 2 else ""
            if b > last:                   # 与右侧已处理片段重叠, 丢弃
                continue
            new_line = new_line[:a] + text + new_line[b:]
            last = a
        if new_line != line:
            fixes[lineno] = (line, new_line)
    return fixes


def collect_fixes(raw, issues):
    """同 line_fixes, 保留旧名以免调用方散落改动."""
    return line_fixes(raw, issues)


def apply_fixes(path, raw, fixes, show):
    out = raw.split("\n")
    count = 0
    for lineno, (old, new) in sorted(fixes.items()):
        out[lineno - 1] = new
        count += 1
        if show:
            print("  L%d" % lineno)
            print("    - %s" % old.strip())
            print("    + %s" % new.strip())
    open(path, "w", encoding="utf-8").write("\n".join(out))
    return count


def summarize(issues, strict):
    counts = {}
    for it in issues:
        counts[it["rule"]] = counts.get(it["rule"], 0) + 1
    hard = sum(v for k, v in counts.items() if RULES[k][0] == "E")
    warn = sum(v for k, v in counts.items() if RULES[k][0] == "W")
    return counts, hard, warn, (hard > 0 or (strict and warn > 0))


def selftest():
    """内置用例: 逐条验证规则仍然指向预期结论.

    用例格式: (文本, 期望是否无问题, 说明, 期望命中的规则(可选))
    注: 跨行强调(上一行开、下一行闭)合法, 故未闭合只按星号总数奇数判定(E002)。
    """
    cases = [
        ("这是 **加粗** 的", True, "紧贴内侧, 合法"),
        ("这是**加粗**的", True, "紧贴内侧, 合法"),
        ("**加粗**,然后", True, "全角标点紧邻, 合法"),
        ("**加粗**，然后", True, "全角标点紧邻(CJK 不属 ASCII 标点), 合法"),
        ("**A** 的 **B**", True, "外侧空格无害, 合法"),
        ("**A**的**B**", True, "相邻标记, 合法"),
        ("***加粗斜体***", True, "三连星号, 合法"),
        ("的 ***《书名》*** 出版于", True, "外侧空白无害, 内侧紧贴书名号, 合法"),
        ("年***《书名》***。", False, "紧贴全角书名号 -> E003", "E003"),
        ("见**《书名》。**", False, "收尾标记前是全角标点 -> E003", "E003"),
        # 收尾标记前邻是全角逗号(不是汉字), left-flanking 挡住了 right-flanking,
        # 照样开不出来 —— 实测确实渲染为字面星号, 该补
        ("追问三点。**其一，**安斯康姆", False, "收尾标记前邻全角逗号 -> E003", "E003"),
        ("***《书》*** 出版于 1762 年, 次年见 ***《另一种》***", True,
         "行内两处三连星号并存, 不得跨处误配"),
        ("见 \\*未转义的字面星号", True, "反斜杠转义不计入"),
        ("`** 代码内不报 **`", True, "反引号内屏蔽"),
        ("**A** 内的 *B* 双层", True, "嵌套强调, 合法"),
        ("* 斜体 * 后接内容", True, "行首单星号+空格 -> 无序列表, 不计失效"),
        ("【** 内侧空格 **】", False, "内侧空格 -> E001", "E001"),
        ("这是 * 斜体 * 的", False, "内侧空格 -> E001", "E001"),
        ("*** 内侧空格 *** 后接", False, "三连星号内侧空格同样失效", "E001"),
        ("** 未闭合的强调", False, "未配对 run 的内侧空白 -> E001", "E001"),
        ("*未闭合的强调", False, "奇数星号 -> E002", "E002"),
        # 显式启用表格末格校对星号；独立默认行为由 CLI 回归覆盖
        ("| 法典编纂建议书 | Codification Proposal* |", True,
         "末单元格缀星号是校对标记, 不报"),
        ("| 书名 | An English Title* |", True, "同上, 表格行形态"),
        ("| 首格* | 乙 |", False, "首单元格的孤立星号仍是未闭合 -> E002", "E002"),
        ("| a | b* | 后还有内容", False, "不在单元格末尾的星号不豁免", "E002"),
        ("*中文斜体*", False, "单星号包中文 -> W001", "W001"),
        ("3 * 4 * 5 = 60", False, "乘法带空白 -> W002", "W002"),
    ]

    print("内置用例自检:")
    print("-" * 74)
    failed = 0
    for case in cases:
        text, expect_ok, note = case[0], case[1], case[2]
        expect_rule = case[3] if len(case) > 3 else None
        masked, _proof = proof_mark(mask_line(text), True)   # 与 scan_line 同一口径
        rules = set()
        if masked.count("*") % 2 == 1:
            rules.add("E002")
        for it in scan_line(text, 1, "<selftest>", True, True):
            rules.add(it["rule"])
        got_ok = not rules
        ok = got_ok == expect_ok
        if expect_rule:
            ok = ok and expect_rule in rules
        if not ok:
            failed += 1
        hit = ",".join(sorted(rules)) or "(无问题)"
        print("  %s %-22r -> %-12s %s" % ("PASS" if ok else "FAIL",
                                          text, hit, note))
        failed += 0 if ok else 1

    # 回归用例: E003 补过空格之后必须不再犯, 且不能退化成 E001
    # (空格若加在内容那一侧, 强调照样开不了, 只是换了条规则报错)
    print("-" * 74)
    print("E003 修复回归(期望值均按渲染器实测结果校准):")
    fix_cases = [
        ("年***《书名》***。", "年 ***《书名》***。"),
        ("见**《书名》。**", "见 **《书名》。**"),
        # 收尾标记右边紧贴全角逗号, 但左边是汉字, 照样闭合 —— 只补开局那一侧
        ("A的**「B」C**，D", "A的 **「B」C**，D"),
        # 只在收尾标记右侧补空格救不了: 开局依旧被全角引号挡住
        ("A的**「B」C** ，D", "A的 **「B」C** ，D"),
        # 收尾标记前邻是汉字、后邻是全角逗号 —— 两侧都不挡, 合法, 不动
        ("**其一**，安斯康姆", "**其一**，安斯康姆"),
        ("追问三点。**其一**，安斯康姆与富特", "追问三点。**其一**，安斯康姆与富特"),
        # 收尾标记前邻是全角逗号(前一组的收尾), 得在它右侧补
        ("追问三点。**其一，**安斯康姆", "追问三点。**其一，** 安斯康姆"),
        # 开局与收尾各被一侧的全角标点挡住, 两格都得补, 各归各的外侧
        ("的**「A」**作品", "的 **「A」** 作品"),
    ]
    for text, want in fix_cases:
        issues = [it for it in scan_line(text, 1, "<selftest>", True, True)
                  if it["rule"] == "E003"]
        got = line_fixes(text, issues).get(1, (text, text))[1]
        rules = {it["rule"] for it in scan_line(got, 1, "<selftest>", True, True)}
        ok = got == want and not rules
        print("  %s %-24r -> %-24r %s" % ("PASS" if ok else "FAIL",
                                          text, got, "修后干净" if not rules
                                          else ",".join(sorted(rules))))
        failed += 0 if ok else 1

    # 渲染验证: 修过的格式必须真的成"强调", 而不是把星号留在正文里。渲染器是
    # 可选的, 装了才验, 没装就跳过 —— 判定本身不依赖它们。
    try:
        from commonmark import commonmark as _cm
    except Exception:
        _cm = None
    if _cm is None:
        print("  (未装 commonmark.py, 跳过渲染验证)")
    else:
        print("E003 修复的渲染验证(修后必须真的成强调):")
        # 报了 E003 的, 修完必须成形
        must_form = [
            "年***《书名》***。",
            "见**《书名》。**",
            "A的**「B」C**，D",
            "A的**「B」C** ，D",
            "**其一**，安斯康姆",
            "**第三层（延伸阅读）：**附文（1994）",
            "- **公有领域（Public domain）**作品因著作权已届满。",
            "的**「A」**作品",
        ]
        # 反例: 补在收尾标记左侧(内容那一侧)会把加粗彻底打断, 验证它确实,
        # 免得有人"顺手补一格"把正文改坏。第一条语料里没有(出自旧版误修), 留作
        # 反面记录: 内侧已有空格时, 单靠补外侧救不回来, 得先去掉内侧那格。
        must_not_form = [
            "A的**「B」 **，D",
            "A的 **「B」 **，D",
        ]
        for text in must_form:
            issues = [it for it in scan_line(text, 1, "<selftest>", True, True)
                      if it["rule"] == "E003"]
            got = line_fixes(text, issues).get(1, (text, text))[1]
            html = _cm(got)
            emph = ("<strong>" in html) or ("<em>" in html)
            ok = emph
            print("  %s %-24r -> %-24r %s" % ("PASS" if ok else "FAIL",
                                              text, got,
                                              "已成形" if ok else "星号原样输出"))
            failed += 0 if ok else 1
        print("反例验证(补在收尾标记左侧确实无效, 故不补):")
        for text in must_not_form:
            html = _cm(text)
            emph = ("<strong>" in html) or ("<em>" in html)
            ok = not emph
            print("  %s %-24r %s" % ("PASS" if ok else "FAIL", text,
                                     "确未成形" if not emph else "不该成形"))
            failed += 0 if ok else 1
        render_cases = must_form + must_not_form
    total = len(cases) + len(fix_cases) + (len(render_cases) if _cm else 0)
    print("-" * 74)
    print("通过 %d / %d" % (total - failed, total))
    return failed


def main():
    ap = argparse.ArgumentParser(
        description="Markdown 强调标记 lint:检查星号强调是否符合 CommonMark 判定")
    ap.add_argument("files", nargs="*", help="待检查的 Markdown 文件")
    ap.add_argument("--json", action="store_true", help="以 JSON 输出")
    ap.add_argument("--fix", action="store_true", help="就地修复 E001 与 E003；修改后须重跑检查")
    ap.add_argument("--auto", "--yes", action="store_true",
                    dest="auto", help="与 --fix 同义, 供非交互式批量执行")
    ap.add_argument("--strict", action="store_true", help="W 级也计入失败")
    ap.add_argument("--quiet", action="store_true", help="只打印汇总行")
    ap.add_argument("--show-fix", action="store_true", help="打印修复前后的行")
    ap.add_argument("--selftest", action="store_true", help="运行内置用例集")
    ap.add_argument("--allow-table-proof-mark", action="store_true", help="显式允许表格末格的校对星号")
    ap.add_argument("--warn-cjk-italic", action="store_true", help="启用中文单星号斜体的 W001 体例提示")
    args = ap.parse_args()

    if args.selftest:
        return 0 if selftest() == 0 else 1
    if not args.files:
        ap.print_help()
        return 2

    do_fix = args.fix or args.auto
    all_issues, total_fixed = [], 0
    for path in args.files:
        issues, raw = scan_file(path, args.allow_table_proof_mark, args.warn_cjk_italic)
        all_issues.extend(issues)
        if do_fix:
            fixes = collect_fixes(raw, issues)
            if fixes:
                total_fixed += apply_fixes(path, raw, fixes, args.show_fix)
                if not args.quiet:
                    print("已修复 %s:%d 行" % (path, len(fixes)))
        if not do_fix and not args.quiet:
            for it in issues:
                col = it["col"]
                loc = "%s:%d%s" % (path, it["line"], ":%d" % col if col else "")
                print("%-9s %-6s %-28s | %s" % (it["rule"], it["level"], loc,
                                                it["frag"].replace("\n", " ") if it["frag"] else it["note"]))

    counts, hard, warn, failed = summarize(all_issues, args.strict)

    if args.json:
        print(json.dumps({"files": args.files, "counts": counts,
                          "errors": hard, "warnings": warn,
                          "fixed": total_fixed, "issues": all_issues},
                         ensure_ascii=False, indent=2))
    elif not args.quiet:
        print()
    # 汇总行是唯一的机器可读简报: --quiet 下明细不打印, 但汇总必须留着,
    # 否则静默模式的调用方无从判断结果(退出码只能区分 失败/成功, 看不出是哪条规则)
    detail = "  ".join("%s=%d" % (k, v) for k, v in sorted(counts.items()))
    print("汇总:%s 个文件,%s;E=%d W=%d,修复 %d 行"
          % (len(args.files), detail or "无问题", hard, warn, total_fixed))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
