# acha a transformação (escala+giro+deslocamento) de uma imagem menor dentro da maior
import cv2, numpy as np, json
def acha(pequena, grande, init):
    a=cv2.imread(pequena,0); b=cv2.imread(grande,0)
    s=cv2.SIFT_create(6000)
    ka,da=s.detectAndCompute(a,None); kb,db=s.detectAndCompute(b,None)
    m=cv2.BFMatcher().knnMatch(da,db,k=2)
    g=[x for x,y in m if x.distance<0.75*y.distance]
    pa=np.float32([ka[x.queryIdx].pt for x in g]); pb=np.float32([kb[x.trainIdx].pt for x in g])
    M,inl=cv2.estimateAffinePartial2D(pa,pb,method=cv2.RANSAC,ransacReprojThreshold=4)
    sc=np.hypot(M[0,0],M[1,0]); ang=np.degrees(np.arctan2(M[1,0],M[0,0]))
    print(pequena,'->',grande,'matches',len(g),'inliers',int(inl.sum()),'escala %.4f giro %.2f tx %.1f ty %.1f'%(sc,ang,M[0,2],M[1,2]),'(chute',init,')')
    return M.tolist()
r={'f0_in_w1':acha('img/f0.png','img/wide1.png',(388/720,318,422)),
   'w1_in_w2':acha('img/wide1.png','img/wide2.png',(460/1024,282,422))}
json.dump(r,open('img/alinhamento.json','w'),indent=1)
