# รอ แล้วต่อภาพ a+b
python3 -c "
from PIL import Image
for k in '$1'.split():
    a=Image.open(f'/tmp/hb/a{k}.png').convert('RGB');b=Image.open(f'/tmp/hb/b{k}.png').convert('RGB');o=Image.new('RGB',(max(a.width,b.width),a.height+b.height),'#efece6');o.paste(a,(0,0));o.paste(b,(0,a.height));o.save(f'/tmp/hb/ab{k}.jpg',quality=88)"
