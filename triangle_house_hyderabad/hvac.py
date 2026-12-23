from helpers import coll,mat,box,cyl,route
def build():
 c=coll("07_HVAC_VENTILATION"); duct=mat("Vent duct",(.55,.58,.60),.45,.25); unit=mat("HVAC equipment",(.22,.25,.28),.4)
 box("Split AC indoor unit",(7.9,5.8,2.65),(.85,.22,.28),unit,c); box("AC outdoor unit",(8.7,7.4,.65),(.75,.42,.65),unit,c)
 route("AC line set",[(7.9,5.8,2.5),(8.2,6.8,2.5),(8.7,7.4,.8)],.025,duct,c)
 cyl("Living ceiling fan",(5,2.5,2.75),.52,.05,unit,c); cyl("Bedroom ceiling fan",(6,4.6,2.75),.48,.05,unit,c)
 box("Bathroom exhaust grille",(1.5,6.8,2.8),(.25,.08,.16),duct,c)
 c["engineering_note"]="Equipment placeholders; cooling load, airflow, acoustics and condensate sizing not calculated."
 return c
