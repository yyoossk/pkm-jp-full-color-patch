from PIL import Image
def sheet(ps,out):
    im=Image.new('RGB',(160*min(6,len(ps)),144*((len(ps)+5)//6)))
    for k,p in enumerate(ps): im.paste(Image.open(p),((k%6)*160,(k//6)*144))
    im.save(out)
