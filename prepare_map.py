from PIL import Image,ImageDraw,ImageFont
import shapefile,os,math
from shapely.geometry import shape,box,Point
from shapely.ops import polygonize,unary_union
b=box(89,-23,145,32)
sf=shapefile.Reader(os.path.expanduser('~/.local/share/cartopy/shapefiles/natural_earth/physical/ne_10m_coastline.shp'))
ls=[shape(s.__geo_interface__).intersection(b) for s in sf.iterShapes(bbox=b.bounds)]
ocean=next(p for p in polygonize(unary_union(ls+[b.boundary])) if p.contains(Point(92,-10)))
land=b.difference(ocean).simplify(.035)
print(land.area,len(land.geoms))
import pickle
pickle.dump(land,open('/tmp/land','wb'))
