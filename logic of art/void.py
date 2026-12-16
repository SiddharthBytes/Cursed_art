from PIL import Image,ImageDraw
import math

canva_size=(900,900)
canva_colour=(0,0,0)
image=Image.new("RGB",canva_size,canva_colour)
draw=ImageDraw.Draw(image)

color=(255,255,255)

line_segmenets=1200
def void():
        #i find this by accident when creating the spiral when i accidently altered the values of n_a and n_r
        line_segm=1200# a wise man said some of the best things wer found by accident
        
#a_d stands for angle diffrence and r_d for radius diffrence
        a_d=0.8
        r_d=0.3
                        
        for pt in range(line_segm):
               
                angle=pt*a_d
                radius=pt*r_d

                x=450+math.cos(angle)*radius
                
                y=450-math.sin(angle)*radius
                
                n_r=(pt+1)*a_d#by multiplying angle with radius we  can get a void like structure
                n_a=(pt+1)*r_d

                n_x=450+math.cos(n_a)*n_r
                n_y=450-math.sin(n_a)*n_r

                

                draw.line((x,y,n_x,n_y),
                          fill=color,
                          width=3)
        image.show()
void()