
from fasthtml.common import *
from PIL import Image,ImageDraw
import math
import random


canva_width=Input(type='range',
                  min=50,
                  max=2000,
                  value=500,
                  step=10,
                  name='canva_width',
                  hx_post='/update_canva_width',
                  hx_trigger='change',
                  hx_include='this'
                  )
current_canva_w=500


#lets start by defining the app and the router
app,rt=fast_app(live=True)

@rt('/update_canva_width')
async def post(request):
    global current_canva_w
    data=await request.form()

    current_canva_w=int(data['canva_width'])

    print(f'Updated: {current_canva_w}')
    print(f'Current: {current_canva_w}')

    
    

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
            'background-color': "#3a3a65"})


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
        


@rt('/spiral')
def get_spiral_page():
    m_page=Div(
        H1('Spiral'),

        style={'flex': '1',
               'padding': '20px'}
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
        canva_width,
        
        P(f'Current Width:{current_canva_w}'))
    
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