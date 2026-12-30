#!/usr/bin/env bash
# 敏感信息门禁：唯一实现。CI（.github/workflows/ci.yml 的 sensitive-check）与
# 本地自查跑同一份脚本，不要在别处再抄一份正则。
# 规则说明与占位符约定见 .claude/skills/case-induction/SKILL.md 硬性规则 7。
#
# 用法：bash scripts/case-induction/sensitive_check.sh
set -uo pipefail

REPO_ROOT=$(git rev-parse --show-toplevel 2>/dev/null || (cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd))
cd "$REPO_ROOT" || exit 1

fail=0

# 1) 案例归纳原始数据（dump）与检查单（review）禁止入库：
#    含 issue 正文与评论原文，可能带内网标识，进 git 历史后不可逆。
if git rev-parse --git-dir >/dev/null 2>&1; then
  tracked=$(git ls-files | grep -E '^case-induction/(dump|review)-.*\.md$' || true)
  if [ -n "$tracked" ]; then
    echo "::error::case-induction 下的 dump/review 禁止入库，请放到仓库外本地使用"
    echo "$tracked"
    fail=1
  fi
fi

# 2) 归纳产物 / 案例库 / 决策树不得含内部标识与凭据。
#    注：部署与使用手册类页面（有意公开服务名 / 镜像示例）不在扫描范围内。
SCAN_DIRS=(docs case-induction .claude/skills)
for d in "${SCAN_DIRS[@]}"; do
  if [ ! -d "$d" ]; then
    echo "::error::扫描目录不存在：$d（门禁 fail-closed，请检查工作目录 / 仓库结构）"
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
hits=$(grep -rnE "$pattern" "${SCAN_DIRS[@]}")
grep_rc=$?
if [ "$grep_rc" -eq 2 ]; then
  echo "::error::grep 执行失败（rc=2），敏感信息门禁无法判定"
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
