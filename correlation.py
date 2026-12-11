import numpy as np
hand=[17,15,19,17,21]
height=[150,154,169,172,175]
r=np.corrcoef(hand,height)[0,1]
print("correlation coeffient =",r)