rm -f /tmp/rss.txt; (while sleep 1; do ps -C Godot_v4.6-stable_linux.x86_64 -o rss= >> /tmp/rss.txt; done) & M=$!
bash sh.sh "$1" "$2" ${3:-2}; kill $M; echo "пик МБ $(( $(sort -n /tmp/rss.txt | tail -1)/1024 ))"
