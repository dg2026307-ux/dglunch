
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

# 오늘의 급식 메뉴
menus = [
    "추가밥",
    "영양닭죽",
    "돈육메추리알조림",
    "오징어초무침",
    "동치미",
    "군고구마",
    "흰우유"
]

# 각 메뉴의 하트 수를 처음에 0으로 설정
if "hearts" not in st.session_state:
    st.session_state.hearts = {
        menu: 0 for menu in menus
    }

# 메뉴를 한 줄씩 표시하고 하트 버튼 만들기
for menu in menus:

    # 메뉴 이름과 하트 버튼을 나란히 배치
    col1, col2 = st.columns([4, 1])

    with col1:
        st.write(f"🍽️ {menu}")

    with col2:
        # 버튼을 누르면 해당 메뉴의 하트 수 증가
        if st.button(
            f"❤️ {st.session_state.hearts[menu]}",
            key=f"heart_{menu}"
        ):
            st.session_state.hearts[menu] += 1
            st.rerun()

    st.divider()

# 마지막 안내 문구
st.markdown(
    "### 💕 오늘 가장 인기 있는 급식 메뉴는 무엇일까요?"
)

# 전체 하트 수 표시
total_hearts = sum(st.session_state.hearts.values())

st.metric(
    label="오늘 급식에 모인 하트",
    value=f"❤️ {total_hearts}개"
)

st.caption("맛있는 점심 먹고 오늘도 행복한 하루 보내세요! 😊")
