
from fasthtml.common import *


import os
from pathlib import Path
from PIL import Image,ImageDraw
import math
import random

# but we also need to convert the images we generate directly usable in brower 
#we can do that using these library
from io import BytesIO
import base64

BASE_DIR=Path(__file__).parent

app, rt= fast_app(static_path=BASE_DIR,
                  secret_key=os.getenv("SESSION_SECRET", "local-dev-only"),)
app=app
#lets start by defining the app and the router



#sidebar so i have tried my best mimick my old sidebar  but i saw that it looks trash so i am adding something new 
def main_sidebar(current_page):
    
    return Div(
        H3('NAVIGATION'),
        Label(A('Home',href='/',
                style={'color':'#e20202' if 'home_page'==current_page else '#62A9F8'},
                       )),
              
        Label(A('Art',href='/art_page',
              style={'color':'#e20202' if 'art_page'==current_page else '#62A9F8'
                     })),

    
        Label(A('About',href='/settings',
                      style={'color':'#e20202' if 'settings'==current_page else '#62A9F8'
                             })),
       
        style={
            'width': '200px',
            'min-height': '100vh',
            'padding': '20px',
            'color': '#ffffff',
            'background-color': "#131353",
            })


#then there is the art sidebar that allows the user to choose the art they are intrested in        
def art_sidebar(current_page):

    return Div(
        H3('Art_Choice'),
        
        
        Label(A('Spiral',href='/art_page/spiral',
                style={'color':'#e20202' if 'spiral'==current_page else '#62A9F8',
                       'text-decoration':'none'})),
        
        
        Label(A('Void',href='/art_page/void',
                style={'color':'#e20202' if 'void'==current_page else '#62A9F8',
                       'text-decoration':'none'})),
        
        Label(A('Starburst',href='/art_page/starburst',
                style={'color':'#e20202' if 'starburst'==current_page else '#62A9F8',
                       'text-decoration':'none'})),
        
        
        Label(A('Blue_Engima',href='/art_page/blue_enigma',
                style={'color':'#e20202' if 'blue_enigma'==current_page else '#62A9F8',
                       'text-decoration':'none'})),

        
        style={'width': '200px',
                'min-height': '100vh',
                'padding': '20px',
                'color': '#ffffff',
                'background-color': "#131353"})
        

def create_spiral(line_segm,angle_diffrence,radius_diffrence,color):
    canvas_size=700
    #so canva size is 700px and i am allowing the canva's size to be only square
    
    image=Image.new('RGB',(canvas_size,canvas_size),'#000000')
    draw=ImageDraw.Draw(image)

    center=canvas_size/2#this is center of both x and y since x=y(sqaure)

    past_x=center
    past_y=center# this means that spiral is starting from center of out canvas

    for pt in range(1,line_segm+1):
        
        angle=pt*angle_diffrence#so the angle is = the particle's angle that means it will give a spiral in a spiral you may see that tthe diffrenece between lines are same 
        radius=pt*radius_diffrence

        x=center+math.cos(angle)*radius
        y=center-math.sin(angle)*radius

        draw.line((past_x,past_y,x,y),
                  fill=color,
                  width=3)
        past_x=x
        past_y=y
        #so this new logic is better than the previous one it allows us to fit the same code in less line 
        #previusly we were adding lines to update particles position but this time defining that past particle are
        #equal to new particle and +1 addtion in for loops allow us to make a more reasonable approach 
    buffer=BytesIO()
    image.save(buffer,format='PNG')
    image_data=base64.b64encode(buffer.getvalue()).decode()

    return image_data
#displaying spiral
def spiral_view(line_segm,angle_diffrence,radius_diffrence,color):
    image_data=create_spiral(
        line_segm,angle_diffrence,radius_diffrence,color
    )
    return Img(
        src=f"data:image/png;base64,{image_data}",
        style={
            'width':'500px',
            'max-width':'100%',
            'height':'auto',
            'border':'1px solid #555'#actually i dont know what 555 means i just write it because i saw it in docs
        }
    )
