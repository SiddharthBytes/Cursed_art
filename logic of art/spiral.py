from PIL import Image,ImageDraw
import math

canva_size=(500,500)
canva_colour=(255,255,255)
image=Image.new("RGB",canva_size,canva_colour)
draw=ImageDraw.Draw(image)

color=(0,0,0)

line_segmenets=1200
def spiral():
    angle_diffrenece=0.5
    radius_difference=0.5

    for particle in range(line_segmenets):
        angle=particle*angle_diffrenece
        radius=particle*radius_difference

        x=canva_size[0]//2+math.cos(angle)*radius
        y=canva_size[1]//2+math.sin(angle)*radius

        new_radius=(particle+1)*radius_difference
        new_angle=(particle+1)*angle_diffrenece\

        new_y=canva_size[1]//2+math.sin(new_angle)*new_radius
        new_x=canva_size[0]//2+math.cos(new_angle)*new_radius

        draw.line((x,y,new_x,new_y),fill=color,width=1)
    image.show()
spiral()