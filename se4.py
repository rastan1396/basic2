#1
for gh in range(0, 20):
    print("tedad ghadam ha %s ta ast" %gh )

#2
gh = 0
while gh<10000:
    j=input("residi khune? yes/no")
    if j == yes: 
        print("tedad ghadam ha %s ta ast", %gh)
        break
    else:
        gh += 1

#3
addad=int(input("yek addad vared konid: "))
i=2
while i<=addad:
    print(i)
    i=i+2
    
#4
m = 0
enemy=10
while enemy== 0:
    koshte = int(input("chand ta enemy koshti?"))
    enemy = enemy-koshte
    m=m+1
print("tedad marhale: %s" %m)

#5
zaraban = 70
water = 14
while zaraban<100 and water>3:
    print("az kooh bala boro")
	zaraban = zarabn -10
    water=water -1
    
    
#6
m = 0
life=7
enemy=10
i=7
while i>=7:
    koshte = int(input("chand ta enemy koshti?"))
    enemy = enemy-koshte
    m=m+1
    life=life-1
    if enemy == 0 and life > 0:
        print("you win!!")
        break
    elif life == 0 and enemy > 0:
        print("you lose!!")
        break 
    else:
        print("tedad marhaleha : %s" %m)

print("tedad doshman haye zande: %s" %enemy)

#7
import turtle
t=turtle.Turtle()
t.shape('turtle')
t.pensize(10)
t.speed(1)
t.rt(30)
gh = 0
while gh<10000:
    j=input("residi khune? yes/no")
    if j == "yes": 
        print("tedad ghadam ha %s ta ast" %gh)
        break
    else:
        gh += 1
        t.fd(50)
        
#8
m = 0
life=7
enemy=10
i=7
while i>=7:
    koshte = int(input("chand ta enemy koshti?"))
    enemy = enemy-koshte
    m=m+1
    life=life-1
    if enemy == 0 and life > 0:
        print("you win!!")
        break
    elif life == 0 and enemy > 0:
        print("you lose!!")
        break 
    else:
        print("tedad marhaleha : %s" %m)

print("tedad doshman haye zande: %s" %enemy)