#since our inputs are being returned as fasthtml elements we need to convert them to something our Pillow accepts

@rt('/art_page/update_spiral')
async def update_spiral(request):
    data=await request.form()

    line_segm=int(data['line_segm'])
    angle_diffrence=float(data['angle_diffrence'])
    radius_diffrence=float(data['radius_diffrence'])
    color=data['spiral_color']

    image=spiral_view(line_segm,angle_diffrence,radius_diffrence,color)

    return image

@rt('/art_page/spiral')
def get_spiral_page():
    m_page=Div(
        H1('Spiral'),
        Form(
            Div(
                Label('Line segments'),
                
                Input(type='number',
                      name='line_segm',
                      max=2000,
                      min=1,
                      value=1200,
                      style={'background-color':'#87216E9B'})
                      ),
                      
            Div(
                P('Angle diffrence'),
                Input(
                    type='number',
                    name='angle_diffrence',
                    max=5,
                    min=0,
                    step=0.001,
                    value=0.5,
                    style={'background-color':'#87216E9B'})
            ),
            Div(
                P('Radius_diffrence'),
    
                Input(
                    type='number',
                    name='radius_diffrence',
                    max=8,
                    min=0,
                    step=0.001,
                    value=0.1,
                    style={'background-color':'#87216E9B'})
             ),
            Div(
                P('Line Color'),
                Input(
                    type='color',
                    name='spiral_color',
                    value="#99E0FA",
                    style={'background-color':'#87216E9B'})
    
             ),
                    hx_post='/art_page/update_spiral',
                    hx_trigger='input',
                    hx_target='#view',
                    hx_swap='innerHTML'
                    ),
        Div(
            H1('Spiral'),
            Div(
            spiral_view(
                1000,
                0.1,
                0.15,
                "#f1f5ee"
            ),id='view')
        ),
            style={'padding':'20px',
                'background-image':'url("/static/bg2.jpeg")',
                'background-size':'cover',
                'background-position':'center',
                'background-repeat':'no-repeat',
                'min-height':"100vh",
                'color':'#ffffff',
                'flex':'1',
    }
)
        
    return Div(
        main_sidebar('art_page'),
        m_page,
        art_sidebar('spiral'),
        style={'display':'flex',
               'min-height':'100vh'}
        
        )

def create_void(line_segm,angle_diffrence,radius_diffrence,color):
    #copypasted from spiral
    #void is pattern that i accidently discover when i alter the value of radius and angle 
    
    canvas_size=700
        #so canva size is 700px and i am allowing the canva's size to be only square
        
    image=Image.new('RGB',(canvas_size,canvas_size),'#000000')
    draw=ImageDraw.Draw(image)
    
    center=canvas_size/2#this is center of both x and y since x=y(sqaure)
    
    for pt in range(line_segm):
        radius=pt*radius_diffrence
        angle=pt*angle_diffrence

        x=center+math.cos(angle)*radius
        y=center-math.sin(angle)*radius

        new_radius=(pt+1)*angle_diffrence
        new_angle=(pt+1)*radius_diffrence

        next_x=center+math.cos(new_angle)*new_radius
        next_y=center-math.sin(new_angle)*new_radius

        draw.line((x,y,next_x,next_y),
                  fill=color,
                  width=3)
    buffer=BytesIO()
    image.save(buffer,format='PNG')
    image_data=base64.b64encode(buffer.getvalue()).decode()

    return image_data

@rt('/art_page/update_void')
async def update_void(request):
    data=await request.form()

    line_segm=int(data['void_line_segm'])
    angle_diffrence=float(data['void_angle_diffrence'])
    radius_diffrence=float(data['void_radius_diffrence'])
    color=data['void_color']
    
    image=void_view(line_segm,angle_diffrence,radius_diffrence,color)
    
    return image

