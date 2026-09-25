#!/bin/sh
# 安装本仓库的提交前闸门。钩子文件本身( .githooks/ )已随仓库走,
# 但 core.hooksPath 写在 .git/config 里、不进版本, 每个新克隆都要跑一次本脚本。
#
#   tools/install-hooks.sh
#
# 幂等: 重复跑只会把指向改对, 不会叠加。
set -u
cd "$(git rev-parse --show-toplevel)" || exit 1

HOOKS=".githooks"
HOOK="$HOOKS/pre-commit"

if [ ! -f "$HOOK" ]; then
  echo "找不到 $HOOK, 确认当前目录是本仓库的根" >&2
  exit 1
fi
# 钩子文件要可执行, 否则 git 会绕过 shebang 改用 sh 跑(内容仍是 POSIX, 故两种跑法都成立)
chmod +x "$HOOK"

cur="$(git config --local --get core.hooksPath || true)"
want="$HOOKS"
if [ "$cur" != "$want" ]; then
  git config --local "core.hooksPath" "$want"
  echo "已设置 core.hooksPath=$want${cur:+ (原为: ${cur})}"
else
  echo "core.hooksPath 已是 $want, 无需改动"
fi

echo
echo "闸门就绪。验证方式(临时埋一个错页面, 应被拦下):"
echo "  printf '# t\n\n| 甲 | 乙 |\n|---|---|\n| 1 |\n' > .t.md && git add .t.md"
echo "  git commit            # 应被拦下, 退出码非 0"
echo "  git reset -- .t.md; rm .t.md"
