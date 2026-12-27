cd /home/claude/css3d; G=/home/claude/godot/Godot_v4.6-stable_linux.x86_64
python3 mksigns.py 2>&1 | tail -2 | cut -c1-300; python3 posty24.py 2>&1 | tail -2 | cut -c1-300; python3 fixglb.py 2>&1 | tail -1 | cut -c1-200
(python3 -I pvs.py > pvs.log 2>&1; tail -1 pvs.log | cut -c1-200) &
timeout 1200 $G --headless --path godot --import > imp.log 2>&1; python3 fiximp.py | grep -qv "mip 0" && timeout 900 $G --headless --path godot --import >> imp.log 2>&1; grep -E "SCRIPT|Parse" imp.log | head -5; wait; date; echo ГОТОВО