def void_view(line_segm,angle_diffrence,radius_diffrence,color):
    image_data=create_void(line_segm,angle_diffrence,radius_diffrence,color)

    return Img(
        src=f'data:image/png;base64,{image_data}',
        style={
            'width':'500px',
            'max-width':'100%',
            'height':'auto',
            'border':'1px solid #555'#so here i reaseched something and found out that 555 is a color of border

        }
    )




@rt('/art_page/void')
def get_void_page():

    m_page=Div(
        H1('Void'),
        Form(
            Div(
                Label('Line segments'),
                
                Input(type='number',
                      name='void_line_segm',
                      max=2000,
                      min=100,
                      value=1200,
                      style={'background-color':"#99424978"})
                      ),
                      
            Div(
                P('Angle diffrence'),
                Input(
                    type='number',
                    name='void_angle_diffrence',
                    max=5,
                    min=0,
                    step=0.01,
                    value=0.5,
                    style={'background-color':"#99424978"})
            ),
            Div(
                P('Radius_diffrence'),
    
                Input(
                    type='number',
                    name='void_radius_diffrence',
                    max=8,
                    min=0,
                    step=0.01,
                    value=0.1,
                    style={'background-color':"#99424978"})
             ),
            Div(
                P('Line Color'),
                Input(
                    type='color',
                    name='void_color',
                    value="#99E0FA",
                    style={'background-color':"#C6182778"})
    
             ),
                    hx_post='/art_page/update_void',
                    hx_trigger='input',
                    hx_target='#view2',
                    hx_swap='innerHTML'
                    ),
        Div(
            H1('Spiral'),
            Div(
            void_view(
                1000,
                0.1,
                0.15,
                "#f1f5ee"
            ),id='view2')
        ),
            style={'padding':'20px',
                'background-image':'url("/static/bg5.jpg")',
                'background-size':'100% 100%',
                'background-position':'center',
                'background-repeat':'no-repeat',
                'min-height':'100vh',
                'flex':'1'}
)
    return Div(
        main_sidebar('art_page'),
        m_page,
        art_sidebar('void'),
        style={'display':'flex',
               'min-height':'100vh'})
#this propostion of code is copy pasted from anove  the spiral code
"""honesty is the best poicy"""

def create_starburst(rays,color,length):
    #rays is number of rays
    #color is ray color
    #length is rays length

    canvas_size=700
        #so canva size is 700px and i am allowing the canva's size to be only square

    image=Image.new('RGB',(canvas_size,canvas_size),'#000000')
    draw=ImageDraw.Draw(image)
    
    center=canvas_size/2
#this is probaly the easiest pattern i have created 

    for pt in range(rays):
        angle=pt*(2*math.pi/rays)

        x=center+math.cos(angle)*length
        y=center+math.sin(angle)*length

        draw.line((center,center,x,y),
                  fill=color,
                  width=1)
    
    buffer=BytesIO()
    image.save(buffer,format='PNG')

    image_data=base64.b64encode(buffer.getvalue()).decode()

    return image_data

@rt('/art_page/update_starburst')
async def update_starburst(request):
    data= await request.form()

    rays=int(data['star_rays'])
    color=data['star_color']
    length=int(data['ray_length'])

    image=starburst_view(rays,color,length)
    return image

def starburst_view(rays,color,length):
    image_data=create_starburst(rays,color,length)

    return Img(
        src=f'data:image/png;base64,{image_data}',
        style={
             'width':'500px',
             'max-width':'100%',
             'height':'auto',
             'border':'1px solid #555'}
    )
        


