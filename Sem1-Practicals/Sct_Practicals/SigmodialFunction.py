import math 
x1= 0.3 
x2=0.5 
x3=0.6 
print("Values of x1=",x1) 
print("Values of x2=",x2) 
print("Values of x3=",x3) 
w1=0.2 
w2=0.1 
w3=0.3 
print("Values of w1=",w1) 
print("Values of w2=",w2) 
print("Values of w3=",w3) 
yin=x1*w1+x2*w2+x3*w3 
print("Net Input=",yin) 
funct_x1=1/(1+math.exp(-yin))    #Applying Binary sigmoidal function 
print("After applying sigmoidal function:",funct_x1) 
funct_x2=(1-math.exp(-yin))/(1+math.exp(-yin))    #Applying Bipolar sigmoidal function 
print("After applying sigmoidal function:",funct_x2) 