# usage: roll.sh DONE_NAME NEXT_NAME  -- checks DONE draft, marks drafted, marks NEXT running
cd /c/git/RandomClaude/books/sim
for i in 1 2 3; do out=$(python tools/check.py drafts/$1.md); [ "$out" = clean ] && break; done
echo "$1: $out"
[ "$out" = clean ] && sed -i "s/| $1 | running |/| $1 | drafted |/" editorial/ROLLOUT.md
[ -n "$2" ] && sed -i "s/| $2 | queued |/| $2 | running |/" editorial/ROLLOUT.md
grep -c "| running |" editorial/ROLLOUT.md
