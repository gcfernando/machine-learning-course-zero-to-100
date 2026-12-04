def iou(a,b):
    width = max(0,min(a[2],b[2])-max(a[0],b[0]))
    height = max(0,min(a[3],b[3])-max(a[1],b[1]))
    intersection = width*height
    area = lambda q:(q[2]-q[0])*(q[3]-q[1])
    union = area(a)+area(b)-intersection
    return intersection/union if union else None
print(round(iou([0,0,2,2],[1,1,3,3]),6))
