def void():
        #i find this by accident when creating the spiral when i accidently altered the values of n_a and n_r
        line_segm=1200# a wise man said some of the best things wer found by accident
        colora=color_picker(name='void',key='colors')
#a_d stands for angle diffrence and r_d for radius diffrence
        a_d=st.slider('angle diffrence where they intersact',0.3,5.0,0.8)
        r_d=st.slider('radius diffence at thr point',0.1,5.0,0.3)
                        
        for pt in range(line_segm):
               
                angle=pt*a_d
                radius=pt*r_d

                x=center_x+math.cos(angle)*radius
                
                y=center_y-math.sin(angle)*radius
                
                n_r=(pt+1)*a_d#by multiplying angle with radius we  can get a void like structure
                n_a=(pt+1)*r_d

                n_x=center_x+math.cos(n_a)*n_r
                n_y=center_y-math.sin(n_a)*n_r

                

                draw.line((x,y,n_x,n_y),
                          fill=colora,
                          width=3)
                

        path='Void.png'
        st.image(image)
