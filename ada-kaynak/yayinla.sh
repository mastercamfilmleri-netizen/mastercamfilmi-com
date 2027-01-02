# kullanim: yayinla.sh "mesaj"  -> ada-son icerigini Ada deposuna gonderir, kaynaklari calisma dalina kaydeder
set -e
S=/tmp/claude-0/s/583914717325/scratchpad; K=/home/user/mastercamfilmi-com
IMZA="

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_019CgoM5VsLaA7YD8h6s9qRp"
[ -f $S/ada-son/montaj-ve-kargo-ile-gonderim/index.html ] && [ -f $S/ada-son/favicon.ico ] || { echo "derleme eksik"; exit 1; }
(cd $S && timeout 100 node hesap.js) || { echo "hesaplayici testi gecmedi"; exit 1; }
cd $S/uzak; git pull -q --ff-only
[ -f $S/ada-son/index.html ] && [ "$(cat $S/ada-son/CNAME)" = adacamfilmi.com ]
find . -mindepth 1 -maxdepth 1 ! -name .git -exec rm -rf {} +; cp -a $S/ada-son/. .
git add -A; git diff --cached --stat | tail -1; git commit -qm "$1$IMZA"; git push -q origin main; H=$(git rev-parse --short=7 HEAD)
cd $S/mim; cp *.py $K/ada-kaynak/mim/; cp ilceuzun/*.txt $K/ada-kaynak/mim/ilceuzun/; cp $S/yayinla.sh $S/hesap.js $K/ada-kaynak/
cd $K; git add ada-kaynak; git commit -qm "Kaynaklar: $1$IMZA"; git push -q origin claude/amazing-goldberg-0k393x
for i in $(seq 20); do R=$(gh api 'repos/mastercamfilmleri-netizen/Ada/actions/runs?per_page=1' --jq '.workflow_runs[0]|.head_sha[0:7]+" "+.status+" "+(.conclusion//"")'); case "$R" in "$H"*completed*) break;; esac; sleep 3; done; echo "$R"
