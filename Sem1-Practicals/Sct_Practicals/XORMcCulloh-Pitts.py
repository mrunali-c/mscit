import numpy as np 
print("Enter weights") 
w11=int(input("Weight w11:")) 
w12=int(input("Weight w12:")) 
w21=int(input("Weight w21:")) 
w22=int(input("Weight w22:")) 
v1=int(input("Weight v1:")) 
v2=int(input("Weight v2:")) 
 
print("Enter threshold values") 
theta=int(input("theta:")) 
 
x1=np.array([0,0,1,1]) 
x2=np.array([0,1,0,1]) 
t=np.array([0,1,1,0]) 
z1=np.zeros((4,)) 
z2=np.zeros((4,)) 
y=np.array((4,)) 
 
zin1=np.zeros((4,)) 
zin2=np.zeros((4,)) 
zin1=(x1*w11)+(x2*w21) 
zin2=(x1*w12)+(x2*w22) 
 
print("z1", zin1) 
print("z2", zin2) 
for i in range(0,4): 
    if zin1[i] >= theta: 
        z1[i]=1 
    else: 
        z2[i]=0 
    if zin2[i]>=theta: 
        z2[i]=1 
    else: 
        z2[i]=0 
yin=np.array([]) 
yin=(z1*v1)+(z2*v2) 
 
for i in range(0,4): 
    if yin[i]>=theta: 
        yin[i]=1 
    else: 
        yin[i]=0 
print("yin", yin)
print("output of net") 
y=y.astype(int) 
print("y",y) 
print("t",t) 