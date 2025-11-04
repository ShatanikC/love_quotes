import streamlit as st,sqlite3,random
import requests,random,pandas as pd

st.set_page_config(page_title='To someone Special!',page_icon="❤️",layout='wide')
st.title('For Someone Special')
hide_st_style = """
    <style>
    #MainMenu {visibility: hidden;}     
    footer {visibility: hidden;}        
    header {visibility: hidden;}        
    </style>
    """

st.markdown(hide_st_style, unsafe_allow_html=True)
if 'logged_in' not in st.session_state:
    st.session_state.logged_in=False


def to_sql(file):
    df=pd.read_csv(file)
    conn=sqlite3.connect('quotes.db')
    df.to_sql(f'quotes_table',conn,if_exists="replace",index=False)
    conn.close()
to_sql('quotes.csv')

def load_data():
    conn=sqlite3.connect('quotes.db')
    df=pd.read_sql('Select Quote From quotes_table Order By Random() Limit 1',conn)
    df=df['Quote'].iloc[0]
    conn.close()
    return df

def image():
    page_bg_img = """
    <style>
    .stApp {
        background-image: url("https://media3.giphy.com/media/v1.Y2lkPTc5MGI3NjExenlmM2t6dG53cHJtNmI0ODdoNGF3d2IxaHM1OTB5N3l1MHN1YmpkcyZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/azi3GTPtxWKCQ/giphy.gif");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
    }
    </style>
    """
    st.markdown(page_bg_img, unsafe_allow_html=True)
    access_key = st.secrets["unsplash_access_key"]
    topics=['romantic couple', 'couple in love', 'holding hands', 'hugging couple', 'kissing couple', 'romantic date', 'couple on beach', 'couple walking', 'wedding couple',
            'love','romance', 'affection', 'intimacy', 'togetherness', 'relationship goals', 'true love', 'embrace', 'cuddling', 'heart shape', 'red hearts',
            'valentine hearts', 'love symbols', 'paper heart', 'heart balloons', 'love sign', 'roses', 'chocolate and roses', 'romantic dinner table',
            'sunset couple', 'romantic sunset', 'love at the beach', 'couple under stars', 'rainy day couple', 'romantic night', 'picnic couple', 'city lights romance',
            'love forever', 'love typography', 'neon heart', 'minimal heart', 'love background', 'romantic wallpaper', 'pastel heart', 'romantic abstract',
            'winter couple', 'summer love', 'autumn romance', 'spring flowers love', 'christmas couple', 'new year kiss']
    query = random.choice(topics)
    st.header(load_data())
    if st.button("Click me for something Special!"):
        url = f"https://api.unsplash.com/search/photos?query={query}&per_page={3}&client_id={access_key}"
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            results = data["results"]
            if len(results) == 0:
                st.warning("No images found.")
            else:
                cols = st.columns(3)
                for i, photo in enumerate(results):
                    with cols[i % 3]:
                        st.image(photo["urls"]["small"], caption=f"📸 {photo['user']['name']}")
                        st.caption(f"📸 Photo by [{photo['user']['name']}]({photo['user']['links']['html']}) on [Unsplash](https://unsplash.com)")
                
        else:
            st.error("Failed to fetch images. Check API key or rate limit.")



def screen():
    with st.form('Login'):
        username=st.text_input('Username',key='username')
        password=st.text_input('Password',type='password',key='password')
        submit=st.form_submit_button('Login',key='logout')
        if submit:
            if username==st.secrets['doctor'] and password==st.secrets['password']:
                st.session_state.logged_in=True
                st.success('Welcome!')
                st.rerun()
            else:
                st.markdown('Invalid Credentials')

if st.session_state.logged_in:
    image()
else:

    screen()
