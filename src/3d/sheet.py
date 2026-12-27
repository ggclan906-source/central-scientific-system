import sys
from PIL import Image
n=sys.argv[1:]; S=Image.new('RGB',(1920,540*((len(n)+1)//2)))
for i,k in enumerate(n): S.paste(Image.open(f'shots/{k}.png').convert('RGB').resize((960,540)),((i%2)*960,(i//2)*540))
S.save('t.jpg',quality=88)
