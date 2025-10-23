import streamlit as st
st.set_page_config(page_title="蚂蚁王国",page_icon='🐂')
images=[
    {'url':'https://cdn.britannica.com/02/6602-050-E4B2B3A9/Bottlenose-dolphins.jpg',
     'parm':'蓝海豚'
     },
    {'url':'https://masterbundles.com/wp-content/uploads/2023/05/dm0rotftfbzg8cuepefcfiqetbr1scamdmuvxplshslvh1ldfwsxna9deo79tncb--83.jpg',
     'parm':'橘海豚'
     },
    {'url':'https://cdn.pixabay.com/photo/2020/11/09/03/09/dolphin-5725443__480.jpg',
     'parm':'红海豚'
     }
]


if 'ind' not in st.session_state:
    st.session_state['ind']=0
def nextImg():
    st.session_state['ind']=(st.session_state['ind']+1)%len(images)

def prevImg():
    st.session_state['ind']=(st.session_state['ind']-1)%len(images)
  
st.image(images[st.session_state['ind']]['url'],caption=images[st.session_state['ind']]['parm'])    
c1,c2=st.columns(2)
with c1:
    st.button('上一张',on_click=prevImg,use_container_width=True)
with c2:
    st.button('下一张',on_click=nextImg)

