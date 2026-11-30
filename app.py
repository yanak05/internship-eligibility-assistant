import streamlit as st
import pandas as pd
from src.matching import load, rank
st.set_page_config(page_title='Internship Match', page_icon='🎓', layout='wide')
st.title('🎓 Internship Matching & Eligibility Assistant')
st.caption('Team The Outliers | Capstone 1')
st.warning('Demonstration only: all students and internships are fictional. Scores measure relevance, not verified eligibility. No real application links.')
jobs=load('internships.csv'); students=load('student_profiles.csv')
with st.sidebar:
    st.header('Student profile')
    selected=st.selectbox('Choose a fictional student', students, format_func=lambda s: s['student_id']+' — '+s['major'])
    for key in ['major','graduation_year','skills','preferred_role','preferred_location','preferred_season','experience_level','requires_sponsorship']:
        st.write(key.replace('_',' ').title()+': '+selected[key])
    top=st.slider('Number of results',1,20,5)
results=rank(selected,jobs)
a,b=st.columns(2); a.metric('Mock internships',len(jobs)); b.metric('Top match',f"{results[0]['score']:.0f}%")
recommendations, analytics=st.tabs(['Recommendations','Dataset overview'])
with recommendations:
    for j in results[:top]:
        with st.container(border=True):
            st.subheader(j['title']+' — '+j['company'])
            st.write(j['location']+' | '+j['season'])
            st.progress(j['score']/100, text=f"Match: {j['score']:.1f}%")
            st.write('Matching skills: '+(j['matched'] or 'None'))
            st.write('Missing listed skills: '+(j['missing'] or 'None'))
            st.caption('Preferred major: '+(j['preferred_major'] or 'Not specified')+' | Experience: '+(j['experience_level'] or 'Not specified'))
            st.write(j['eligibility'])
with analytics:
    df=pd.DataFrame(jobs)
    st.bar_chart(df['category'].value_counts())
    st.bar_chart(df['location'].value_counts())
    st.bar_chart(df.eq('').sum().rename('Missing values'))
