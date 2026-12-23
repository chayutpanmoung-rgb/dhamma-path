from PIL import Image
o=Image.new('RGB',(2000,760*3))
for i,k in enumerate('456'): o.paste(Image.open(f'/tmp/hb/b{k}.png').convert('RGB'),(0,760*i))
o.resize((1600,1824)).save('/tmp/hb/faces.jpg',quality=90)
o=Image.new('RGB',(2220,2100))
for i,k in enumerate('456'): o.paste(Image.open(f'/tmp/hb/a{k}.png').convert('RGB').crop((0,120,2220,820)),(0,700*i))
o.save('/tmp/hb/bodies.jpg',quality=90)
