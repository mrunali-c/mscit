import numpy as np 
#pip install numpy 
x1=np.array([1,1,1,-1,1,-1,1,1,1]) 
x2=np.array([1,1,1,1,-1,1,1,1,1]) 
b=0 
y=np.array([1,-1]) 
wtold=np.zeros((9,)) 
wtnew=np.zeros((9,)) 
bias=0 
print('first input target:1',x1) 
for i in range(0,9): 
    wtold[i]=wtold[i]+x1[i]*y[0] 
wtnew=wtold 
b=b+y[0] 
print('new wt',wtnew) 
print('new bias',b) 
print('second input target:1',x2) 
for i in range(0,9): 
    wtold[i]=wtold[i]+x2[i]*y[1] 
b=b+y[1] 
print('new wt',wtnew) 
print('new bias',b)
