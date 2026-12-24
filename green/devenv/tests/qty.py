from lib import *
k=sys.argv[1]; mode=sys.argv[2] if len(sys.argv)>2 else 'buy'
g=GR(rom(k),state=os.path.join(HERE,'st','mart.st')); g.wait(5)
def step(d,n=1):
    for i in range(n): g.down(d); g.wait(17); g.up(d); g.wait(10)
g.pokes(wNumBagItems,[1,0x14,50,0xff])  # キズぐすり 50
step('U'); g.press('L',4,10)
ims=[]; out=[]
def sh(t): ims.append(shotim(g)); out.append((t,g.peek(wItemQuantity)[0]))
for i in range(2): g.press('A',4,40)
sh('menu')
if mode=='sell':
    g.press('D',4,20); g.press('A',4,60); sh('bag'); g.press('A',4,60); sh('start')
else:
    g.press('A',4,60); g.press('A',4,60); sh('start')
for key in ['R','R','L','L','L','U','D','D','R','U']:
    g.press(key,4,20); sh(key)
print(k,tag(),'max',g.peek(wMaxItemQuantity)[0],out)
sheet(ims,f'st/qty_{k}_{mode}_{tag()}.png',7); g.close()
