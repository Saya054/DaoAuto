import time
mark = True
timer = 0
while mark:
    a = 1
    b = 2
    c =3
    if a == 1 and b==2 and c ==4:
        mark = False
    elif a == 1 and b == 2 and timer <= 12:
        time.sleep(0.5)
        timer += 0.5
    elif a == 1 and b==2 and timer > 12:
        mark = False
    else:
        time.sleep(0.5)
    print(timer)
print('end')