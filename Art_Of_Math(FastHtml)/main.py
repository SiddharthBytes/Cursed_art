from fasthtml.common import *

app,rt=fast_app(live=True)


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
        style={
            'width': '200px',
            'min-height': '100vh',
            'padding': '20px',
            'color': '#ffffff',
            'background-color': "#3a3a65"})
        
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
                style={'color':'#e20202' if 'blue_engima'==current_page else '#62A9F8',
                       'text-decoration':'none'})),
        style={'width': '200px',
                'min-height': '100vh',
                'padding': '20px',
                'color': '#ffffff',
                'background-color': "#3a3a65"})
        


@rt('/spiral')
def get_spiral_page():

    return 
@rt('/void')
def get_void_page():
    pass

@rt('/starburst')
def get_starburst_page():
    pass

@rt('/blue_enigma')
def get_blue_enigma():
    pass



@rt('/')

def get_home_page():
    

    
    
    return  Div(
        main_sidebar('home_page'),
        H1('Spirit_home'),
        
        style={
            'display': 'flex'})


@rt('/art_page')
def get_art_page():
  
    return Div(main_sidebar('art_page'),
               H1('Art Of Math'),
               art_sidebar('art_page'),
               style={'display':'flex',
                      'width':'100%',
                      'min-height':'100vh'}
               )

serve()