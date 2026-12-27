G=/home/claude/godot/Godot_v4.6-stable_linux.x86_64
for m in "$@"; do timeout 280 $G --headless --path godot --fixed-fps 60 -- $m 2>&1 | grep -E "^OK|ОШИ|SCRIPT|ВЫСОК" | cut -c1-200 | awk -v m=$m '/^OK/{n++;next}{print}END{print "== " m " " n+0 " OK"}'; done
