cd "$(dirname "$0")"; rm -f s/*; ls ../ada-son/*/index.html | xargs -n1 dirname | xargs -n1 basename | grep -v is-yeri > liste2
( echo ana; cat liste2 ) | xargs -P 2 -I{} bash kos.sh ${1:-mobil} {}
python3 oku.py
