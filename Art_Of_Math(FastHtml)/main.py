
from fasthtml.common import *
from PIL import Image,ImageDraw
import math
import random

# but we also need to convert the images we generate directly usable in brower 
from io import BytesIO
import base64

#this part controls the size of canva
#canva can only be a square


#this part of code controls canvas color

#lets start by defining the app and the router
app,rt=fast_app(live=True)


image = Image.new("RGB", (180,180),(255,255,255))#
draw=ImageDraw.Draw(image)


    
canva_size=900
center=canva_size/2

#sidebar so i have tried my best mimick my old sidebar  but i saw that it looks trash so i am adding something new 
def main_sidebar(current_page):
    
    return Div(
        H3('NAVIGATION'),
        Label(A('Home',href='/',
                style={'color':'#e20202' if 'home_page'==current_page else '#62A9F8',
                       'text-decoration':'none'})),
              
        Label(A('Art',href='/art_page',
              style={'color':'#e20202' if 'art_page'==current_page else '#62A9F8',
                     'text-decoration':'none'})),

    
        Label(A('Settings',href='/settings',
                      style={'color':'#e20202' if 'settings'==current_page else '#62A9F8',
                             'text-decoration':'none'})),
        style={
            'width': '200px',
            'min-height': '100vh',
            'padding': '20px',
            'color': '#ffffff',
            'background-color': "#3a3a65",
            })


#then there is the art sidebar that allows the user to choose the art they are intrested in        
def art_sidebar(current_page):

    return Div(
        H3('Art_Choice'),
        
        
        Label(A('Spiral',href='/spiral',
                style={'color':'#e20202' if 'spiral'==current_page else '#62A9F8',
                       'text-decoration':'none'})),
        
        
        Label(A('Void',href='/void',
                style={'color':'#e20202' if 'void'==current_page else '#62A9F8',
                       'text-decoration':'none'})),
        
        Label(A('Starburst',href='/starburst',
                style={'color':'#e20202' if 'starburst'==current_page else '#62A9F8',
                       'text-decoration':'none'})),
        
        
        Label(A('Blue_Engima',href='/blue_enigma',
                style={'color':'#e20202' if 'blue_enigma'==current_page else '#62A9F8',
                       'text-decoration':'none'})),

        
        style={'width': '200px',
                'min-height': '100vh',
                'padding': '20px',
                'color': '#ffffff',
                'background-color': "#3a3a65"})
        

def spiral(line_segm,radius_diffrence,angle_diffrence,color):
    canva_size=700
    image=Image.new('RGB',(canva_size,canva_size),"#232020")

    global draw
    global center

    # this is line suggests that the line should start from center since we are using a square both value are same
    

    for particle in range(1,line_segm+1):
        
        angle=particle*angle_diffrence
        radius=particle*radius_diffrence

        x=center+math.cos(angle)*radius
        y=center-math.sin(angle)*radius

        new_radius=(particle+1)*radius_diffrence
        new_angle=(particle+1)*angle_diffrence

        next_x=center+math.cos(new_angle)*new_radius
        next_y=center-math.sin(new_angle)*new_radius

        draw.line((x,y,next_x,next_y),
                  fill=color,
                  width=3)
    buffer=BytesIO()
    image.save(buffer,format='PNG')
    image_data=base64.b64encode(buffer.getvalue()).decode

    return image_data

@rt('/update_spiral')#
async def update_spiral(request):
    data=await request.form()

    line_segm=int(data['line_segm'])
    radius_diffrence=int(data['radius_diffrence'])
    angle_diffrence=int(data['angle_diffrence'])
    color=int(data['spiral_color'])

    image=spiral_preview(line_segm,radius_diffrence,angle_diffrence,color)
    return image
def spiral_preview(line_segm,angle_diffrence,radius_diffrence,color):
    image_data=spiral(line_segm,angle_diffrence,radius_diffrence,color)
    return Img(
        src=f"data:image/png;base64,{image_data}",
        style={
            "width": "500px",
            "max-width": "100%",
            "height": "auto",
            "border": "1px solid #555"
        }       
    )
@rt('/spiral')
def get_spiral_page():
    m_page=Div(H1('Spiral'),
               Form(
                   Div(
                       Label('Line segments'),
                       
                       Input(type='number',
                             name='line_segm',
                             max=2000,
                             min=100,
                             value=1200,
                             )
                    ),
                    Div(
                        P('Angle diffrence'),

                        Input(type='number',
                              name='angle_diffrence',
                              max=5,
                              min=0,
                              step=0.01,
                              value=0.5

                             )      
                    ),
                    Div(
                        P('Radius_diffrence'),

                        Input(type='number',
                              name='radius_diffrence',
                              max=8,
                              min=0,
                              step=0.01,
                              value=0.1)
                    ),
                    Div(
                        P('Line Color'),
                        Input(type='color',
                              name='spiral_color',
                              value="#99E0FAAD")

                    ),
                    hx_post='/update_spiral',
                    hx_confirm='change',
                    hx_target='#preview',
                    hx_swap='InnerHtml'
                   ),
                   Div(
                       H1('Spiral'),
                       spiral(
                           1200,
                           0.1,
                           0.2,
                           "#855151"
                       ),id='preview'

                   ),
                   style={
                       'padding':'20px',
                       'background-color':'#000000',
                       'min-height':'100vh',
                       'color':'#ffffff'
                   }
                )
    
    return Div(
        main_sidebar('art_page'),
        m_page,
        art_sidebar('spiral'),
        style={'display':'flex',
               'min-height':'100vh'}
        
        )

@rt('/void')
def get_void_page():
    m_page=Div(
        H1('Void'),
        style={'flex':'1',
               'padding':'20px'}
    )
    return Div(
        main_sidebar('art_page'),
        m_page,
        art_sidebar('void'),
        style={'display':'flex',
               'min-height':'100vh'})


@rt('/starburst')
def get_starburst_page():
    m_page=Div(
        H1('Starburst'),
        style={'flex':'1',
               'padding':'20px'}
    )
    return Div(
        main_sidebar('art_page'),
        m_page,
        art_sidebar('starburst'),
        
        style={'display':'flex',
               'min-height':'100vh'}
    )

#blue enigma is a  pattern the most random one i practically dont even know how to decribe it 

@rt('/blue_enigma')
def get_blue_enigma():
    m_page=Div(
        H1('Blue_Enigma'),
        style={'flex':'1',
               'padding':'20px'}
    )
    return Div(
        main_sidebar('art_page'),
        m_page,
        art_sidebar('blue_enigma'),
        
        style={'display':'flex',
               'min-height':'100vh'}
    )



@rt('/')

def get_home_page():
    
    
    return  Div(
        main_sidebar('home_page'),
        H1('Spirit_home'),
        
        style={
            'display': 'flex'})

@rt('/settings')
def get_settings_page():
    m_page=Div(
        H1('Settings'),
        Div(
            H3("Canva's Size"),
            canva_size),
            Img(src=f'data:image/png;base64'),
        )
    
    return Div(
        main_sidebar('settings'),
        m_page,
        style={'display':'flex',
               'min-height':'100vh'}
    )

@rt('/art_page')
def get_art_page():
  
    return Div(main_sidebar('art_page'),
               
               Div(H1('Art Of Math'),
                   style={'flex': '1',
                          'padding': '20px'}),
               
               art_sidebar('art_page'),
                
                style={'display':'flex',
                      'min-height':'100vh'}
               )

serve()