@rt('/art_page/starburst')
def get_starburst_page():
    m_page=Div(
        Form(
            Div(
                Label('Number of rays'),
                Input(type='number',
                      name='star_rays',
                      max=3000,
                      min=1,
                      value=100,
                      style={'background-color':"#1FE3D668"})
                      ),
            Div(
                Label('Length of rays'),
                Input(type='number',
                      name='ray_length',
                      max=2000,
                      min=10,
                      value=1200,
                      style={'background-color':"#1FE3D668"})
                      ),
            Div(
                Label('color of rays'),

                Input(
                    type='color',
                    name='star_color',
                    value='#5DA752'),
                    style={'background-color':"#32A49C68"}),
                
            hx_post='/art_page/update_starburst',
            hx_trigger='input',
            hx_swap='innerHTML',
            hx_target='#view3'


            ),

            Div(
                H1('Starburst'),
                Div(
                    starburst_view(
                        color='#5DA752',
                        length=1200,
                        rays=100

                    ),id='view3'
                )
            ),
            style={'padding':'20px',
                'background-image':'url("/static/bg3.webp")',
                'background-size':'100% 100%',
                'background-position':'center',
                'background-repeat':'no-repeat',
                'min-height':"100vh",
                'color':'#ffffff',
                'flex':'1',}             
    )
    
    
    return Div(
        main_sidebar('art_page'),
        m_page,
        art_sidebar('starburst'),
        
        style={'display':'flex',
               'min-height':'100vh'}
    )

#blue enigma is a  pattern the most random one i practically dont even know how to decribe it 

def create_blue_enigma(step,sin_frequency,cos_frequency,sin_bending,cos_bending):
    #honestly it was the hardest to create and it feels like not worth of my time i could have done better
    
    canvas_size=700
    image=Image.new("RGB",(canvas_size,canvas_size),'#000000')
    draw=ImageDraw.Draw(image)

    center=canvas_size/2

    for p in range(200):
        #i am not this control to user because it can broke under certain cicumstances

        x=random.uniform(0,canvas_size)
        y=random.uniform(0,canvas_size)


        distance_x=x-center
        distance_y=y-center

        angle=math.atan2(distance_x,distance_y)+math.pi/2

        angle+=math.cos(angle*cos_frequency)*cos_bending
        angle+=math.sin(angle*sin_frequency)*sin_bending

        next_x=x+math.cos(angle)*step
        next_y=y+math.sin(angle)*step
        
        draw.line((x,y,next_x,next_y),fill='#FFFFFF',width=1)##50D2FF

    buffer=BytesIO()
    image.save(buffer,format='PNG')

    image_data=base64.b64encode(buffer.getvalue()).decode()

    return image_data

@rt('/art_page/update_blue_enigma')
async def update_blue_enigma(request):
    data= await request.form()
    step=int(data['blue_steps'])
    sin_frequency=float(data['sin_freq'])
    cos_frequency=float(data['cos_freq'])
    sin_bending=float(data['sin_bend'])
    cos_bending=float(data['cos_bend'])

    return blue_enigma_view(step=step,
                            sin_frequency=sin_frequency,
                            cos_frequency=cos_frequency,
                            sin_bending=sin_bending,
                            cos_bending=cos_bending)



    
@rt('/art_page/blue_enigma')
def get_blue_enigma():
    m_page=Div(
        Form(
        Div(
            Label('Number of Step'),
            Input(type='number',
                  name='blue_steps',
                  max=8000,
                  min=10,
                  value=15,
                  step=5,
                  style={'background-color':"#78CE3266"})
        ),
        Div(
            Label('Sin frequency'),
            Input(type='range',
                  name='sin_freq',
                  min=0.001,
                  max=10,
                  step=0.001,
                  value=0.15,
                  style={'background-color':"#4444C25F"})

        ),
        Div(
            Label('Cosine frequency'),
            Input(type='range',
                  name='cos_freq',
                  min=0.001,
                  max=10,
                  step=0.001,
                  value=0.15,
                  style={'background-color':"#4444C25F"})
        ),
        Div(
            Label('Bending point of Sin'),
            Input(type='range',
                  name='sin_bend',
                  min=0.001,
                  max=5,
                  step=0.0005,
                  value=0.03,
                  style={'background-color':"#4444C25F"})
        ),
        Div(
            Label('Bending point of cosine'),
            Input(type='range',
                  name='cos_bend',
                  min=0.001,
                  max=5,
                  step=0.0005,
                  value=0.03,
                  style={'background-color':"#4444C25F",
                         "color":'#E15953'})
        ),
        hx_post='/art_page/update_blue_enigma',
        hx_trigger='input',
        hx_swap='innerHTML',
        hx_target='#view4'

    ),
    Div(H3('Blue Enigma'),
        Div(blue_enigma_view(step=1000,
                             sin_frequency=0.023,
                             cos_frequency=0.092,
                             sin_bending=0.1,
                             cos_bending=0.098
                             ),id='view4'
        )
        
        ),
        
            style={'padding':'20px',
                'background-image':'url("/static/bg4.webp")',
                'background-size':'100% 100%',
                'background-position':'center',
                'background-repeat':'no-repeat',
                'min-height':"100vh",
                'color':'#ffffff',
                'flex':'1',
                })
    return Div(
        main_sidebar('art_page'),
        m_page,
        art_sidebar('blue_enigma'),
        
        style={'display':'flex',
               'min-height':'100vh'}
    )

