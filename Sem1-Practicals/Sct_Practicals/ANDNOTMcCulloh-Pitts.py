num_ip=int(input("Enter the number of inputs:")) 
print("For the", num_ip, "input calculate the net input") 
x1=[] 
x2=[] 
t=[] 
for i in range(0, num_ip): 
    ele1=int (input("x1=")) 
    ele2=int (input("x2=")) 
    out=int (input ("y=")) 
    x1.append(ele1) 
    x2.append(ele2) 
    t.append(out) 
 
w1=int(input("Enter weight value of input1:")) 
w2=int(input("Enter weight value of input2:")) 
n=[w1*i for i in x1] 
m=[w2*i for i in x2] 
Yin=[] 
 
for i in range(0,num_ip): 
    Yin.append(n[i]+m[i]) 
print("Net input") 
print("Yin=",Yin) 
Y=[] 
for i in range(0,num_ip): 
 Yin.append(n[i]+m[i]) 
print("Net input") 
print("Yin=",Yin) 
Y=[] 
 
for i in range(0,num_ip): 
    if(Yin[i]>=1): 
        ele=1 
        Y.append (ele) 
    if(Yin[i]<1): 
        ele=0 
        Y.append (ele) 
print("Y=",Y) 
print("T=",t) 
 
if Y==t: 
    print("Weight values accepted") 
else: 
    print("Weight are not suitable.") 