from helpers import coll,mat,cyl
def build():
 c=coll("08_LANDSCAPE"); soil=mat("Planter soil",(.20,.13,.08)); leaf=mat("Foliage",(.12,.32,.16))
 for i,(dx,dy,r) in enumerate([(-.35,-.2,.18),(.28,.18,.22),(0,.42,.14)]):
  cyl("Courtyard soil "+str(i),(2.85+dx,2.55+dy,.42),r,.55,soil,c); cyl("Plant canopy "+str(i),(2.85+dx,2.55+dy,.88),r*1.8,.75,leaf,c)
 return c