def blue_enigma_view(step,sin_frequency,cos_frequency,sin_bending,cos_bending):
    image_data=create_blue_enigma(step,sin_frequency,cos_frequency,sin_bending,cos_bending)

    return Img(
        src=f'data:image/png;base64,{image_data}',
        style={
             'width':'500px',
             'max-width':'100%',
             'height':'auto',
             'border':'5px solid #555'}
    )

@rt('/')

def get_home_page():
#Gabriola

    
    mpage=Div(H1('ILLUISION_MASTER'),
              P('Before saying anything first of all I ',Span('TOBYAIK',style={'background-color':"#12F4D637",'font-family':'Monotype Corsiva,cursive'}),' welcome you to',Span(Strong('ILLUSION MASTER',style={'color':"#F06277",'font-family':'Segoe Script,cursive'})),Br(),
                'Previously known as the Cursed_Art So the reason the name changed is it can take input and show',Br() ,'output in almost an instant that gives us something illusion patterns that feels like changing and',Br(),'Somewhat spinning',Br(),
                
                H2('QUICK START',style={'color':"#ABEF6B",'text-decoration': 'underline'}),Br(),
                
                style={'font-size':'35px',
                       'font-family':'Gabriola'}),
              P(Li('Please take a look at leftside you will see a NAVIGATION panel that can be used for navigation ',Br(),
                'between pages.',
                style={'font-size':'35px',
                       'font-family':'Gabriola',
                       'color':"#D3F5FFC7"}),
                
                Li('IF you Chose Art From that sidebar you will be able to see a sidebar on the right of the page you',Br(),'you can find further instrunction on that page clicking ',A('here',href='/art_page'),' will take you there',
                style={'font-size':'35px',
                       'font-family':'Gabriola',
                       'color':"#D3F5FFC7"}),
                Li('In the sidebar the link with red text is the page you are currently on',
                style={'font-size':'35px',
                       'font-family':'Gabriola',
                       'color':"#D3F5FFC7"}),
                Li('In The about page you can find how it is made to see that click ',A('here',href='/settings'),
                Li('~best regards from TOBYAIK',
                style={'font-size':'35px',
                       'font-family':'Gabriola',
                       'color':"#D3F5FFC7",
                       'display':'flex'}),
                style={'font-size':'35px',
                       'font-family':'Gabriola',
                       'color':"#D3F5FFC7"}),
                
                style={'font-size':'35px',
                       'font-family':'Gabriola',
                       'color':"#D3F5FFC7"}),
            style={'padding':'20px',
                'background-image':'url("/static/bg8.jpg")',
                'background-size':'100% 100%',
                'background-position':'center',
                'background-repeat':'no-repeat',
                'min-height':"100vh",
                'color':'#ffffff',
                'flex':'1',
                })                      
                       
    
    return  Div(
        main_sidebar('home_page'),
        mpage,
        
        style={
            'display': 'flex'})

