import math 
a0=-1 
t=-1 
w10=float(input('enter the weight of first network: ')) 
b10=float(input('enter the base of first network: ')) 
w20=float(input('enter the weight of second network: ')) 
b20=float(input('enter the base of second network: ')) 
c=float(input('enter the learning coefficient: ')) 
 
n1=float(w10*c+b10) 
a1=math.tanh(n1) 
n2=float(w20*c+b20) 
a2=math.tanh(float(n2)) 
 
e=t-a2 
s2=2*(1-a2*a2)*e 
s1=(1-a2*a2)*w20*s2 
w21=w20-(c*s2*a1) 
w11=w10-(c*s2*a0) 
b21=b20-(c*s2) 
b11=b10-(c*s1) 
print('updated weights of first network: ', w21) 
print('updated base of first network: ', b21) 
print('updated weights of second network: ', w11) 
print('updated base of second network: ', b11) 