#!/usr/bin/env bash
# 敏感信息门禁：唯一实现。CI（.github/workflows/ci.yml 的 sensitive-check）与
# 本地自查跑同一份脚本，不要在别处再抄一份正则。
# 规则说明与占位符约定见 .claude/skills/case-induction/SKILL.md 硬性规则 7。
#
# 用法：
#   bash scripts/case-induction/sensitive_check.sh            # 仓库门禁：拦 dump/review 入库 + 扫默认目录
#   bash scripts/case-induction/sensitive_check.sh PATH...    # 仅扫指定文件/目录（供 workflow 校验生成物）
# PATH 相对仓库根（脚本会先 cd 到仓库根）。
set -uo pipefail

REPO_ROOT=$(git rev-parse --show-toplevel 2>/dev/null || (cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd))
cd "$REPO_ROOT" || exit 1

fail=0

if [ "$#" -gt 0 ]; then
  SCAN_PATHS=("$@")
  CHECK_TRACKED=false
else
  SCAN_PATHS=(docs case-induction .claude/skills)
  CHECK_TRACKED=true
fi

# 1) 案例归纳原始数据（dump）与检查单（review）禁止入库：
#    含 issue 正文与评论原文，可能带内网标识，进 git 历史后不可逆。
#    仅全仓门禁模式检查；显式传路径时只扫生成物。
if [ "$CHECK_TRACKED" = true ] && git rev-parse --git-dir >/dev/null 2>&1; then
  files=$(git ls-files)
  ls_rc=$?
  if [ "$ls_rc" -ne 0 ]; then
    echo "::error::git ls-files 执行失败（rc=$ls_rc），无法确认 dump/review 是否入库"
    exit 1
  fi
  tracked=$(printf '%s\n' "$files" | grep -E -- '^case-induction/(dump|review)-.*\.md$')
  trc=$?
  if [ "$trc" -gt 1 ]; then
    echo "::error::检查入库文件列表时 grep 异常退出（rc=$trc）"
    exit 1
  fi
  if [ -n "$tracked" ]; then
    echo "::error::case-induction 下的 dump/review 禁止入库，请放到仓库外本地使用"
    echo "$tracked"
    fail=1
  fi
fi

# 2) 归纳产物 / 案例库 / 决策树（或显式传入的生成物）不得含内部标识与凭据。
#    注：部署与使用手册类页面（有意公开服务名 / 镜像示例）不在默认扫描范围内。
for d in "${SCAN_PATHS[@]}"; do
  if [ ! -e "$d" ]; then
    echo "::error::扫描路径不存在：$d（门禁 fail-closed，请检查工作目录 / 仓库结构）"
    exit 1
  fi
done

pattern='(10\.[0-9]{1,3}|172\.(1[6-9]|2[0-9]|3[01])|192\.168)\.[0-9]{1,3}\.[0-9]{1,3}'
pattern="$pattern|[A-Za-z0-9][A-Za-z0-9.-]*\.internal"
pattern="$pattern|base_image/ascend-ci"
pattern="$pattern|liqo\.io/managed-by-namespace-map[[:space:]]*[=:][[:space:]]*[^[:space:]<>]+"
pattern="$pattern|opensourceways/ascend-ci-deployment/(pull|issues)/[0-9]+"
pattern="$pattern|ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}"
pattern="$pattern|-----BEGIN [A-Z ]*PRIVATE KEY-----"
hits=$(grep -rnE -- "$pattern" "${SCAN_PATHS[@]}")
grep_rc=$?
if [ "$grep_rc" -ne 0 ] && [ "$grep_rc" -ne 1 ]; then
  echo "::error::grep 执行失败（rc=$grep_rc，可能是 grep 缺失或异常退出），敏感信息门禁 fail-closed"
  fail=1
elif [ -n "$hits" ]; then
  echo "::error::命中内部标识或凭据，请按 SKILL.md 硬性规则 7 替换为占位符"
  echo "$hits"
  fail=1
fi

if [ "$fail" -ne 0 ]; then
  echo "sensitive-check: FAILED"
else
  echo "sensitive-check: OK"
fi
exit $fail
