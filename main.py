from fasthtml.common import *

app,rt=fast_app(live=True)




sidebar=Div(
        H2('NAVIGATION'),
        Label(Input(type='radio',name='page',value='ART',
              hx_get='/art_page',hx_target='body'),'Art Of Math'),
        
        Label(Input(type='radio',name='page',value='HOME',
              hx_get='/',hx_target='body'),'Home'))

@rt('/')
def get_home_page():
    

    
    
    return H1('Spirit_home'),sidebar,Div(id='content')


@rt('/art_page')
def get_art_page():
    return H1('Art Of Math'),sidebar,Div(id='content')



serve()