
import streamlit as st

# 페이지 기본 설정
st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="💗",
    layout="centered"
)

# 앱 제목
st.title("💗 두근두근 급식실")
st.subheader("12월 21일 (월) 점심 메뉴 🍚")

st.write("오늘의 급식 메뉴에 하트를 눌러 주세요!")
st.divider()

# 메뉴 이름과 그림 주소를 함께 저장
menus = {
    "추가밥": "https://greatsong.github.io/screens/meal/d/ffd61b1c73.webp",
    "영양닭죽": "https://greatsong.github.io/screens/meal/d/fd51d3a46a.webp",
    "돈육메추리알조림": "https://greatsong.github.io/screens/meal/d/a83c6acd75.webp",
    "오징어초무침": "https://greatsong.github.io/screens/meal/d/800f37310d.webp",
    "동치미": "https://greatsong.github.io/screens/meal/d/79163127dc.webp",
    "군고구마": "https://greatsong.github.io/screens/meal/d/2a390e876f.webp",
    "흰우유": "https://greatsong.github.io/screens/meal/d/d09169bac5.webp"
}

# 각 메뉴의 하트 수를 처음에 0으로 설정
if "hearts" not in st.session_state:
    st.session_state.hearts = {
        menu: 0 for menu in menus
    }

# 메뉴를 한 줄씩 표시
for menu, image_url in menus.items():

    # 이미지, 메뉴 이름, 하트 버튼을 나란히 배치
    col1, col2, col3 = st.columns([1, 3, 1])

    # 메뉴 그림 표시
    with col1:
        st.image(
            image_url,
            width=65
        )

    # 메뉴 이름 표시
    with col2:
        st.write("")
        st.write(f"🍽️ {menu}")

    # 하트 버튼 표시
    with col3:
        if st.button(
            f"❤️ {st.session_state.hearts[menu]}",
            key=f"heart_{menu}"
        ):
            # 버튼을 누르면 해당 메뉴의 하트 수 1 증가
            st.session_state.hearts[menu] += 1
            st.rerun()

    st.divider()

# 인기 메뉴 안내
st.markdown(
    "### 💕 오늘 가장 인기 있는 급식 메뉴는 무엇일까요?"
)

# 전체 하트 수 계산
total_hearts = sum(st.session_state.hearts.values())

# 전체 하트 수 표시
st.metric(
    label="오늘 급식에 모인 하트",
    value=f"❤️ {total_hearts}개"
)

# 마무리 문구
st.caption("맛있는 점심 먹고 오늘도 행복한 하루 보내세요! 😊")


    
