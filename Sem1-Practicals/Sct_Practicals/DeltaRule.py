import math

print('using 3 inputs, 3 weights, 1 output')
x1 = [0.3, 0.5, 0.8]
w1 = [0.1, 0.1, 0.1]
t = 1
a = 0.1
diff = 1

while diff > 0.4:
    yin = 0
    for i in range(0, 3):
        yin += x1[i] * w1[i]
    yin += 0.25
    yin = round(yin, 3)
    print('yin', yin)

    diff = abs(t - yin)
    diff = round(diff, 3)
    print('target:', t)
    print('Error:', diff)

    new1 = []
    for i in range(0, 3):
        wnew1 = w1[i] + a * diff * x1[i]
        wnew1 = round(wnew1, 2)
        new1.append(wnew1)
    w1 = new1
    print('w1new:', w1)
