import streamlit as st
import pandas as pd

st.title("오노추")
st.caption("오늘의 노래 추천")

# [텍스트]
st.header("소개")
st.write("좋아하는 장르를 선택하면 그에 맞는 노래를 추천해주는 대시보드입니다.")

# [데이터]
data = {
    "노래 제목": ["The Girl from Ipanema","Chega De Saudade","가을 장미","기다려줘","마음을 잃다","Lester Burnham","유정천리", "Doo Wop (That Thing)","The Dreamer","텅 빈 거리에서","London Calling","Love Space","4:00 A.M.","Material Girl","Red Wine Supernova","Brown Sugar","와르르 ♥","That's the Way of the World","Hey Boy Hey Girl"],
    "가수": ["Astrud Gilberto, João Gilberto, and Stan Getz","Antônio Carlos Jobim","김사월","김광석","NELL","검정치마", "씨 없는 수박 김대중","Lauryn Hill","N.EX.T","015B","The Clash","Tatsuro Yamashita","Taeko Onuki","Madonna","Chappell Roan","D'Angelo","Colde","Earth, Wind & Fire","The Chemical Brothers"],
    "장르":['보사노바','보사노바','포크','포크','락','펑크(Punk)','블루스','힙합','락발라드','발라드','펑크(Punk)','시티팝','시티팝','팝','팝','알앤비','알앤비','펑크(Funk)','일렉트로니카']
}
df = pd.DataFrame(data)

# [위젯 + 위젯-화면 연동]
st.header("장르 선택")
genre = st.selectbox('장르',df["장르"].unique())

st.subheader("당신을 위한 노래 추천")
filtered_df = df[df["장르"] == genre]
for _, row in filtered_df.iterrows():
    st.write(f"- {row['가수']} - {row['노래 제목']}")

# [데이터]
st.header("모든 추천곡 목록")
st.dataframe(df)

# [차트]
st.header("장르별 곡 수")
genre_counts = df['장르'].value_counts()
st.bar_chart(genre_counts)
