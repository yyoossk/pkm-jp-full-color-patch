from PIL import Image
def sheet(files,out,cols=6,scale=1):
    ims=[Image.open(f) for f in files]
    w,h=ims[0].size; rows=(len(ims)+cols-1)//cols
    S=Image.new('RGB',(w*cols,h*rows),'white')
    for i,im in enumerate(ims): S.paste(im,((i%cols)*w,(i//cols)*h))
    if scale!=1: S=S.resize((S.width*scale,S.height*scale),Image.NEAREST)
    S.save(out)
