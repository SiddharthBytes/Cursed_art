import math
import random
from PIL import Image, ImageDraw
import streamlit as st


width=canva_width
height=canava_height


center_y=height/2#half  of height 
center_x=width/2#half of width
#by marking center of both axes we can find the center of canva

image = Image.new("RGB", (width,height),canva_color)#this create a page but takes the canva's parameters from the setting
draw =ImageDraw.Draw(image)# same as the upper line


def right_angle_pattern():
        #you know its the hardest pattern i have written but some how its the worst at looks among them all
        #and you should'nt use tan because it can give values in infinity in real life but not in python
        p_c=st.container()

        step=p_c.number_input('please enter how far should the next particle land',min_value=15,max_value=8000,value=100)
        cos_freq=p_c.slider('define the Frequency of cos',0.0001,0.2,0.0023,format='%.4f',step=0.0001)
        #so '%.4f' this line said the streamlit make all value 4 decimal like if input is 0.02 it will be 0.0200
        sin_freq=p_c.slider('define the Frequency of sin',0.0001,0.2,value=0.0059,format='%.4f',step=0.0001)
        
        cos_bender=p_c.slider('define the bending point of cos',0.0,0.2,value=0.032,step=0.001)
        
        sin_bender=p_c.slider('define the bending point of sin',0.0,0.2,value=0.045,step=0.001)
        
        for p in range(180):

                x= random.uniform(0,width)#here X and Y are codinets actulluly axes
                y=random.uniform(0,height)
   
                for sp in range (180):
                        dx=x-center_x#horizontal distance from the center
                        dy=y-center_y    
                        #vertical distance from the  center

        
                angle= math.atan2(dx,dy)+math.pi/2#if you have studied about pi then
                        #you can understastand that work of pi/2 it helps create a diffrent particles with diffrent angle in the circle
                        #and this line math.atan2 means it creates a angle from particles
        

                angle+=math.cos(angle*cos_bender)*cos_bender
                angle+= math.sin(angle*sin_freq)*sin_bender
 
                nx=x+math.cos(angle)*step#next place when x particle will land
        
                ny=y+math.sin(angle)*step#next place when y particle will land

                draw.line((x,y,nx,ny),fill=(80,210,255),width=1)

        left_over='left_particle.png'
        st.image(image)

#honestly i haveno idea how strange pattern can it make