@rt('/settings')
def get_settings_page():
    m_page=Div(
        H1('About',
           style={'color':"#12E09152"}),
        Div(H3("HOW IT'S CREATED"),
            Div(H5('it is created using technologies:'),
            Ol(
                Li('Python'),
                Li('FastHTML'),
                Li('pillow'),
                Li('math'),
                Li('random'),
                Li('io'),
                Li('base64'),
                style={'background-color':'rgba(18,224,218,0.25)'}),
                style={'border':'5px solid #555'}),
            Div(
                H5('Specification of technologies'),
                Ol(
                    Li('Python is used as main language'),
                    Li('FastHTML is used mainly for creating user interface',Br(),
                    'everything you can see is made with FastHTML.it is a python library',Br(),
                    'build on top of htmx and very inspired by HTML'),
                    Li('pillow also known as PIL is also a python library',(Br),
                       'this library is used to create canvas and images here'),
                       
                    Li('math is also a python library used for using ',Br(),
                       'mathematical functions in python like cos,sin,tan',Br(),
                       'here some of my image creation need cos and sin '),
                    Li('random is a very basic python library usually used to',Br(),
                       'generate random numbers and random decisions here some of my',Br(),
                       'functiona need random number generation logic'),
                    Li('io is a python library used to extract webs image sometimes links and text',Br()),
                    Li('base64 is a python library used to decode and encode web formats',Br(),
                       'here we have used it to encode the image created by pillow to '
                       'something web supports ')

                ),
                style={'font-size':'25px',
                    'border':'5px solid #777'}
                )),
            style={'padding':'20px',
                'background-image':'url("/static/bg6.jpg")',
                'background-size':'100% 100%',
                'background-position':'center',
                'background-repeat':'no-repeat',
                'min-height':"100vh",
                'color':'#ffffff',
                'flex':'1',
                })
                
    
    return Div(
        main_sidebar('settings'),
        m_page,
        style={'display':'flex',
               'min-height':'100vh'}
    )

@rt('/art_page')
def get_art_page():

    mpage=Div(H1('Art Of Math'),

            Li('So the blue text you can see on right side under Art_Choice works like links that are used for navigation',
                style={'font-size':'35px',
                       'font-family':'Gabriola',
                       'color':"#D3F5FFC7"}),
            Li('Spiral can generate spiral like structure if you give constant input you will be able to perceive a spining illuision',
                style={'font-size':'35px',
                       'font-family':'Gabriola',
                       'color':"#D3F5FFC7"}),
            Li('Void is also like spiral but it alters the value of angle diffrence and radius diffrence and also contant input can make it a illiusion',
                style={'font-size':'35px',
                       'font-family':'Gabriola',
                       'color':"#D3F5FFC7"}),
            Li('StarBurst is a pattern that draws line from center to edges in circle shape increasing gap between lines ',
                style={'font-size':'35px',
                       'font-family':'Gabriola',
                       'color':"#D3F5FFC7"}),
            Li('Blue_engima i dont even have slightest idea how to define it i dont have words just check it out it can generate strange patterns',
                style={'font-size':'35px',
                       'font-family':'Gabriola',
                       'color':"#D3F5FFC7"}),
            Li('All of art can work with constant input.like to get a illusion like structure choose a input to give value and press(hold it still) the up and down or left and right arrows ',
                style={'font-size':'35px',
                       'font-family':'Gabriola',
                       'color':"#D3F5FFC7"}),

            style={'padding':'20px',
                'background-image':'url("/static/bg7.webp")',
                'background-size':'100% 100%',
                'background-position':'center',
                'background-repeat':'no-repeat',
                'min-height':"100vh",
                'color':'#ffffff',
                'flex':'1',
                })
  
    return Div(main_sidebar('art_page'),
               mpage,
               art_sidebar('art_page'),
                
                style={'display':'flex',
                      'min-height':'100vh'}
               )


serve()