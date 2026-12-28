# ./day.sh N YYYY-MM : dua tap N len repo, doi 200
set -e; cd /home/claude/trananhtqta-bot.github.io; N=$(printf %02d $1); f=fbanh/$2/PHIM-thue-bo-mot-ngay-$N.mp4; mkdir -p fbanh/$2; cp /home/claude/phim/ra/tap-$1.mp4 $f; git add $f; git commit -qm "Phim Thue bo mot ngay tap $1 [Lumy]" -m "${GHI:-Phim ngan}" -- $f
for i in 1 2 3 4; do git push -q origin HEAD:main && break; git fetch -q origin; git rebase -q --autostash origin/main; done
for i in $(seq 50); do c=$(curl -s -o /dev/null -w '%{http_code} %{size_download}' https://thaibinh.shop/$f || true); [ "${c%% *}" = 200 ] && break; sleep 8; done; echo "https://thaibinh.shop/$f $c"; stat -c %s $f
