# ./day.sh N : dua tap N len repo, doi 200
set -e; cd /home/claude/trananhtqta-bot.github.io; N=$(printf %02d $1); f=fbanh/2026-12/PHIM-gio-toi-toi-ve-$N.mp4; mkdir -p fbanh/2026-12; cp /home/claude/phim/ra/tap-$1.mp4 $f; git add $f; git commit -qm "Phim Gio toi, toi ve tap $1 [Lumy]" -m "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01393CDQnipJh868AKoWMvWc"
for i in 1 2 3; do git push -q origin HEAD:main && break; git fetch -q origin; git rebase -q origin/main; done
for i in $(seq 50); do c=$(curl -s -o /dev/null -w '%{http_code} %{size_download}' https://thaibinh.shop/$f || true); [ "${c%% *}" = 200 ] && break; sleep 8; done; echo "https://thaibinh.shop/$f $c"; stat -c %s $f
