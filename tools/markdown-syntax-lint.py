#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""markdown-syntax-lint.py —— 页面级 markdown 语法体检(只读, 不改文件).

与 `markdown-emphasis-lint.py` 的分工: 那个管「星号强调的落地纪律」(E001/E002/E003/
W001/W002), 这个是更外一层的**块级语法**——标题、围栏、表格、列表、链接、HTML、
不可见字符, 以及标题锚点。两者互补, 建议一起跑。

口径
----
只做报告, 不自动改正文。类别分三档:
  A 结构性错误: 渲染必定与作者意图不符(围栏未闭合与错配、标题缺空格、表格行列数
    不符、列表续行缩进不足、`]` 与 `(` 之间夹空格)。
  B 语法可疑: 链接目标为空或缺失、行内 HTML、不可见字符、同页标题重复致锚点重名、
    页内锚点指不到对应标题、压在正文行上的 `---`(会被当成二级标题)。
  C 体例提示: 行尾空白、制表符、文件末行无换行、CRLF、定义了却没用的参考式链接。
  不加 `--strict` 时 A/B 计入退出码 1,C 只提示。

两个已知的正常现象, 脚本不报:
  * 引号(「『"“(<【《)后紧跟的方括号, 多半是引文里的学术删节标记, 不是链接;
  * 单星号斜体包中文在 `markdown-emphasis-lint.py` 里按 W001 报, 这里不作 A/B。

自检
----
`--selftest` 往一段正常文本里埋 7 类典型错误, 验证扫描器确实抓得到, 免得「零命中」
只是漏报; 正常文本同时作为「不误报」的样本。

用法
----
  markdown-syntax-lint.py <file.md> ...     逐个文件检查
  markdown-syntax-lint.py --selftest        只跑埋错自检
  markdown-syntax-lint.py --strict          C 级也计入失败
  markdown-syntax-lint.py --quiet          只打印汇总行
"""
import argparse
import io
import os
import re
import sys

FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
HEAD = re.compile(r"^ {0,3}(#{1,6})(\s|$)")
DELIM = re.compile(r"^\s*\|?\s*:?-{1,}:?\s*(\|\s*:?-{1,}:?\s*)*\|?\s*$")
LIST = re.compile(r"^(\s*)([-*+]|\d+[.)])\s+(\S)")
TAG = re.compile(r"<\s*(/?\s*(br|b|i|u|div|span|p|hr|center|table|font)([^a-zA-Z]|$))", re.I)

# 引号类字符: 它们后面紧跟的方括号多半是引文里的学术删节标记, 不是想写链接
QUOTE_BEFORE = u"「『\"“(<【《"
# 不可见字符: 全角空格与零宽字符混在正文里很难肉眼发现
INVISIBLE = u"\u00a0\u3000\u200b\u2009\ufeff"


def cells(line):
    """按未转义的 | 切分表格行(去掉首尾竖线留下的空单元格)."""
    line = line.strip()
    if line.startswith(u"|"):
        line = line[1:]
    if line.endswith(u"|"):
        line = line[:-1]
    return len(re.split(r"(?<!\\)\|", line))


def read_lines(path):
    text = io.open(path, encoding="utf-8").read()
    lines = text.split(u"\n")
    if lines and lines[-1] == u"":
        lines = lines[:-1]
    return lines, text


def code_mask(lines):
    """标记每行是否在围栏代码块内(围栏行自身算块外, 便于判断是否成对)."""
    on, out = False, []
    for ln in lines:
        if FENCE.match(ln):
            out.append(False)
            on = not on
            continue
        out.append(on)
    return out


def scan(lines):
    """逐行检查, 返回 [(行号, 类别, 说明)]. 假定调用处已按围栏跳过块内行."""
    out = []
    n = len(lines)
    prev_head = 0
    tbl_head = None
    in_original = False
    i = 0
    while i < n:
        ln = lines[i]
        no = i + 1
        s = ln.strip()

        # ---------------- 围栏 ----------------
        if FENCE.match(ln):
            fm = FENCE.match(ln)
            mark, markc = fm.group(1), fm.group(1)[0]
            j = i + 1
            while j < n:
                c = lines[j].strip()
                if FENCE.match(lines[j]) and len(c) >= len(mark) and c == c[0] * len(c) \
                        and c[0] == markc:
                    break
                j += 1
            if j >= n:
                out.append((no, u"A", u"围栏代码块未闭合"))
            elif lines[j].strip()[0] != markc:
                out.append((no, u"A", u"围栏结束标记与开始不符"))
            i = j + 1 if j < n else n
            continue

        # ---------------- 标题 ----------------
        m = HEAD.match(ln)
        if m:
            lv = len(m.group(1))
            if prev_head and lv > prev_head + 1:
                out.append((no, u"A", u"标题层级跳跃: #%d -> #%d" % (prev_head, lv)))
            prev_head = lv
            i += 1
            continue

        # ---------------- 表格 ----------------
        if s.startswith(u"|"):
            # 收集连续的表格行(行首为 | 的非空行); 围栏内的行除外
            run, k = [i], i + 1
            while k < n and lines[k].strip().startswith(u"|") and not FENCE.match(lines[k]):
                run.append(k)
                k += 1
            cnt = cells(ln)
            if len(run) >= 2 and DELIM.match(lines[run[1]].strip()):
                dn = cells(lines[run[1]])
                if dn != cnt:
                    out.append((no + 1, u"A", u"表格分隔行列数与表头不符(%d vs %d)" % (dn, cnt)))
                head = cnt
                for r in run[2:]:
                    cn = cells(lines[r])
                    if cn != head:
                        out.append((r + 1, u"A",
                                    u"表格单元格数与表头不一致(%d vs %d)" % (cn, head)))
            else:
                # 整块找不到分隔行: GFM 不认, 竖线会原样输出
                out.append((no, u"A" if len(run) >= 2 else u"B",
                            u"表格缺少分隔行, GFM 不会解析成表格, 竖线将原样输出"
                            u"(块内 %d 行)" % len(run)))
            i = k
            continue
        tbl_head = None

        # ---------------- 列表(含续行缩进) ----------------
        if LIST.match(ln):
            need = len(LIST.match(ln).group(1)) + 2
            k = i + 1
            while k < n and lines[k].strip() and not LIST.match(lines[k]) \
                    and not FENCE.match(lines[k]) and not HEAD.match(lines[k]) \
                    and not lines[k].startswith(u">"):
                if len(lines[k]) - len(lines[k].lstrip()) < need:
                    out.append((k + 1, u"A", u"列表续行缩进不足(需 %d 格): %s"
                                % (need, lines[k].lstrip()[:36])))
                k += 1
            i = k
            continue

        # ---------------- 原文保真块 ----------------
        # `<!-- original:start -->` 到 `<!-- original:end -->` 之间的行是逐句保真的
        # 引文块, 其中的方括号多为学术编辑插补(如 judge[s] / [English], 或删节标记
        # [or everybody has]), 不是想写链接; 保真内容不应受 lint 指摘, 整块跳过
        # 块级语法检查(原文块为独立引文行, 不可能是标题/表格/列表)。
        if '<!-- original:start -->' in ln:
            in_original = True
            i += 1
            continue
        if '<!-- original:end -->' in ln:
            in_original = False
            i += 1
            continue
        if in_original:
            i += 1
            continue

        # ---------------- 行内 ----------------
        for seg in re.finditer(r"!?\[[^\]]*\](?:\([^)]*\)|\[[^\]]*\])?", s):
            t = seg.group(0)
            if re.fullmatch(r"\[\^[^\]]+\]", t) or re.match(r"\[\^[^\]]+\]:", t):
                continue
            if t.endswith(u")"):
                url = t[:-1].split(u"(", 1)[1]
                if url.strip() == u"":
                    out.append((no, u"B", u"链接目标为空: %s" % t[:40]))
                if re.search(r"\]\s+\(", t):
                    out.append((no, u"A", u"「]」与「(」之间有空格: %s" % t[:40]))
            else:
                q = s.find(t)
                # 引文里的方括号(学术删节标记, 例如 "... have [or everybody has] an
                # inclination ..."): 若它前面最近的一个引号标记在同一行里, 就不报。
                near = -1
                for ch in QUOTE_BEFORE:
                    near = max(near, s.rfind(ch, 0, q))
                if near > 0:
                    pass
                else:
                    out.append((no, u"B", u"链接缺少目标: %s" % t[:40]))

        m3 = TAG.search(ln)
        if m3:
            out.append((no, u"B", u"行内 HTML 标签 <%s>" % m3.group(1).strip()))

        for ch in ln:
            if ch in INVISIBLE:
                out.append((no, u"B", u"不可见字符 U+%04X" % ord(ch)))
                break

        if u"\t" in ln:
            out.append((no, u"C", u"含制表符"))
        if ln != ln.rstrip():
            out.append((no, u"C", u"行尾空白"))
        if re.match(r"^ {0,3}-{3,}\s*$", ln) and i > 0 and lines[i - 1].strip() != u"":
            out.append((no, u"B", u"「---」压在正文行上(会被当成二级标题)"))
        if re.match(r"^ {0,3}#{1,6}[^ #\n]", ln):
            out.append((no, u"A", u"标题「#」后缺空格"))
        if re.match(r"^ {0,3}#{1,6}\s+#\s*$", ln) or re.match(r"^ {0,3}#{1,6}\s{2,}$", ln):
            out.append((no, u"A", u"空标题"))
        fm = re.match(r"^ {0,3}```+\s*([^\s`]*)", ln)
        if fm and fm.group(1) and not re.match(r"^[a-z0-9+#._-]{1,20}$", fm.group(1)):
            out.append((no, u"B", u"围栏语言标记可疑: %s" % fm.group(1)))
        if re.search(r"<(?![a-zA-Z/!])", ln):
            out.append((no, u"B", u"裸 < 可能被当成 HTML/自动链接"))

        i += 1
    return out


def scan_whole(text, lines):
    """跨行/文件级检查: 标题锚点、参考式链接、脚注、行尾."""
    out = []
    joined = u"\n".join(lines)

    def anchor(t):
        t = t.strip().lower()
        t = re.sub(r"[^\w\s-]", u"", t, flags=re.U)
        return re.sub(r"\s+", u"-", t)

    heads = []
    for ln in lines:
        m = re.match(r"^ {0,3}#{1,6}\s+(.*?)\s*#*\s*$", ln)
        if m and m.group(1).strip():
            heads.append(anchor(m.group(1)))
    dup = {}
    for h in heads:
        dup[h] = dup.get(h, 0) + 1
    for h, c in dup.items():
        if c > 1:
            out.append((0, u"B", u"同页标题重复, 锚点会被加 -1/-2: 「%s」×%d" % (h, c)))

    for i, ln in enumerate(lines, 1):
        for mm in re.finditer(r"\]\(#([^)]*)\)", ln):
            if mm.group(1) not in heads:
                out.append((i, u"B", u"锚点链接无对应标题: #%s" % mm.group(1)))

    used = set()
    # 引用式链接的 label 不跨行(CommonMark): 字符类须排除 \n, 否则行内的方括号示例
    # (如「以 `- [` 开头」)会与数十行外的另一个 ] 配成假链接
    for mm in re.finditer(r"(?<!!)\[([^\]\n]+)\](?:\[\]|\[[^\]\n]*\])", joined):
        used.add(mm.group(1))
    defined = set(re.findall(r"^\[([^\]^]+)\]:\s", joined, re.M))
    for u in sorted(used - defined):
        out.append((0, u"B", u"参考式链接未定义, 将按字面输出: [%s]" % u))
    for d in sorted(defined - used):
        out.append((0, u"C", u"参考式链接定义了却未使用: [%s]" % d))
    def without_inline_code(line):
        chars = list(line)
        i = 0
        while i < len(line):
            if line[i] != u"`":
                i += 1
                continue
            run_end = i + 1
            while run_end < len(line) and line[run_end] == u"`":
                run_end += 1
            marker = line[i:run_end]
            search_at = run_end
            close_at = -1
            while True:
                candidate = line.find(marker, search_at)
                if candidate < 0:
                    break
                before_is_tick = candidate > 0 and line[candidate - 1] == u"`"
                after_at = candidate + len(marker)
                after_is_tick = after_at < len(line) and line[after_at] == u"`"
                if not before_is_tick and not after_is_tick:
                    close_at = candidate
                    break
                search_at = candidate + len(marker)
            if close_at < 0:
                i = run_end
                continue
            for index in range(i, close_at + len(marker)):
                chars[index] = u" "
            i = close_at + len(marker)
        return u"".join(chars)

    fence_mask = code_mask(lines)
    footnote_definitions = {}
    footnote_references = []
    for line_index, line in enumerate(lines):
        if fence_mask[line_index] or FENCE.match(line):
            continue
        clean = without_inline_code(line)
        definition = re.match(r"^\s*\[\^([^\]\s]+)\]:", clean)
        if definition:
            label = definition.group(1)
            footnote_definitions.setdefault(label, []).append(line_index + 1)
        for match in re.finditer(r"\[\^([^\]\s]+)\](?!:)", clean):
            footnote_references.append((match.group(1), line_index + 1))

    for label, definition_lines in sorted(footnote_definitions.items()):
        if len(definition_lines) > 1:
            out.append((definition_lines[1], u"B", u"脚注定义重复: [^%s]" % label))
    for label, line_number in footnote_references:
        if label not in footnote_definitions:
            out.append((line_number, u"B", u"脚注被引用但未定义: [^%s]" % label))

    if u"\r" in text:
        out.append((0, u"C", u"含 CRLF 行尾"))
    if text and not text.endswith(u"\n"):
        out.append((0, u"C", u"文件末行无换行"))
    return out


# ---------------------------------------------------------------- 埋错自检
SEED = [
    (u"列表续行缩进", [u"- 第一项", u"这是没缩进的续行", u"- 第二项"]),
    (u"围栏未闭合", [u"下面是一段代码:", u"```python", u"print(1)"]),
    (u"表头与分隔线不符", [u"| a | b |", u"| --- |", u"| 1 | 2 |"]),
    (u"表格行数不符", [u"| a | b |", u"| --- | --- |", u"| 1 |"]),
    (u"表格缺分隔行", [u"| a | b |", u"| 1 | 2 |", u"| 3 | 4 |"]),
    (u"标题缺空格", [u"##没有空格"]),
    (u"同页标题重复", [u"## 纲要", u"", u"## 纲要"]),
    (u"链接目标为空", [u"见[这里]()"]),
]
GOOD = [u"# 标题", u"", u"- 第一项", u"  正确缩进的续行", u"- 第二项", u"",
        u"| a | b |", u"| --- | --- |", u"| 1 | 2 |", u"",
        u"```", u"x = 1", u"```", u"", u"正文一段。", u""]


def selftest():
    hit = 0
    for name, body in SEED:
        got = scan(body) + scan_whole(u"\n".join(body) + u"\n", body)
        if got:
            hit += 1
            print(u"  PASS 埋错 %-16s -> %s" % (name, got[0][2].split(u":")[0]))
        else:
            print(u"  FAIL 埋错 %-16s -> 未抓到" % name)
    got = scan(GOOD) + scan_whole(u"\n".join(GOOD) + u"\n", GOOD)
    if got:
        print(u"  FAIL 正常文本误报 %d 处: %s" % (len(got), got[:2]))
    else:
        hit += 1
        print(u"  PASS 正常文本不误报")
    print(u"  ---- 埋错自检 %d/%d" % (hit, len(SEED) + 1))
    return hit == len(SEED) + 1


def main():
    ap = argparse.ArgumentParser(description=u"markdown 块级语法体检(只读)")
    ap.add_argument(u"files", nargs=u"*", help=u"待检查的 Markdown 文件")
    ap.add_argument(u"--selftest", action=u"store_true", help=u"跑埋错自检")
    ap.add_argument(u"--strict", action=u"store_true", help=u"C 级也计入失败")
    ap.add_argument(u"--quiet", action=u"store_true", help=u"只打印汇总行")
    a = ap.parse_args()

    if a.selftest:
        sys.exit(0 if selftest() else 1)
    if not a.files:
        ap.error(u"请给出文件, 或加 --selftest")
        return

    fatal = warn = 0
    for path in a.files:
        if not os.path.exists(path):
            print(u"无法读取 %s" % path)
            fatal += 1
            continue
        lines, text = read_lines(path)
        mask = code_mask(lines)
        ps = [p for p in scan(lines) + scan_whole(text, lines) if not mask[p[0] - 1]]
        if not ps:
            continue
        for no, lvl, msg in ps:
            if not a.quiet:
                print(u"%s  %s  %s:%s  %s" % (lvl, lvl, os.path.basename(path), no or u"-", msg))
            if lvl in (u"A", u"B"):
                fatal += 1
            else:
                warn += 1
    if not a.quiet:
        print(u"汇总:%d 个文件,A/B=%d,C=%d" % (len(a.files), fatal, warn))
    sys.exit(1 if (fatal or (a.strict and warn)) else 0)


if __name__ == u"__main__":
    main()
