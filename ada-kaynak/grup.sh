# kullanim: grup.sh slug slug...  kurar, eksik kelime varsa durur, testleri calistirir
S=/tmp/claude-0/s/583914717325/scratchpad; cd $S/mim
K=$(python3 kur4.py) || exit 1; echo "$K" | grep eksik; echo "$K" | grep -q 'kalir) \[\]' || exit 1
python3 hiz.py | tail -1; cd $S; pkill -f "http.server 8123"; (cd ada-son && python3 -m http.server 8123 >/dev/null 2>&1 &); sleep 1
(python3 son.py | tail -1) & a=$!; (node c5.js | tail -1) & b=$!; (node mim/tik3.js ada-son | tail -1) & c=$!; wait $a $b $c
rm -f lh/s/*; printf '%s-cam-filmi\n' "$@" | xargs -P 2 -I{} bash lh/kos.sh mobil {}; python3 lh/oku.py | head -5
