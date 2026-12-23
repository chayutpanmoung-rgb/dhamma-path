from PIL import Image,ImageDraw,ImageFont
import subprocess
fp=subprocess.run("fc-list :lang=th file | sed 's/: *$//;s/:.*//'",shell=True,capture_output=True,text=True).stdout.split('\n');f=next((x for x in fp if 'arabun' in x and 'old' in x),fp[0]);F=ImageFont.truetype(f,40)
N={4:'ชั้น 4 ดุสิต ท้าวสันดุสิต',5:'ชั้น 5 นิมมานรดี ท้าวสุนิมมิต',6:'ชั้น 6 ปรนิมมิตวสวัตดี ท้าววสวัตดี'}
o=Image.new('RGB',(1700+760,3*760),'#efece6');d=ImageDraw.Draw(o)
for i,k in enumerate((4,5,6)):
    o.paste(Image.open(f'/tmp/hb/R{k}.png').convert('RGB'),(0,i*760));o.paste(Image.open(f'/tmp/hb/s{k}.jpg').resize((760,760)),(1700,i*760));d.text((18,i*760+8),N[k],fill='#3a2a20',font=F);d.line((0,i*760,o.width,i*760),fill='#b9ae9e',width=2)
o.save('/home/claude/real/rev/lord_456.jpg',quality=88);print(o.size,f)
