#!/usr/bin/env bash
# 百科全站 markdown 体检入口。提交前与 CI 都调它。
#
#   用法:  tools/lint.sh            检查全部页面
#          tools/lint.sh --strict   连 W 级体例提示也算失败
#          tools/lint.sh <file.md>… 只检查指定页面
#
# 三步: 1 星号强调(拦) / 2 块级语法(拦) / 3 书面语体 advisory(只报数, 不拦)。
#
# 退出码: 0 = 通过; 1 = 有 A/B(或严格模式下的 W)级问题(CI 会拦); 2 = 脚本自身异常。
set -uo pipefail
cd "$(dirname "$0")/.."

PY="${PYTHON:-}"
if [ -z "$PY" ]; then
  for c in python3 /usr/bin/python3 python; do
    if command -v "$c" >/dev/null 2>&1; then PY="$c"; break; fi
  done
fi
[ -n "$PY" ] || { echo "找不到 python, 无法体检" >&2; exit 2; }

# 严格开关必须先摘出来, 否则会被当成页面名传给子脚本
strict=""
if [ "${1:-}" = "--strict" ]; then
  strict="--strict"
  shift
fi
if [ "$#" -eq 0 ]; then
  set -- *.md
fi

rc=0
# 课程默认：Glossary 凡例的「原文栏末缀星号 = 已人工核校」不算强调（--allow-table-proof-mark），
# 中文斜体只作体例提示不拦提交（--warn-cjk-italic）。两个开关都由这里显式传，子脚本默认关闭。
EMPHASIS_FLAGS="--allow-table-proof-mark --warn-cjk-italic"
echo "== 1/3 星号强调纪律 (markdown-emphasis-lint) =="
if [ -n "$strict" ]; then
  "$PY" tools/markdown-emphasis-lint.py --strict $EMPHASIS_FLAGS "$@" || rc=$?
else
  "$PY" tools/markdown-emphasis-lint.py $EMPHASIS_FLAGS "$@" || rc=$?
fi
echo
echo "== 2/3 块级语法 (markdown-syntax-lint) =="
if [ -n "$strict" ]; then
  "$PY" tools/markdown-syntax-lint.py --strict "$@" || rc=$?
else
  "$PY" tools/markdown-syntax-lint.py "$@" || rc=$?
fi
echo
# 第 3 步是 advisory: formal-style-scan 只在 5b 作人工顾问用, 退出码恒 0, 也不并入 rc。
# 课程体例上「把」是通用书面处置式(全站数百处), 判据 ba(把→将)属纯语体偏好, 不拦提交;
# 全站基线记于技能 lqc 参考的「把/将 债务」一节, 逐章在各自重做轮次清理。
echo "== 3/3 书面语体扫描 (formal-style-scan, advisory, 不影响退出码) =="
# 只留「有替换词」的规则行(丢掉 [仅登记] 的纯提示), 丢掉判据与上下文, 免得刷屏。
# 注意: 该脚本只收一个位置参数(传多个会被 argparse 拒), 所以逐文件跑。
for f in "$@"; do
  "$PY" tools/formal-style-scan.py "$f" --top 0 2>&1 | grep -E '^【' | grep -v '仅登记' || true
done
echo
if [ "$rc" = "0" ]; then
  echo "体检通过: 无 A/B 级错误。"
elif [ -n "$strict" ]; then
  echo "体检未通过(严格模式): 存在 W 级体例提示, 需先处理才能提交。"
else
  echo "体检未通过: 存在 A/B 级错误, 请修好再提交; 若只是 W 级体例提示, 加 --strict 才会拦。"
fi
exit "$rc"
