import streamlit as st
import streamlit.components.v1 as components
import os

# 1. 페이지 기본 설정 및 브라우저 타이틀/아이콘 지정
st.set_page_config(
    page_title="CineScore | 프리미엄 영화 평점 관리 앱",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. Streamlit 기본 레이아웃 여백(Padding)을 0으로 만들어 iframe이 꽉 차게 보이도록 설정
# Streamlit의 기본 상단 헤더, 하단 푸터, 우측 상단 메뉴 버튼도 함께 숨깁니다.
st.markdown("""
    <style>
        /* Streamlit 기본 컨테이너 패딩 제거 */
        .block-container {
            padding-top: 0rem !important;
            padding-bottom: 0rem !important;
            padding-left: 0rem !important;
            padding-right: 0rem !important;
        }
        /* Streamlit 기본 헤더, 푸터, 메뉴 버튼 비활성화 */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}
        
        /* iframe 자체의 테두리 제거 및 넓이 설정 */
        iframe {
            width: 100% !important;
            border: none !important;
        }
    </style>
""", unsafe_allow_html=True)

# 3. HTML 파일 읽기 및 렌더링
html_file_path = "movie_rating_app.html"

if os.path.exists(html_file_path):
    with open(html_file_path, "r", encoding="utf-8") as f:
        html_content = f.read()
    
    # components.html을 사용하여 HTML 내용 전체를 렌더링합니다.
    # height는 웹앱 전체 콘텐츠 크기를 고려해 넉넉하게 잡거나 scrolling=True로 지정합니다.
    # 여기서는 스크롤바가 생기지 않도록 2000px로 넉넉히 설정하고 브라우저 스크롤을 허용(scrolling=True)합니다.
    components.html(html_content, height=2000, scrolling=True)
else:
    st.error(f"HTML 파일('{html_file_path}')을 찾을 수 없습니다. 경로를 확인해주세요.")
