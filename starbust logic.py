import math
import random
from PIL import Image, ImageDraw

image = Image.new("RGB", (width,height),canva_color)
draw =ImageDraw.Draw(image)
def starbust():
        starbust_c=st.container()
        
        rays=starbust_c.slider('please enter the number of rays',12,300,102)
        
        colors=color_picker(name='StaRBurSt',key='colors')
        
        length=starbust_c.slider('please enter the length of the rays its taken in pixel',40,1800,900)        
        
        for picle in range(rays):#if you wonder picle then dont wonder its my code i have written it so i can put anything i want 
                                #get it i can write anything like even gojo,muzan,michle litrally anything

                angle=picle*(2*math.pi/rays)#this mark the diffrence of angele between movement of each particle
                #if you dont understand this its just 2*pi*r its perimeter of circle 
                
                #e_x and e_y dont stand for anything they are the name i just gave 
                e_x=center_x+math.cos(angle)*length
                e_y=center_y+math.sin(angle)*length
                
                draw.line((center_x,center_y,e_x,e_y),
                          fill=colors,
                          width=1)
        path='starbust.png'
        
        
