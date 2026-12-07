import numpy as np 
 
def net(j_idx, w_matrix, input_pattern, threshold_val, yin_vector, y_vector): 
    temp_sum = 0 
 
    for i in range(4): 
        temp_sum += (y_vector[i] * w_matrix[i, j_idx]) 
 
    yin_vector[j_idx] = input_pattern[j_idx] + temp_sum 
 
    if yin_vector[j_idx] > threshold_val: 
        y_vector[j_idx] = 1 
    elif yin_vector[j_idx] < -threshold_val: 
 
        y_vector[j_idx] = yin_vector[j_idx] 
    else: 
        y_vector[j_idx] = -1 
 
    print("Net input (yin):") 
    print(yin_vector) 
    print("Net output (y):") 
    print(y_vector) 
    return yin_vector, y_vector 
 
print("Discrete Hopfield Network") 
theta = 0 
x = np.array([1, 1, 1, -1]) 
 
w = np.outer(x, x) 
print("Weight matrix with self connection") 
print(w) 
 
for i in range(4): 
    w[i,i] = 0 
 
print("Weight matrix without self connection") 
print(w) 
 
print("Given input pattern for testing") 
x1 = np.array([1, 1, 1, -1]) 
y = np.array([1, 1, 1, -1], dtype=float) 
 
print("By asynchronous updation method:") 
print("The net input calculated is :") 
yin = np.array([0, 0, 0, 0], dtype=float) 
 
print("\nUpdating neuron 1 (index 0):") 
yin, y = net(0, w, x1, theta, yin, y) 
 
print("\nUpdating neuron 4 (index 3):") 
yin, y = net(3, w, x1, theta, yin, y) 
 
print("\nUpdating neuron 3 (index 2):") 
yin, y = net(2, w, x1, theta, yin, y)