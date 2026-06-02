import streamlit as st

st.title("🍿 내 맘대로 고르는 세트메뉴")

popcorn_options = ["기본", "어니언", "카라멜"]
drink_options = ["생수", "탄산음료"]

# 사용자가 웹 화면에서 직접 선택할 수 있는 셀렉트박스
selected_popcorn = st.selectbox("팝콘을 선택하세요:", popcorn_options)
selected_drink = st.selectbox("음료를 선택하세요:", drink_options)

st.divider()  # 구분선

# 사용자가 고른 메뉴를 실시간으로 출력
st.success(f" 주문하신 메뉴: **{selected_popcorn} 팝콘** ＋ **{selected_drink}** 조합입니다!")