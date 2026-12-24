# push.sh a b c : đưa video a..b lên web, bỏ các video 1..c đã hẹn giờ xong
set -e
cd /home/claude/v120; python3 - $1 $2 ${3:-0} <<'P'
import json,sys,shutil,os
R='/home/claude/trananhtqta-bot.github.io/';L=json.load(open('lich.json'))
for x in L[int(sys.argv[1])-1:int(sys.argv[2])]:
    s=f"out/VT_{x['n']:03d}.mp4";assert os.path.getsize(s)<24e6,s;os.makedirs(os.path.dirname(R+x['path']),exist_ok=True);shutil.copy(s,R+x['path'])
for x in L[:int(sys.argv[3])]:
    if os.path.exists(R+x['path']):os.remove(R+x['path'])
P
cd /home/claude/trananhtqta-bot.github.io
python3 - $1 $2 ${3:-0} <<'P'
import json,sys,subprocess
L=json.load(open('/home/claude/v120/lich.json'));a,b,c=map(int,sys.argv[1:])
tr=set(subprocess.run(['git','ls-files'],capture_output=True,text=True).stdout.split('\n'))
rm=[x['path'] for x in L[:c] if x['path'] in tr]
if rm:subprocess.run(['git','rm','-q','--cached','--sparse',*rm],check=True)
ad=[x['path'] for x in L[a-1:b]];subprocess.run(['git','update-index','--no-skip-worktree',*[p for p in ad if p in tr]] ,check=True) if any(p in tr for p in ad) else 0
subprocess.run(['git','add','--sparse',*ad],check=True)
P
git commit -qm "Video page Vo Tri so $1 den $2 [Lumy]"; git pull -q --rebase origin main; git push -q origin HEAD:main; git log -1 --format=%h; git diff --stat HEAD~1 | tail -1; git ls-tree -r -l HEAD | awk '{s+=$4}END{print s/1e6,"MB"}'
