import pygame
import os
folder = os.path.dirname(os.path.abspath(__file__))
print("By Rizwan")
pygame.mixer.init()
pygame.mixer.music.load(os.path.join(folder, "6767.mp3"))
q = input("Type /hack to hack:").lower()
n = 6666666666666666666666666666666666666666666666666666666666666666666666666666666666667777777777777777777777777777777777777777777777777777777777777777777777777777777777777
sun = 0
sum=0
if q=="/hack" :
    r = input("who to hack")
    print("hacking",r)
    for i in range(1, n+1):
        sum = sum+i
        print(sum)
    g = ("Completed hacking", r)
    print(*g)
    pygame.mixer.music.play()
input()