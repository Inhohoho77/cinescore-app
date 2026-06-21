import streamlit as st
import pandas as pd
import plotly.express as px
import datetime
import random

# ==============================================================================
# 1. 페이지 기본 설정 및 디자인 (Theme & Layout)
# ==============================================================================
st.set_page_config(
    page_title="CineScore | 영화 평점 관리 앱",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 사용자 경험을 극대화하기 위한 커스텀 CSS 스타일링 (글래스모피즘, 그라데이션, 애니메이션 적용)
st.markdown("""
<style>
    /* 웹 폰트 로드 (Pretendard) */
    @import url("https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.css");
    
    html, body, [class*="css"] {
        font-family: 'Pretendard', -apple-system, BlinkMacSystemFont, system-ui, Roboto, sans-serif;
    }

    /* 메인 배경색 및 그라데이션 포인트 */
    .stApp {
        background: linear-gradient(135deg, #fdfbf7 0%, #f4eee1 100%);
        color: #1e293b;
    }

    /* 글래스모피즘 스타일의 카드 컴포넌트 */
    .metric-card {
        background: rgba(255, 255, 255, 0.7);
        border: 1px solid rgba(185, 28, 28, 0.12);
        border-radius: 16px;
        padding: 24px;
        box-shadow: 0 8px 24px rgba(185, 28, 28, 0.04);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        transition: all 0.3s ease;
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
        border-color: rgba(185, 28, 28, 0.35);
        box-shadow: 0 12px 30px rgba(185, 28, 28, 0.1);
    }

    /* 카드 내 텍스트 스타일 */
    .metric-label {
        font-size: 0.9rem;
        color: #64748b;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        margin-bottom: 8px;
    }
    
    .metric-value {
        font-size: 1.8rem;
        color: #b91c1c;
        font-weight: 800;
        line-height: 1.2;
    }
    
    .metric-sub {
        font-size: 0.8rem;
        color: #d97706;
        margin-top: 6px;
        font-weight: 600;
    }

    /* 앱 헤더 디자인 */
    .main-header {
        background: linear-gradient(135deg, #b91c1c 0%, #ea580c 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800;
        font-size: 3rem;
        margin-bottom: 0.2rem;
        text-align: center;
        letter-spacing: -0.02em;
    }
    
    .sub-header {
        color: #64748b;
        font-size: 1.1rem;
        text-align: center;
        margin-bottom: 2.5rem;
        font-weight: 500;
    }

    /* 폼 스타일 커스터마이징 */
    div[data-testid="stForm"] {
        background: rgba(255, 255, 255, 0.65);
        border: 1px solid rgba(185, 28, 28, 0.12);
        border-radius: 20px;
        padding: 28px;
        box-shadow: 0 10px 30px rgba(185, 28, 28, 0.05);
    }
    
    /* 입력 필드 레이블 스타일 */
    label {
        color: #475569 !important;
        font-weight: 700 !important;
    }
</style>
""", unsafe_allow_html=True)

# ==============================================================================
# 2. 초기 데이터 구성 (Demo Data & Session State)
# ==============================================================================
# 처음 앱을 실행했을 때 텅 비어있지 않고, 아름다운 예시 데이터가 보이도록 설정합니다.
initial_movies = [
    {
        "영화 제목": "마이클",
        "장르": "🎭 드라마",
        "평점": 5,
        "참여 인원": 4812,
        "한 줄 감상평": "팝의 황제 마이클 잭슨의 삶과 음악적 열정을 압도적인 스케일과 섬세한 연출로 완벽히 재현한 명작.",
        "등록 시간": "2026-06-02 12:00:00"
    },
    {
        "영화 제목": "군체",
        "장르": "👻 스릴러/공포",
        "평점": 4,
        "참여 인원": 1204,
        "한 줄 감상평": "미지의 군체 생명체가 주는 심리적 압박과 숨 막히는 긴장감, SF 스릴러의 새로운 지평을 열었다.",
        "등록 시간": "2026-06-02 13:30:00"
    },
    {
        "영화 제목": "악마는 프라다를 입는다2",
        "장르": "😂 코미디",
        "평점": 4,
        "참여 인원": 2891,
        "한 줄 감상평": "20년 만에 돌아온 전설적인 복귀작! 화려한 패션 산업과 미란다의 변치 않은 아우라가 극강의 재미를 안겨준다.",
        "등록 시간": "2026-06-02 14:15:00"
    },
    {
        "영화 제목": "백룸",
        "장르": "👻 스릴러/공포",
        "평점": 5,
        "참여 인원": 3592,
        "한 줄 감상평": "인터넷 괴담 '백룸'의 미궁을 극상의 비주얼과 사운드 아트로 스크린에 완벽히 구현해낸 압도적 공포.",
        "등록 시간": "2026-06-02 15:45:00"
    },
    {
        "영화 제목": "슈퍼마리오갤럭시",
        "장르": "🚀 SF/판타지",
        "평점": 5,
        "참여 인원": 6712,
        "한 줄 감상평": "은하계를 무대로 펼쳐지는 상상력 넘치는 모험과 화려한 색채! 최고의 비주얼 판타지.",
        "등록 시간": "2026-06-02 16:10:00"
    }
]

# 초기 끝장 토론 기본 자료 (Mock Debate Data)
initial_debates = {
    "마이클": {
        "pro": 14,
        "con": 4,
        "comments": [
            {"nickname": "문워크소년", "stance": "pro", "comment": "콘서트 시퀀스 볼 때 돋은 소름이 아직도 안 가십니다. 무조건 오스카 상 싹쓸이각!", "date": "2026-06-02 12:35:10"},
            {"nickname": "평론계메스", "stance": "con", "comment": "퍼포먼스 재현은 뛰어나나, 후반부 전개가 전통적인 음악 전기 영화의 전형적인 클리셰를 답습하네요.", "date": "2026-06-02 13:02:44"},
            {"nickname": "MJ포에버", "stance": "pro", "comment": "클리셰라니요, 그의 인생 자체가 영화 그 자체인데 왜 극적인 각색이 더 필요합니까? 최고입니다!", "date": "2026-06-02 13:15:22"}
        ]
    },
    "군체": {
        "pro": 8,
        "con": 9,
        "comments": [
            {"nickname": "에이리언헌터", "stance": "pro", "comment": "폐쇄된 우주 정거장에서 들리는 정체불명의 군체 금속음 소리.. 심장이 터지는 줄 알았습니다.", "date": "2026-06-02 14:10:05"},
            {"nickname": "지루함폭격기", "stance": "con", "comment": "초반 30분의 빌드업은 긴장감 넘쳤으나, 중반 이후 생명체가 직접 등장하고부터는 뻔한 크리처물이 됨.", "date": "2026-06-02 14:32:15"},
            {"nickname": "공포덕후", "stance": "con", "comment": "맞아요. 주인공들의 발암 행동 유도가 너무 억지스러워서 짜증만 났습니다.", "date": "2026-06-02 14:50:11"},
            {"nickname": "SF러버", "stance": "pro", "comment": "인간군상의 이기적인 이면을 군체와 대비시켜서 현실성 있게 잘 그렸다고 생각합니다.", "date": "2026-06-02 15:05:40"}
        ]
    },
    "백룸": {
        "pro": 21,
        "con": 3,
        "comments": [
            {"nickname": "리미널오타쿠", "stance": "pro", "comment": "이 노란색 무한한 복도가 주는 시각적인 기괴함과 불쾌한 웅웅거림.. 림보 그 자체를 체험했습니다.", "date": "2026-06-02 15:59:01"},
            {"nickname": "스토리원해", "stance": "con", "comment": "스토리라인이랄 게 거의 없어서 영화라기보단 100분짜리 대형 스크린용 미디어 아트를 본 느낌이었음.", "date": "2026-06-02 16:15:32"},
            {"nickname": "아날로그호러", "stance": "pro", "comment": "오히려 스토리가 단순해서 그 기묘한 공간이 주는 리미널 스페이스 특유의 공포에 완벽히 압사당할 수 있었습니다.", "date": "2026-06-02 16:30:45"}
        ]
    },
    "악마는 프라다를 입는다2": {
        "pro": 12,
        "con": 5,
        "comments": [
            {"nickname": "앤디러브", "stance": "pro", "comment": "20년 세월이 무색하게 미란다 편집장님의 카리스마는 스크린을 찢어버리네요! 패션 구경만으로도 황홀.", "date": "2026-06-02 15:20:10"},
            {"nickname": "명작보존회", "stance": "con", "comment": "1편의 박수칠 때 떠났어야 했습니다. 추억팔이용 뇌절 시퀄이라는 느낌을 지울 수 없네요.", "date": "2026-06-02 15:55:40"}
        ]
    },
    "슈퍼마리오갤럭시": {
        "pro": 19,
        "con": 2,
        "comments": [
            {"nickname": "닌텐도보이", "stance": "pro", "comment": "우주 중력을 이용한 다차원적 상상력과 영상미! 영화 내내 입이 다물어지지 않았습니다.", "date": "2026-06-02 16:25:01"},
            {"nickname": "동심파괴자", "stance": "con", "comment": "아이들과 가볍게 보기엔 훌륭하나, 스토리 개연성을 중요시하는 성인에겐 다소 유치한 스페이스 모험극.", "date": "2026-06-02 16:48:12"}
        ]
    }
}

# 초기 개봉 예정 영화 8종 Mock 데이터
initial_upcoming = [
    {"id": 101, "title": "어벤져스: 둠스데이", "genre": "🎬 액션", "date": "2026년 5월 예정", "director": "루소 형제", "cast": "로버트 다우니 주니어", "plot": "어벤져스 역사상 가장 강력한 빌런이자 정복자인 닥터 둠이 멀티버스의 붕괴를 몰고 옵니다. 파괴를 막기 위해 다시 뭉친 영웅들의 숨 막히는 사투!", "score": 94, "voters": 852},
    {"id": 102, "title": "스파이더맨 4", "genre": "🎬 액션", "date": "2026년 7월 예정", "director": "데스틴 다니엘 크리튼", "cast": "톰 홀랜드, 젠데이아", "plot": "새로운 기억 상실의 절망을 딛고 성인으로서 고독한 수호자로 거듭난 피터 파커. 뉴욕 밤거리에 퍼지는 검은 빌런과의 피할 수 없는 혈투가 시작됩니다.", "score": 88, "voters": 641},
    {"id": 103, "title": "토이 스토리 5", "genre": "🧸 애니메이션", "date": "2026년 11월 예정", "director": "앤드류 스탠튼", "cast": "톰 행크스, 팀 알렌", "plot": "스마트 기기 장난감들의 유행 속에서, 다시 한번 어린이들의 진짜 사랑과 아날로그 동심의 가치를 지키기 위해 떠나는 우디와 버즈의 은퇴 여정.", "score": 83, "voters": 412},
    {"id": 104, "title": "듄: 메시아 (듄 3)", "genre": "🚀 SF/판타지", "date": "2027년 예정", "director": "드니 빌뇌브", "cast": "티모시 샬라메, 젠데이아", "plot": "마침내 아라키스의 지배자이자 메시아로 등극한 폴 아트레이데스. 그러나 그의 왕좌를 무너뜨리기 위해 우주 전역에서 은밀한 음모의 태풍이 몰아칩니다.", "score": 92, "voters": 793},
    {"id": 105, "title": "슈렉 5", "genre": "🧸 애니메이션", "date": "2026년 7월 예정", "director": "월트 도른", "cast": "마이크 마이어스, 에디 머피", "plot": "슈렉과 피오나 공주, 그리고 동키가 16년 만에 다시 돌아와 새로운 늪지대의 평화와 예상치 못한 모험을 시작합니다.", "score": 85, "voters": 532},
    {"id": 106, "title": "더 배트맨 Part II", "genre": "🎬 액션", "date": "2026년 10월 예정", "director": "맷 리브스", "cast": "로버트 패틴슨, 앤디 서키스", "plot": "고담시의 어둠 속에서 정체불명의 위협에 다시 맞서는 브루스 웨인. 더욱 깊어진 심리적 추적극과 느와르 액션.", "score": 90, "voters": 712},
    {"id": 107, "title": "미션 임파서블: 파이널 레코닝", "genre": "🎬 액션", "date": "2026년 예정", "director": "크리스토퍼 맥쿼리", "cast": "톰 크루즈, 사이먼 페그", "plot": "에단 헌트의 마지막이자 가장 위험한 미션. 전 세계를 지배하려는 AI 위협에 맞서 목숨을 건 최후의 침투.", "score": 87, "voters": 498},
    {"id": 108, "title": "겨울왕국 3", "genre": "🧸 애니메이션", "date": "2027년 예정", "director": "제니퍼 리", "cast": "이디나 멘젤, 크리스틴 벨", "plot": "아렌델 왕국의 숨겨진 시원과 엘사의 마법 힘의 비밀을 찾아 떠나는 안나와 엘사의 새로운 얼음 비주얼 모험 판타지.", "score": 89, "voters": 615}
]

# 초기 금주 박스오피스 TOP 10 예매 순위 Mock 데이터
initial_boxoffice = [
    {"rank": 1, "title": "마이클", "genre": "🎭 드라마", "rating": 4.8, "weeklyAudience": 184520, "cumAudience": 5420310, "trend": "keep"},
    {"rank": 2, "title": "백룸", "genre": "👻 스릴러/공포", "rating": 4.7, "weeklyAudience": 124901, "cumAudience": 3591240, "trend": "up"},
    {"rank": 3, "title": "군체", "genre": "👻 스릴러/공포", "rating": 4.2, "weeklyAudience": 91402, "cumAudience": 1204890, "trend": "down"},
    {"rank": 4, "title": "트랜스포머 원", "genre": "🚀 SF/판타지", "rating": 4.0, "weeklyAudience": 68420, "cumAudience": 920510, "trend": "new"},
    {"rank": 5, "title": "브레드이발소 시네마", "genre": "🧸 애니메이션", "rating": 4.4, "weeklyAudience": 52140, "cumAudience": 789120, "trend": "up"},
    {"rank": 6, "title": "베놈: 라스트 댄스", "genre": "🎬 액션", "rating": 3.8, "weeklyAudience": 41250, "cumAudience": 2120450, "trend": "down"},
    {"rank": 7, "title": "글래디에이터 II", "genre": "🎬 액션", "rating": 4.5, "weeklyAudience": 38900, "cumAudience": 1450220, "trend": "up"},
    {"rank": 8, "title": "위키드", "genre": "🚀 SF/판타지", "rating": 4.6, "weeklyAudience": 35400, "cumAudience": 1890300, "trend": "keep"},
    {"rank": 9, "title": "소방관", "genre": "🎭 드라마", "rating": 4.3, "weeklyAudience": 29100, "cumAudience": 840500, "trend": "new"},
    {"rank": 10, "title": "모아나 2", "genre": "🧸 애니메이션", "rating": 4.2, "weeklyAudience": 26450, "cumAudience": 2240600, "trend": "down"}
]

# streamlit의 session_state를 사용하여 사용자가 앱과 상호작용하는 동안 데이터를 영구적으로 보존합니다.
if "movie_db" not in st.session_state:
    st.session_state.movie_db = pd.DataFrame(initial_movies)

if "debates" not in st.session_state:
    st.session_state.debates = {**initial_debates}

if "upcoming" not in st.session_state or len(st.session_state.upcoming) < len(initial_upcoming):
    st.session_state.upcoming = list(initial_upcoming)

if "upcoming_page" not in st.session_state:
    st.session_state.upcoming_page = 1

if "voted_upcoming" not in st.session_state:
    st.session_state.voted_upcoming = set()

# 박스오피스 '🍿 담기' 연동을 위한 폼 입력값 세션 상태 버퍼
if "form_title" not in st.session_state:
    st.session_state.form_title = ""
if "form_genre" not in st.session_state:
    st.session_state.form_genre = "🎭 드라마"

# ==============================================================================
# 3. 앱 타이틀 및 소개글
# ==============================================================================
st.markdown('<h1 class="main-header">🎬 CineScore</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">내가 사랑한 영화들을 기록하고, 나만의 영화 평점 대시보드를 만들어보세요.</p>', unsafe_allow_html=True)

# ==============================================================================
# 4. 레이아웃 분할: 좌측 입력 폼 / 우측 대시보드 및 목록
# ==============================================================================
col_input, col_dashboard = st.columns([1, 2], gap="large")

# ------------------------------------------------------------------------------
# [좌측 영역] 영화 평점 등록 폼
# ------------------------------------------------------------------------------
with col_input:
    st.markdown("### ✍️ 새 영화 등록하기")
    
    # st.form을 사용하며 박스오피스 연동 바인딩을 위해 clear_on_submit=False로 제어합니다.
    with st.form("movie_input_form", clear_on_submit=False):
        # 1. 영화 제목 입력 (세션 버퍼 연동)
        movie_title = st.text_input(
            "🎥 영화 제목", 
            value=st.session_state.form_title,
            placeholder="영화 제목을 입력해주세요 (예: 인셉션)",
            help="기록하고 싶은 영화의 제목을 입력하세요."
        )
        
        # 2. 장르 선택 (세션 버퍼 연동)
        genres = ["🎬 액션", "😂 코미디", "🎭 드라마", "💖 로맨스", "🚀 SF/판타지", "👻 스릴러/공포", "🧸 애니메이션", "📖 다큐멘터리"]
        
        try:
            genre_idx = genres.index(st.session_state.form_genre)
        except ValueError:
            genre_idx = 2  # 드라마 기본 선택
            
        movie_genre = st.selectbox(
            "🏷️ 장르 선택",
            options=genres,
            index=genre_idx,
            help="영화의 주된 장르를 하나 선택하세요."
        )
        
        # 3. 평점 입력 (1~5점)
        movie_rating = st.slider(
            "⭐ 평점 선택 (1 ~ 5점)",
            min_value=1,
            max_value=5,
            value=5,
            step=1,
            help="1점(아쉬움)부터 5점(인생 명작)까지 평점을 매겨주세요."
        )
        
        # 4. 한 줄 감상평 입력
        movie_review = st.text_area(
            "💬 한 줄 감상평",
            placeholder="영화에 대한 짧은 평을 남겨주세요 (최대 200자)",
            max_chars=200,
            help="영화의 여운이나 핵심 포인트를 한 문장으로 표현해 보세요."
        )
        
        # 제출 버튼
        submit_btn = st.form_submit_button("🌟 영화 기록하기", use_container_width=True)
        
        if submit_btn:
            # 필수값 검증 (영화 제목 입력 여부 확인)
            if not movie_title.strip():
                st.error("⚠️ 영화 제목은 필수 항목입니다. 제목을 입력해주세요!")
            elif not movie_review.strip():
                st.error("⚠️ 한 줄 감상평을 입력해주세요!")
            else:
                # 현재 시간 기록
                now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                
                # 무작위 대중 참여 인원수 배정 (100명 ~ 8500명)
                voter_count = random.randint(100, 8600)
                
                # 새 행 생성
                new_row = {
                    "영화 제목": movie_title.strip(),
                    "장르": movie_genre,
                    "평점": int(movie_rating),
                    "참여 인원": voter_count,
                    "한 줄 감상평": movie_review.strip(),
                    "등록 시간": now_str
                }
                
                # 기존 데이터프레임에 새 행 추가 후 세션 상태 갱신
                st.session_state.movie_db = pd.concat(
                    [st.session_state.movie_db, pd.DataFrame([new_row])], 
                    ignore_index=True
                )
                
                # 폼 입력 버퍼 리셋
                st.session_state.form_title = ""
                st.session_state.form_genre = "🎭 드라마"
                
                # 성공 메시지 및 화면 갱신
                st.toast(f"🎉 '{movie_title}' 영화가 성공적으로 기록되었습니다!", icon="✨")
                st.rerun()

    # 데이터 초기화 기능 (전체 상태 리셋)
    with st.expander("⚙️ 고급 설정 (데이터 초기화)"):
        st.write("모든 기록을 삭제하고 데모 데이터 상태로 되돌립니다.")
        if st.button("🔄 전체 데이터 초기화", use_container_width=True, type="secondary"):
            st.session_state.movie_db = pd.DataFrame(initial_movies)
            st.session_state.debates = {**initial_debates}
            st.session_state.upcoming = list(initial_upcoming)
            st.session_state.voted_upcoming = set()
            st.session_state.form_title = ""
            st.session_state.form_genre = "🎭 드라마"
            st.toast("모든 데이터가 초기 설정값으로 안전하게 리셋되었습니다.", icon="🔄")
            st.rerun()

# ------------------------------------------------------------------------------
# [우측 영역] 통계 대시보드, 그래프, 테이블 목록
# ------------------------------------------------------------------------------
with col_dashboard:
    df = st.session_state.movie_db
    
    # --------------------------------------------------------------------------
    # 7. 핵심 통계 지표 (Key Metrics) - 커스텀 카드로 구현
    # --------------------------------------------------------------------------
    st.markdown("### 📊 한눈에 보는 시네 통계")
    
    if not df.empty:
        # 1) 참여 인원을 가중치로 반영한 전체 가중 평균 평점 계산
        total_voters = int(df["참여 인원"].sum())
        weighted_avg_rating = (df["평점"] * df["참여 인원"]).sum() / total_voters if total_voters > 0 else df["평점"].mean()
        
        # 2) 최고 평점 영화 찾기 (최고 평점 영화 중 대중 참여 인원수가 가장 많은 영화 선별)
        max_rating = df["평점"].max()
        highest_movies = df[df["평점"] == max_rating]
        if not highest_movies.empty:
            highest_movies = highest_movies.sort_values(by="참여 인원", ascending=False)
            highest_movie_title = highest_movies.iloc[0]["영화 제목"]
            highest_movie_genre = highest_movies.iloc[0]["장르"]
            highest_movie_voters = int(highest_movies.iloc[0]["참여 인원"])
        else:
            highest_movie_title = "-"
            highest_movie_genre = ""
            highest_movie_voters = 0
            
        # 3) 총 등록 개수
        total_count = len(df)
        
        # 3단 메트릭 레이아웃 구현 (HTML & CSS 스타일링 적용)
        m_col1, m_col2, m_col3 = st.columns(3)
        
        with m_col1:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">⭐ 전체 평균 평점</div>
                <div class="metric-value">{weighted_avg_rating:.2f} / 5.00</div>
                <div class="metric-sub">대중 참여 누적 {total_voters:,}명 기준</div>
            </div>
            """, unsafe_allow_html=True)
            
        with m_col2:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">🏆 최고 평점 영화</div>
                <div class="metric-value" style="font-size: 1.5rem; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;" title="{highest_movie_title}">{highest_movie_title}</div>
                <div class="metric-sub">{highest_movie_genre} ({max_rating}점, {highest_movie_voters:,}명)</div>
            </div>
            """, unsafe_allow_html=True)
            
        with m_col3:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">🎬 기록된 영화 수</div>
                <div class="metric-value">{total_count} 편</div>
                <div class="metric-sub">나만의 소중한 시네 앨범</div>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.info("기록된 영화가 없습니다. 왼쪽 폼에서 영화를 먼저 등록해주세요!")

    st.markdown("---")
    
    # 탭을 대대적으로 5개로 확장하여 극장 포털 완성!
    tab_list, tab_chart, tab_debate, tab_upcoming, tab_boxoffice = st.tabs([
        "📋 영화 목록 보기", 
        "📈 장르별 평점 분석", 
        "🔥 끝장 토론 광장", 
        "📅 개봉 예정작", 
        "🏆 박스오피스"
    ])
    
    # --------------------------------------------------------------------------
    # 5. 입력한 영화 목록 테이블 (Data Table View)
    # --------------------------------------------------------------------------
    with tab_list:
        if not df.empty:
            st.markdown("##### 📌 등록된 영화 목록 (최신순)")
            
            # 테이블을 역순(최신 등록순)으로 표시하여 사용자가 방금 입력한 항목이 맨 위에 오도록 합니다.
            df_display = df.iloc[::-1].reset_index(drop=True)
            
            # 영화 목록을 컬럼 설정과 함께 예쁘게 시각화합니다.
            st.dataframe(
                df_display,
                column_config={
                    "영화 제목": st.column_config.TextColumn("🎬 영화 제목", help="영화의 한글/영문 제목", width="medium", required=True),
                    "장르": st.column_config.TextColumn("🏷️ 장르", width="small"),
                    "평점": st.column_config.NumberColumn(
                        "⭐ 내 평점",
                        help="1~5점 사이의 평점",
                        format="%d 점",
                        width="small"
                    ),
                    "참여 인원": st.column_config.NumberColumn(
                        "👥 참여 인원",
                        help="평가에 참여한 누적 대중 수 (나 외의 투표 인원 반영)",
                        format="%d 명",
                        width="small"
                    ),
                    "한 줄 감상평": st.column_config.TextColumn("💬 한 줄 감상평", width="large"),
                    "등록 시간": st.column_config.TextColumn("⏰ 등록일시", width="medium")
                },
                use_container_width=True,
                hide_index=True
            )
            
            # ------------------------------------------------------------------
            # 8. CSV 파일 다운로드 기능 (Download CSV Button)
            # ------------------------------------------------------------------
            st.write("") # 간격 띄우기
            
            # 한글 깨짐을 방지하기 위해 'utf-8-sig' 인코딩을 적용합니다 (MS Excel 친화적).
            csv_data = df.to_csv(index=False).encode('utf-8-sig')
            
            # 예쁜 다운로드 레이아웃
            d_col1, d_col2 = st.columns([2, 1])
            with d_col2:
                st.download_button(
                    label="📥 CSV 데이터 다운로드",
                    data=csv_data,
                    file_name=f"CineScore_영화평점목록_{datetime.date.today()}.csv",
                    mime="text/csv",
                    use_container_width=True,
                    help="등록된 모든 영화 데이터를 엑셀에서 바로 읽을 수 있는 CSV 파일로 다운로드합니다."
                )
        else:
            st.warning("등록된 데이터가 없습니다.")
            
    # --------------------------------------------------------------------------
    # 6. 장르별 평균 평점 막대그래프 (Bar Chart View)
    # --------------------------------------------------------------------------
    with tab_chart:
        if not df.empty:
            st.markdown("##### 📊 장르별 평균 평점 분석")
            
            # 단순 평균 대신 대중 참여 인원수를 가중치로 반영한 장르별 '가중 평균 평점' 계산
            def calculate_weighted_avg(group):
                weights = group["참여 인원"].fillna(1).replace(0, 1)
                return (group["평점"] * weights).sum() / weights.sum()

            genre_stats = df.groupby("장르").apply(calculate_weighted_avg).reset_index(name="평점")
            # 평균 평점이 높은 순서로 정렬합니다.
            genre_stats = genre_stats.sort_values(by="평점", ascending=True)
            
            # Plotly Express를 사용하여 눈길을 사로잡는 아름다운 가로 막대 그래프를 그립니다.
            fig = px.bar(
                genre_stats,
                x="평점",
                y="장르",
                orientation='h',
                text="평점",
                color="평점",
                # 극장 팝콘 레드 테마 컬러 그라데이션
                color_continuous_scale=["#f97316", "#ea580c", "#dc2626", "#b91c1c"],
                labels={"평점": "평균 평점 (점)", "장르": "장르"},
                height=350
            )
            
            # 차트의 글꼴, 배경 투명도, 툴팁 스타일 등 디테일 튜닝
            fig.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font=dict(family="Pretendard, sans-serif", size=12, color="#1e293b"),
                margin=dict(l=20, r=20, t=10, b=10),
                xaxis=dict(
                    range=[0, 5.5],
                    gridcolor="rgba(185, 28, 28, 0.06)",
                    zeroline=False,
                    tickmode='linear',
                    tick0=0,
                    dtick=1
                ),
                yaxis=dict(
                    gridcolor="rgba(0,0,0,0)",
                    zeroline=False
                ),
                coloraxis_showscale=False # 컬러바를 숨겨서 더 심플하고 모던하게 표현
            )
            
            # 막대 위의 텍스트 포맷팅 (소수점 둘째자리까지)
            fig.update_traces(
                texttemplate='%{x:.2f}점',
                textposition='outside',
                cliponaxis=False,
                marker=dict(line=dict(width=0))
            )
            
            # 대시보드에 차트 렌더링
            st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})
        else:
            st.warning("분석할 데이터가 부족합니다. 먼저 영화를 기록해 주세요!")

    # --------------------------------------------------------------------------
    # 9. 시네마 끝장 토론 광장 (Debate Room Tab)
    # --------------------------------------------------------------------------
    with tab_debate:
        st.markdown("""
        <div style="background: white; border: 1px solid rgba(185, 28, 28, 0.12); border-radius: 20px; padding: 24px; margin-bottom: 25px; box-shadow: 0 4px 12px rgba(185, 28, 28, 0.02);">
            <h3 style="color: #b91c1c; font-weight: 800; margin: 0; display: flex; align-items: center; gap: 8px;">⚔️ 시네마 끝장 배틀룸</h3>
            <p style="font-size: 0.88rem; color: #64748b; margin-top: 4px; margin-bottom: 0;">
                등록된 영화 중 원하는 작품을 골라 명작파(👍) vs 망작파(👎) 대전을 시작하세요!
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # 현재 등록되어 있는 모든 고유 영화 목록 가져오기
        all_recorded_movies = df["영화 제목"].unique().tolist()
        
        if not all_recorded_movies:
            st.info("토론할 영화 목록이 비어 있습니다. 왼쪽 폼에서 영화를 먼저 등록해 주세요!")
        else:
            debate_movie = st.selectbox(
                "🍿 배틀 대상 영화 선택",
                options=all_recorded_movies,
                index=0,
                key="debate_movie_select"
            )
            
            # 선택한 영화의 토론 룸이 세션에 설정되어 있지 않다면 초기화
            if debate_movie not in st.session_state.debates:
                st.session_state.debates[debate_movie] = {
                    "pro": 0,
                    "con": 0,
                    "comments": []
                }
                
            room = st.session_state.debates[debate_movie]
            pro_v = room["pro"]
            con_v = room["con"]
            total_v = pro_v + con_v
            
            # 찬/반 백분율 계산
            if total_v > 0:
                pro_pct = int((pro_v / total_v) * 100)
                con_pct = 100 - pro_pct
            else:
                pro_pct = 50
                con_pct = 50
                
            # 찬성/반대 게이지 바 비주얼 렌더링
            st.markdown(f"""
            <div style="height: 34px; border-radius: 17px; background: #e2e8f0; overflow: hidden; display: flex; margin: 20px 0; font-weight: 800; color: white; font-size: 0.9rem; box-shadow: inset 0 2px 4px rgba(0,0,0,0.1);">
                <div style="background: linear-gradient(90deg, #10b981 0%, #059669 100%); width: {pro_pct}%; display: flex; align-items: center; justify-content: center; transition: all 0.6s cubic-bezier(0.25, 0.8, 0.25, 1); gap: 6px; white-space: nowrap;">
                    👍 명작 {pro_pct}% ({pro_v}표)
                </div>
                <div style="background: linear-gradient(90deg, #ef4444 0%, #dc2626 100%); width: {con_pct}%; display: flex; align-items: center; justify-content: center; transition: all 0.6s cubic-bezier(0.25, 0.8, 0.25, 1); gap: 6px; white-space: nowrap;">
                    망작 {con_pct}% ({con_v}표) 👎
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            # 즉석 원터치 투표 영역
            v_col1, v_col2 = st.columns(2)
            with v_col1:
                if st.button(f"👍 '{debate_movie}'는 명작이다! (+1)", use_container_width=True, key="vote_pro_btn"):
                    st.session_state.debates[debate_movie]["pro"] += 1
                    st.toast("명작 진영에 소중한 1표가 행사되었습니다!", icon="👍")
                    st.rerun()
            with v_col2:
                if st.button(f"👎 '{debate_movie}'는 망작이다! (+1)", use_container_width=True, key="vote_con_btn"):
                    st.session_state.debates[debate_movie]["con"] += 1
                    st.toast("망작 진영에 소중한 1표가 행사되었습니다!", icon="👎")
                    st.rerun()
                    
            st.markdown("---")
            
            # 실시간 토론 피드 리스트
            comments_list = room["comments"]
            st.markdown(f"##### 💬 실시간 배틀 코멘트 ({len(comments_list)}개)")
            
            # 스크롤 가능한 컨테이너 생성
            feed_container = st.container(height=300)
            with feed_container:
                if not comments_list:
                    st.write("아직 등록된 배틀 한마디가 없습니다. 첫 포문을 열어보세요!")
                else:
                    for c in reversed(comments_list):
                        nickname = c["nickname"]
                        stance = c["stance"]
                        comment = c["comment"]
                        date_str = c.get("date", "")
                        
                        if stance == "pro":
                            badge_color = "#10b981"
                            badge_text = "👍 명작파"
                        else:
                            badge_color = "#ef4444"
                            badge_text = "👎 망작파"
                            
                        st.markdown(f"""
                        <div style="background: white; border: 1px solid rgba(185, 28, 28, 0.06); border-radius: 12px; padding: 12px 16px; margin-bottom: 10px; display: flex; flex-direction: column; gap: 4px; box-shadow: 0 2px 6px rgba(0, 0, 0, 0.01);">
                            <div style="display: flex; justify-content: space-between; align-items: center;">
                                <div style="display: flex; align-items: center; gap: 8px;">
                                    <span style="font-weight: 700; font-size: 0.9rem; color: #0f172a;">{nickname}</span>
                                    <span style="font-size: 0.72rem; font-weight: 700; padding: 2px 8px; border-radius: 12px; color: white; background-color: {badge_color};">{badge_text}</span>
                                </div>
                                <span style="font-size: 0.72rem; color: #94a3b8;">{date_str}</span>
                            </div>
                            <div style="font-size: 0.88rem; color: #334155; line-height: 1.4; margin-top: 4px;">{comment}</div>
                        </div>
                        """, unsafe_allow_html=True)
                        
            # 토론 등록 폼
            st.markdown("###### ✏️ 토론 대전에 내 의견 추가")
            with st.form("debate_comment_form", clear_on_submit=True):
                df_col1, df_col2 = st.columns([1, 1])
                with df_col1:
                    d_nick = st.text_input("👤 닉네임", placeholder="비회원 별명", max_chars=15)
                with df_col2:
                    d_stance = st.selectbox("✊ 내 진영 선택", options=[("pro", "👍 명작 옹호파"), ("con", "👎 망작 처단파")], format_func=lambda x: x[1])
                    
                d_comm = st.text_input("💬 한마디 공격/변호", placeholder="유머러스하고 날카로운 토론 한마디를 남겨보세요! (최대 100자)", max_chars=100)
                d_submit = st.form_submit_button("🚀 배틀 코멘트 쏘기", use_container_width=True)
                
                if d_submit:
                    if not d_nick.strip():
                        st.error("⚠️ 닉네임은 필수 입력 항목입니다.")
                    elif not d_comm.strip():
                        st.error("⚠️ 코멘트 내용을 입력해 주세요!")
                    else:
                        now_c = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                        new_comment = {
                            "nickname": d_nick.strip(),
                            "stance": d_stance[0],
                            "comment": d_comm.strip(),
                            "date": now_c
                        }
                        st.session_state.debates[debate_movie]["comments"].append(new_comment)
                        st.toast("🚀 배틀 코멘트가 성공적으로 발사되었습니다!", icon="🚀")
                        st.rerun()

    # --------------------------------------------------------------------------
    # 10. 개봉 예정 영화 탭 (Upcoming Tab)
    # --------------------------------------------------------------------------
    with tab_upcoming:
        st.markdown("""
        <div style="background: white; border: 1px solid rgba(185, 28, 28, 0.12); border-radius: 20px; padding: 24px; margin-bottom: 25px; box-shadow: 0 4px 12px rgba(185, 28, 28, 0.02);">
            <h3 style="color: #b91c1c; font-weight: 800; margin: 0; display: flex; align-items: center; gap: 8px;">📅 2026-2027 가장 기대되는 개봉 예정작</h3>
            <p style="font-size: 0.88rem; color: #64748b; margin-top: 4px; margin-bottom: 0;">
                개봉을 손꼽아 기다리는 영화를 확인하고, 내 기대감 투표로 기대도 게이지를 채워주세요! (4개씩 나누어 슬라이드)
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        upcoming_movies = st.session_state.upcoming
        
        # 페이징 연산
        items_per_page = 4
        start_idx = (st.session_state.upcoming_page - 1) * items_per_page
        end_idx = start_idx + items_per_page
        page_movies = upcoming_movies[start_idx:end_idx]
        
        # 2열 바둑판(그리드) 형식으로 렌더링
        for i in range(0, len(page_movies), 2):
            cols = st.columns(2, gap="medium")
            for j in range(2):
                if i + j < len(page_movies):
                    movie = page_movies[i + j]
                    with cols[j]:
                        movie_id = movie["id"]
                        title = movie["title"]
                        genre = movie["genre"]
                        rel_date = movie["date"]
                        director = movie["director"]
                        cast = movie["cast"]
                        plot = movie["plot"]
                        score = movie["score"]
                        voters = movie["voters"]
                        
                        has_voted = movie_id in st.session_state.voted_upcoming
                        
                        # 영화 카드 프레임 구성
                        st.markdown(f"""
                        <div style="background: white; border: 1px solid rgba(185, 28, 28, 0.12); border-radius: 20px; overflow: hidden; box-shadow: 0 4px 15px rgba(0, 0, 0, 0.02); display: flex; flex-direction: column; height: 100%; margin-bottom: 10px;">
                            <div style="height: 8px; background: linear-gradient(135deg, #b91c1c 0%, #ea580c 100%);"></div>
                            <div style="padding: 24px; flex-grow: 1; display: flex; flex-direction: column; justify-content: space-between;">
                                <div>
                                    <div style="display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 8px;">
                                        <h4 style="margin: 0; font-size: 1.25rem; font-weight: 800; color: #0f172a;">{title}</h4>
                                        <span style="background: rgba(185, 28, 28, 0.05); border: 1px solid rgba(185, 28, 28, 0.15); color: #b91c1c; padding: 2px 8px; border-radius: 8px; font-size: 0.75rem; font-weight: 700;">{genre}</span>
                                    </div>
                                    <div style="background: rgba(217, 119, 6, 0.08); color: #d97706; padding: 4px 12px; border-radius: 20px; font-size: 0.78rem; font-weight: 700; width: fit-content; margin-bottom: 12px;">{rel_date}</div>
                                    <div style="font-size: 0.82rem; color: #475569; margin-bottom: 4px;"><b>🎬 감독:</b> {director}</div>
                                    <div style="font-size: 0.82rem; color: #475569; margin-bottom: 10px;"><b>👥 주연:</b> {cast}</div>
                                    <p style="font-size: 0.85rem; color: #334155; line-height: 1.45; margin: 12px 0; min-height: 70px;">{plot}</p>
                                </div>
                            </div>
                        </div>
                        """, unsafe_allow_html=True)
                        
                        # 기대 게이지 및 인원 수
                        st.markdown(f"""
                        <div style="padding: 0 24px 10px 24px; background: white; border-radius: 0; border: 1px solid rgba(185, 28, 28, 0.12); border-top: none; border-bottom: none; margin-top: -22px;">
                            <div style="display: flex; justify-content: space-between; font-size: 0.78rem; font-weight: 700; margin-bottom: 4px; color: #1e293b;">
                                <span>🔥 유저 기대 지표</span>
                                <span style="color: #b91c1c;">{score}% ({voters}명 참여)</span>
                            </div>
                        </div>
                        """, unsafe_allow_html=True)
                        
                        # 기대 게이지 프로그레스 바
                        st.progress(score / 100.0)
                        
                        # 투표 상호작용
                        btn_label = "💚 기대작 투표 완료" if has_voted else "👍 나도 기대됩니다! (+1)"
                        if st.button(btn_label, key=f"expect_btn_{movie_id}", disabled=has_voted, use_container_width=True):
                            movie["voters"] += 1
                            if movie["score"] < 100:
                                movie["score"] = min(100, movie["score"] + 1)
                            st.session_state.voted_upcoming.add(movie_id)
                            st.toast(f"🎉 '{title}'에 대한 나의 소중한 한 표가 접수되었습니다!", icon="💚")
                            st.rerun()
                        st.markdown("<div style='margin-bottom: 10px;'></div>", unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        
        # 하단 페이지네이션 제어
        total_pages = (len(upcoming_movies) + items_per_page - 1) // items_per_page
        p_col1, p_col2, p_col3 = st.columns([2, 3, 2])
        
        with p_col1:
            if st.button("◀ 이전 페이지", disabled=(st.session_state.upcoming_page == 1), use_container_width=True, key="prev_upcoming_page_btn"):
                st.session_state.upcoming_page -= 1
                st.rerun()
        with p_col2:
            st.markdown(f"<div style='text-align: center; font-weight: 800; font-size: 1rem; color: #1e293b; padding-top: 6px;'>{st.session_state.upcoming_page} / {total_pages} 페이지</div>", unsafe_allow_html=True)
        with p_col3:
            if st.button("다음 페이지 ▶", disabled=(st.session_state.upcoming_page == total_pages), use_container_width=True, key="next_upcoming_page_btn"):
                st.session_state.upcoming_page += 1
                st.rerun()

    # --------------------------------------------------------------------------
    # 11. 금주 박스오피스 TOP 5 예매 순위 (BoxOffice Tab)
    # --------------------------------------------------------------------------
    with tab_boxoffice:
        st.markdown("""
        <div style="background: white; border: 1px solid rgba(185, 28, 28, 0.12); border-radius: 20px; padding: 24px; margin-bottom: 25px; box-shadow: 0 4px 12px rgba(185, 28, 28, 0.02);">
            <h3 style="color: #b91c1c; font-weight: 800; margin: 0; display: flex; align-items: center; gap: 8px;">🏆 금주 박스오피스 예매 순위 TOP 5</h3>
            <p style="font-size: 0.88rem; color: #64748b; margin-top: 4px; margin-bottom: 0;">
                현재 영화 극장가 예매 순위 정보입니다. 보고 오신 영화가 있다면 즉시 내 영화첩에 담아보세요!
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        box_office_data = initial_boxoffice
        
        for bo in box_office_data:
            rank = bo["rank"]
            title = bo["title"]
            genre = bo["genre"]
            rating = bo["rating"]
            weekly = bo["weeklyAudience"]
            cum = bo["cumAudience"]
            trend = bo["trend"]
            
            # 메달 배경 그라데이션 매칭
            if rank == 1:
                medal_style = "background: linear-gradient(135deg, #fbbf24 0%, #d97706 100%);"
            elif rank == 2:
                medal_style = "background: linear-gradient(135deg, #cbd5e1 0%, #64748b 100%);"
            elif rank == 3:
                medal_style = "background: linear-gradient(135deg, #ca8a04 0%, #854d0e 100%);"
            else:
                medal_style = "background: linear-gradient(135deg, #94a3b8 0%, #475569 100%);"
                
            # 트렌드 상태 표시 배지
            if trend == "keep":
                trend_html = '<span style="font-weight:800; padding:2px 6px; border-radius:6px; font-size:0.72rem; background:rgba(148, 163, 184, 0.08); color:#64748b;">- 유지</span>'
            elif trend == "up":
                trend_html = '<span style="font-weight:800; padding:2px 6px; border-radius:6px; font-size:0.72rem; background:rgba(5, 150, 105, 0.08); color:#059669;">▲ 상승</span>'
            elif trend == "down":
                trend_html = '<span style="font-weight:800; padding:2px 6px; border-radius:6px; font-size:0.72rem; background:rgba(220, 38, 38, 0.08); color:#dc2626;">▼ 하락</span>'
            else:
                trend_html = '<span style="font-weight:800; padding:2px 6px; border-radius:6px; font-size:0.72rem; background:rgba(185, 28, 28, 0.08); color:#b91c1c;">NEW 진입</span>'
                
            stars_visual = "★" * int(rating) + "☆" * (5 - int(rating))
            
            # 박스오피스 리스트 아이템 레이아웃
            st.markdown(f"""
            <div style="background: white; border: 1px solid rgba(185, 28, 28, 0.1); border-radius: 16px; padding: 18px 24px; display: flex; align-items: center; justify-content: space-between; gap: 20px; box-shadow: 0 4px 10px rgba(0, 0, 0, 0.01); transition: all 0.3s ease; margin-bottom: 12px;">
                <div style="display: flex; align-items: center; gap: 20px; flex-grow: 1;">
                    <div style="width: 44px; height: 44px; border-radius: 50%; display: flex; justify-content: center; align-items: center; font-weight: 800; font-size: 1.2rem; color: white; box-shadow: 0 4px 10px rgba(0,0,0,0.15); text-shadow: 0 1px 3px rgba(0,0,0,0.3); flex-shrink: 0; {medal_style}">{rank}</div>
                    <div style="display: flex; flex-direction: column; gap: 4px;">
                        <span style="font-size: 1.15rem; font-weight: 800; color: #0f172a;">{title}</span>
                        <div style="display: flex; align-items: center; gap: 12px; font-size: 0.8rem; color: #64748b;">
                            <span style="color:#b91c1c; font-weight:700;">평점 {rating} ({stars_visual})</span>
                            <span>|</span>
                            <span>{genre}</span>
                            <span>|</span>
                            {trend_html}
                        </div>
                    </div>
                </div>
                <div style="display: flex; align-items: center; gap: 25px; flex-shrink: 0;">
                    <div style="text-align: right; margin-right: 15px;">
                        <div style="font-size: 0.92rem; font-weight: 700; color: #0f172a;">주간 관객 {weekly:,}명</div>
                        <div style="font-size: 0.75rem; color: #94a3b8; margin-top: 2px;">누적 관객 {cum:,}명</div>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            # 내 다이어리에 담기 폼 연동 버튼 (버퍼 주입 후 Rerun)
            if st.button(f"🍿 '{title}' 내 다이어리에 담기", key=f"add_diary_btn_{rank}", use_container_width=True):
                st.session_state.form_title = title
                st.session_state.form_genre = genre
                st.toast(f"🍿 '{title}' 영화가 왼쪽 기록 폼에 세팅되었습니다! 평점과 감상평을 기록해보세요.", icon="🍿")
                st.rerun()

# ==============================================================================
# 12. 푸터 영역 (Footer)
# ==============================================================================
st.markdown("""
<div style="text-align: center; margin-top: 5rem; padding: 20px; border-top: 1px solid rgba(185, 28, 28, 0.08); color: #64748b; font-size: 0.85rem;">
    CineScore 영화 평점 관리 앱 • Python, Streamlit & Pandas로 제작되었습니다.<br>
    © 2026 CineScore Team. All rights reserved.
</div>
""", unsafe_allow_html=True)
