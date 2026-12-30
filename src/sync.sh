# збирає публічну версію в репозиторій
set -e
cd /home/user/w; R=/home/user/cottage-3d
mkdir -p $R/img $R/kotedzh $R/blender $R/src
cp hub/index.html $R/index.html
python3 - <<'P'
from PIL import Image
Image.open('hub/T01.jpg').crop((0,0,1280,722)).save('/home/user/cottage-3d/img/budynok.jpg',quality=86)
Image.open('fin/03_living_to_kitchen.png').convert('RGB').save('/home/user/cottage-3d/img/kotedzh.jpg',quality=88)
P
cp -r site/. $R/kotedzh/
cp pub/cottage.blend $R/blender/cottage.blend
cp lib.py arch.py furn.py gym.py rozst.py rooms.py build.py render.py ext.py dw.py glb.py pack.py post.py tex3.py spec.py spets.py single.py pano.py pano_rooms.py pano_page.py pano.html xl.py sync.sh $R/src/
cp src/viewer.js $R/src/viewer.js; cp src/index.html $R/src/kotedzh.html; cp hub/index.html $R/src/hub.html
touch $R/.nojekyll
mkdir -p $R/src/assets/tex $R/src/assets/g; cp tex/{plank,walnut,tile_beige,conc,tile_grey,herr,oak,stonetop,lam,lam_step,slat_aspen}.png tex/tile_foto.jpg $R/src/assets/tex/; cp dl/hdri/park.exr $R/src/assets/
for n in $(grep -ohE "asset\('[a-z.-]+'" rooms.py furn.py arch.py| cut -d"'" -f2|sort -u); do cp dl/g/$n.glb $R/src/assets/g/; done
