# быстрая сборка: снаружи ничего не менялось; вырезание наложений и расчёт видимости идут параллельно
cd /home/claude/css3d; G=/home/claude/godot/Godot_v4.6-stable_linux.x86_64; date
bash b.sh 8 | tee b.log; grep -q Traceback b.log && exit; date; [ "$1" = o ] && { python3 mkout9.py && python3 mkout10.py && python3 mkout17.py && python3 mkout25.py && python3 mkout26.py && python3 outside.py 2>&1 | grep -E 'снаружи|калитка|травы|Error|line'; }; python3 mksigns.py 2>&1 | tail -1 | cut -c1-200
python3 fixglb.py 2>&1 | tail -1; date
(python3 -I pvs.py > pvs.log 2>&1; tail -1 pvs.log | cut -c1-200) &
timeout 900 $G --headless --path godot --import > imp.log 2>&1; python3 fiximp.py | grep -qv "mip 0" && timeout 900 $G --headless --path godot --import >> imp.log 2>&1; grep -E "SCRIPT|Parse" imp.log | head; date; wait; date; echo ГОТОВО
