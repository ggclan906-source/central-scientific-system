timeout 590 python3 build.py 2>&1 | grep -vE "INFO|glTF|Draco|Mesh|^$" | cut -c1-1500 | tail -${1:-6}
