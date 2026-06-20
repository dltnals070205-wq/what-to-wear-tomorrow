from __future__ import annotations

import json
import re
from dataclasses import dataclass
from itertools import product
from typing import Any

import streamlit as st


st.set_page_config(
    page_title="내일 뭐 입지?",
    page_icon="👕",
    layout="wide",
    initial_sidebar_state="collapsed",
)


BRAND_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Noto+Sans+KR:wght@400;500;700;800&display=swap');

:root {
  --ink: #1c1f24;
  --muted: #68707d;
  --line: #e7e2da;
  --paper: #faf8f4;
  --panel: #ffffff;
  --coral: #e85d4f;
  --teal: #0f8b8d;
  --mustard: #d29b20;
  --navy: #26364f;
  --mint: #e2f3ef;
  --rose: #fff0ed;
}

html, body, [class*="css"] {
  font-family: 'Inter', 'Noto Sans KR', sans-serif;
}

.stApp {
  background:
    linear-gradient(180deg, rgba(250,248,244,0.96), rgba(250,248,244,1)),
    radial-gradient(circle at 20% 0%, rgba(232,93,79,0.10), transparent 26%),
    radial-gradient(circle at 80% 15%, rgba(15,139,141,0.12), transparent 28%);
  color: var(--ink);
}

.block-container {
  padding-top: 2.2rem;
  padding-bottom: 3rem;
  max-width: 1180px;
}

.hero {
  display: grid;
  grid-template-columns: minmax(0, 1.15fr) minmax(280px, 0.85fr);
  gap: 28px;
  align-items: stretch;
  margin-bottom: 22px;
}

.hero-copy {
  padding: 30px 0 18px;
}

.eyebrow {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  color: var(--teal);
  font-weight: 800;
  font-size: 0.86rem;
  text-transform: uppercase;
  letter-spacing: 0;
  margin-bottom: 12px;
}

.hero h1 {
  margin: 0;
  font-size: clamp(2.25rem, 4vw, 4.8rem);
  line-height: 1.02;
  letter-spacing: 0;
  color: var(--ink);
}

.hero p {
  margin-top: 18px;
  max-width: 680px;
  color: var(--muted);
  font-size: 1.06rem;
  line-height: 1.7;
}

.lookbook {
  min-height: 280px;
  border: 1px solid var(--line);
  border-radius: 8px;
  overflow: hidden;
  background:
    linear-gradient(135deg, rgba(28,31,36,0.88), rgba(38,54,79,0.60)),
    url('https://images.unsplash.com/photo-1483985988355-763728e1935b?auto=format&fit=crop&w=1200&q=80');
  background-size: cover;
  background-position: center;
  position: relative;
}

.lookbook::after {
  content: "AI FITTING ROOM";
  position: absolute;
  left: 20px;
  bottom: 18px;
  color: rgba(255,255,255,0.92);
  font-weight: 800;
  font-size: 0.9rem;
  letter-spacing: 0;
}

.section-title {
  display: flex;
  align-items: center;
  gap: 10px;
  margin: 6px 0 12px;
  font-size: 1.05rem;
  font-weight: 800;
  color: var(--navy);
}

.section-title span {
  width: 9px;
  height: 22px;
  border-radius: 8px;
  background: linear-gradient(180deg, var(--coral), var(--mustard));
  display: inline-block;
}

.metric-strip {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 10px;
  margin: 12px 0 20px;
}

.metric {
  border: 1px solid var(--line);
  background: rgba(255,255,255,0.82);
  border-radius: 8px;
  padding: 13px 14px;
}

.metric b {
  display: block;
  font-size: 0.78rem;
  color: var(--muted);
  margin-bottom: 4px;
}

.metric strong {
  font-size: 1rem;
  color: var(--ink);
}

.tag-row {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin: 6px 0 10px;
}

.tag {
  display: inline-flex;
  align-items: center;
  min-height: 30px;
  padding: 5px 10px;
  border-radius: 999px;
  border: 1px solid var(--line);
  background: #fff;
  color: var(--navy);
  font-size: 0.84rem;
  font-weight: 700;
}

.outfit-summary {
  border: 1px solid #d9d0c4;
  background: #ffffff;
  border-radius: 8px;
  padding: 18px;
  margin: 8px 0 14px;
}

.outfit-summary h3 {
  margin: 0 0 10px;
  color: var(--ink);
  font-size: 1.12rem;
  line-height: 1.42;
}

.outfit-summary p {
  margin: 0 0 12px;
  color: #3d4654;
  line-height: 1.62;
  font-weight: 650;
}

.outfit-list {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
  gap: 8px;
}

.outfit-line {
  border: 1px solid var(--line);
  border-radius: 8px;
  background: var(--paper);
  padding: 10px 12px;
  color: var(--ink);
  font-weight: 800;
}

.outfit-line b {
  color: var(--teal);
  margin-right: 6px;
}

.json-box {
  border: 1px solid var(--line);
  border-radius: 8px;
  background: #111827;
  color: #e5e7eb;
  padding: 16px;
  overflow-x: auto;
  font-size: 0.88rem;
}

div[data-testid="stSlider"] {
  padding: 3px 0 4px;
}

.stButton > button {
  border-radius: 8px;
  border: 1px solid var(--line);
  background: #fff;
  color: var(--ink);
  font-weight: 800;
  min-height: 42px;
}

.stButton > button:hover {
  border-color: var(--teal);
  color: var(--teal);
}

div[data-testid="stRadio"] label,
div[data-testid="stNumberInput"] label,
div[data-testid="stSlider"] label,
div[data-testid="stTextArea"] label,
div[data-testid="stTextInput"] label {
  color: var(--ink) !important;
  font-weight: 800 !important;
}

div[data-testid="stRadio"] p,
div[data-testid="stRadio"] span,
div[data-testid="stNumberInput"] p,
div[data-testid="stNumberInput"] span,
div[data-testid="stSlider"] p,
div[data-testid="stSlider"] span,
div[data-testid="stTextArea"] p,
div[data-testid="stTextArea"] span {
  color: var(--ink) !important;
}

div[role="radiogroup"] {
  gap: 10px;
}

div[role="radiogroup"] label {
  border: 1px solid #cfc6ba;
  border-radius: 8px;
  background: #ffffff;
  padding: 10px 12px;
  min-height: 44px;
}

div[role="radiogroup"] label:has(input:checked) {
  border-color: var(--teal);
  background: #e8f7f3;
  box-shadow: 0 0 0 1px rgba(15,139,141,0.22);
}

textarea, input {
  border-radius: 8px !important;
  color: var(--ink) !important;
  background-color: #ffffff !important;
  border-color: #bdb4a8 !important;
}

textarea::placeholder,
input::placeholder {
  color: #7a8390 !important;
}

div[data-baseweb="input"],
div[data-baseweb="textarea"] {
  background-color: #ffffff !important;
  border-color: #bdb4a8 !important;
}

div[data-baseweb="input"] > div,
div[data-baseweb="textarea"] > div {
  background-color: #ffffff !important;
  color: var(--ink) !important;
}

.stCaption,
div[data-testid="stCaptionContainer"],
div[data-testid="stCaptionContainer"] p {
  color: #3d4654 !important;
  font-weight: 700;
}

@media (max-width: 900px) {
  .hero {
    grid-template-columns: 1fr;
  }
  .metric-strip {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

@media (max-width: 560px) {
  .metric-strip {
    grid-template-columns: 1fr;
  }
}
</style>
"""


@dataclass(frozen=True)
class StyleAnalysis:
    tpo: str
    mood: str
    colors: list[str]
    categories: list[str]
    keywords: list[str]
    season: str


MOOD_RULES = {
    "캐주얼": ["꾸안꾸", "편하게", "데일리", "자연스럽", "캠퍼스", "산책"],
    "스트릿": ["힙", "스트릿", "오버핏", "개성", "트렌디"],
    "미니멀": ["미니멀", "깔끔", "단정", "심플", "차분"],
    "포멀": ["면접", "발표", "하객", "격식", "비즈니스", "출근"],
    "로맨틱": ["데이트", "소개팅", "로맨틱", "러블리", "여리", "부드럽"],
    "리조트": ["제주", "바닷가", "여행", "휴양", "바캉스", "해변"],
}

MOOD_PRIORITY = ["포멀", "리조트", "스트릿", "로맨틱", "캐주얼", "미니멀"]

TPO_RULES = {
    "공식 석상": ["면접", "발표", "컨퍼런스", "비즈니스", "미팅"],
    "데이트": ["데이트", "소개팅", "기념일"],
    "휴양지": ["제주", "바닷가", "여행", "휴양", "해변", "바캉스"],
    "출근/등교": ["출근", "등교", "캠퍼스", "강의", "오피스"],
    "야외 활동": ["피크닉", "산책", "축제", "나들이", "한강"],
}

COLOR_RULES = {
    "Black": ["블랙", "검정", "올블랙", "black"],
    "White": ["화이트", "흰", "아이보리", "white"],
    "Blue": ["블루", "파랑", "데님", "청"],
    "Beige": ["베이지", "크림", "카키"],
    "Gray": ["그레이", "회색"],
    "Navy": ["네이비", "남색"],
    "Red": ["레드", "빨강", "버건디"],
    "Green": ["그린", "초록"],
}

CATEGORY_RULES = {
    "린넨셔츠": ["린넨", "셔츠", "남방"],
    "티셔츠": ["티셔츠", "티", "반팔", "그래픽"],
    "블라우스": ["블라우스", "새틴"],
    "맨투맨": ["맨투맨", "스웨트", "후드"],
    "니트": ["니트", "가디건"],
    "블레이저": ["자켓", "재킷", "블레이저", "아우터"],
    "와이드슬랙스": ["슬랙스", "와이드", "바지"],
    "치노팬츠": ["치노", "면바지"],
    "데님팬츠": ["청바지", "데님"],
    "스커트": ["스커트", "치마"],
    "원피스": ["원피스", "드레스"],
    "스니커즈": ["스니커즈", "운동화"],
    "샌들": ["샌들", "슬리퍼"],
    "부츠": ["부츠", "워커"],
    "로퍼": ["로퍼", "구두"],
    "악세사리": ["악세사리", "액세서리", "모자", "가방", "벨트", "시계", "선글라스", "목걸이"],
}

SEASON_RULES = {
    "봄/가을": ["봄", "가을", "간절기", "선선"],
    "여름": ["여름", "덥", "시원", "바닷가", "휴양", "린넨"],
    "겨울": ["겨울", "춥", "코트", "패딩", "따뜻"],
}


MOCK_CATALOG = [
    {
        "slot": "상의",
        "name": "오픈칼라 린넨 셔츠",
        "category": "린넨셔츠",
        "moods": ["캐주얼", "리조트", "미니멀"],
        "tpos": ["휴양지", "데이트", "야외 활동"],
        "colors": ["White", "Beige", "Blue"],
        "price": 49000,
        "emoji": "👔",
    },
    {
        "slot": "상의",
        "name": "크리스프 코튼 셔츠",
        "category": "린넨셔츠",
        "moods": ["포멀", "미니멀"],
        "tpos": ["공식 석상", "출근/등교"],
        "colors": ["White", "Blue"],
        "price": 69000,
        "emoji": "👕",
    },
    {
        "slot": "상의",
        "name": "소프트 루즈핏 니트",
        "category": "니트",
        "moods": ["로맨틱", "캐주얼", "미니멀"],
        "tpos": ["데이트", "출근/등교"],
        "colors": ["Beige", "Gray", "White"],
        "price": 58000,
        "emoji": "🧶",
    },
    {
        "slot": "상의",
        "name": "그래픽 오버핏 티셔츠",
        "category": "티셔츠",
        "moods": ["스트릿", "캐주얼"],
        "tpos": ["야외 활동", "데이트", "출근/등교"],
        "colors": ["Black", "White", "Blue"],
        "price": 42000,
        "emoji": "👕",
    },
    {
        "slot": "상의",
        "name": "새틴 드레이프 블라우스",
        "category": "블라우스",
        "moods": ["로맨틱", "미니멀", "포멀"],
        "tpos": ["데이트", "공식 석상", "출근/등교"],
        "colors": ["White", "Beige", "Navy"],
        "price": 72000,
        "emoji": "👚",
    },
    {
        "slot": "상의",
        "name": "헤비 코튼 맨투맨",
        "category": "맨투맨",
        "moods": ["캐주얼", "스트릿"],
        "tpos": ["야외 활동", "출근/등교"],
        "colors": ["Gray", "Navy", "Green"],
        "price": 59000,
        "emoji": "👕",
    },
    {
        "slot": "상의",
        "name": "베이직 코튼 티셔츠",
        "category": "티셔츠",
        "moods": ["캐주얼", "미니멀", "스트릿"],
        "tpos": ["야외 활동", "출근/등교", "데이트", "휴양지"],
        "colors": ["White", "Black", "Gray"],
        "price": 9900,
        "emoji": "👕",
    },
    {
        "slot": "하의",
        "name": "모던 와이드 슬랙스",
        "category": "와이드슬랙스",
        "moods": ["미니멀", "포멀", "캐주얼"],
        "tpos": ["공식 석상", "출근/등교", "데이트"],
        "colors": ["Black", "Gray", "Navy"],
        "price": 79000,
        "emoji": "👖",
    },
    {
        "slot": "하의",
        "name": "워시드 스트레이트 데님",
        "category": "데님팬츠",
        "moods": ["캐주얼", "스트릿", "로맨틱"],
        "tpos": ["데이트", "야외 활동", "출근/등교"],
        "colors": ["Blue", "Black"],
        "price": 62000,
        "emoji": "👖",
    },
    {
        "slot": "하의",
        "name": "릴랙스 치노 팬츠",
        "category": "치노팬츠",
        "moods": ["캐주얼", "리조트", "미니멀"],
        "tpos": ["휴양지", "야외 활동", "출근/등교"],
        "colors": ["Beige", "Green", "Navy"],
        "price": 56000,
        "emoji": "👖",
    },
    {
        "slot": "하의",
        "name": "A라인 미디 스커트",
        "category": "스커트",
        "moods": ["로맨틱", "미니멀", "포멀"],
        "tpos": ["데이트", "공식 석상", "출근/등교"],
        "colors": ["Black", "Beige", "Navy"],
        "price": 68000,
        "emoji": "👗",
    },
    {
        "slot": "하의",
        "name": "이지 밴딩 팬츠",
        "category": "치노팬츠",
        "moods": ["캐주얼", "미니멀", "리조트"],
        "tpos": ["휴양지", "야외 활동", "출근/등교"],
        "colors": ["Black", "Beige", "Gray"],
        "price": 19900,
        "emoji": "👖",
    },
    {
        "slot": "아우터",
        "name": "테일러드 싱글 블레이저",
        "category": "블레이저",
        "moods": ["포멀", "미니멀", "로맨틱"],
        "tpos": ["공식 석상", "데이트", "출근/등교"],
        "colors": ["Black", "Navy", "Gray"],
        "price": 129000,
        "emoji": "🧥",
    },
    {
        "slot": "아우터",
        "name": "라이트 코튼 자켓",
        "category": "블레이저",
        "moods": ["캐주얼", "리조트", "스트릿"],
        "tpos": ["휴양지", "야외 활동", "데이트"],
        "colors": ["Beige", "Green", "White"],
        "price": 89000,
        "emoji": "🧥",
    },
    {
        "slot": "아우터",
        "name": "라이트 니트 가디건",
        "category": "니트",
        "moods": ["캐주얼", "미니멀", "로맨틱"],
        "tpos": ["데이트", "출근/등교", "야외 활동"],
        "colors": ["Gray", "Beige", "White"],
        "price": 29000,
        "emoji": "🧥",
    },
    {
        "slot": "신발",
        "name": "클린 레더 스니커즈",
        "category": "스니커즈",
        "moods": ["캐주얼", "스트릿", "미니멀", "리조트"],
        "tpos": ["데이트", "야외 활동", "휴양지", "출근/등교"],
        "colors": ["White", "Black"],
        "price": 83000,
        "emoji": "👟",
    },
    {
        "slot": "신발",
        "name": "페니 로퍼",
        "category": "로퍼",
        "moods": ["포멀", "미니멀", "로맨틱"],
        "tpos": ["공식 석상", "데이트", "출근/등교"],
        "colors": ["Black", "Brown"],
        "price": 118000,
        "emoji": "👞",
    },
    {
        "slot": "신발",
        "name": "레더 스트랩 샌들",
        "category": "샌들",
        "moods": ["리조트", "캐주얼", "로맨틱"],
        "tpos": ["휴양지", "데이트", "야외 활동"],
        "colors": ["Brown", "Black", "Beige"],
        "price": 65000,
        "emoji": "👡",
    },
    {
        "slot": "신발",
        "name": "첼시 앵클 부츠",
        "category": "부츠",
        "moods": ["스트릿", "미니멀", "로맨틱"],
        "tpos": ["데이트", "야외 활동", "출근/등교"],
        "colors": ["Black", "Brown"],
        "price": 132000,
        "emoji": "🥾",
    },
    {
        "slot": "신발",
        "name": "라이트 캔버스 스니커즈",
        "category": "스니커즈",
        "moods": ["캐주얼", "미니멀", "스트릿", "리조트"],
        "tpos": ["야외 활동", "데이트", "휴양지", "출근/등교"],
        "colors": ["White", "Black", "Beige"],
        "price": 14900,
        "emoji": "👟",
    },
    {
        "slot": "악세사리",
        "name": "슬림 레더 벨트",
        "category": "악세사리",
        "moods": ["포멀", "미니멀"],
        "tpos": ["공식 석상", "출근/등교"],
        "colors": ["Black", "Brown"],
        "price": 39000,
        "emoji": "◼",
    },
    {
        "slot": "악세사리",
        "name": "메탈 라운드 워치",
        "category": "악세사리",
        "moods": ["포멀", "미니멀", "로맨틱"],
        "tpos": ["공식 석상", "데이트", "출근/등교"],
        "colors": ["Silver", "Black", "White"],
        "price": 99000,
        "emoji": "⌚",
    },
    {
        "slot": "악세사리",
        "name": "캔버스 크로스백",
        "category": "악세사리",
        "moods": ["캐주얼", "스트릿", "리조트"],
        "tpos": ["휴양지", "야외 활동", "데이트", "출근/등교"],
        "colors": ["Beige", "Black", "Green"],
        "price": 54000,
        "emoji": "👜",
    },
    {
        "slot": "악세사리",
        "name": "틴트 선글라스",
        "category": "악세사리",
        "moods": ["리조트", "스트릿", "캐주얼"],
        "tpos": ["휴양지", "야외 활동"],
        "colors": ["Black", "Brown"],
        "price": 45000,
        "emoji": "🕶️",
    },
    {
        "slot": "악세사리",
        "name": "니트 숄더 머플러",
        "category": "악세사리",
        "moods": ["로맨틱", "캐주얼", "미니멀"],
        "tpos": ["데이트", "출근/등교", "야외 활동"],
        "colors": ["Beige", "Gray", "White"],
        "price": 32000,
        "emoji": "🧣",
    },
    {
        "slot": "악세사리",
        "name": "미니 캔버스 토트",
        "category": "악세사리",
        "moods": ["캐주얼", "미니멀", "리조트"],
        "tpos": ["휴양지", "야외 활동", "출근/등교", "데이트"],
        "colors": ["White", "Beige", "Black"],
        "price": 4900,
        "emoji": "👜",
    },
]


def find_matches(text: str, rules: dict[str, list[str]]) -> list[str]:
    normalized = text.lower()
    matches = []
    for label, keywords in rules.items():
        if any(keyword.lower() in normalized for keyword in keywords):
            matches.append(label)
    return matches


def pick_primary(labels: list[str], priority: list[str]) -> str:
    for label in priority:
        if label in labels:
            return label
    return labels[0]


def analyze_style(text: str) -> StyleAnalysis:
    cleaned = re.sub(r"\s+", " ", text.strip())
    tpos = find_matches(cleaned, TPO_RULES)
    moods = find_matches(cleaned, MOOD_RULES)
    colors = find_matches(cleaned, COLOR_RULES)
    categories = find_matches(cleaned, CATEGORY_RULES)
    seasons = find_matches(cleaned, SEASON_RULES)

    if "올블랙" in cleaned and "Black" not in colors:
        colors.append("Black")

    if not tpos:
        tpos = ["일상"]
    if not moods:
        moods = ["미니멀"]
    primary_mood = pick_primary(moods, MOOD_PRIORITY)
    if not colors:
        colors = ["White", "Black"]
    inferred_categories = infer_categories(primary_mood, tpos[0])
    categories = list(dict.fromkeys(categories + inferred_categories))
    if not seasons:
        seasons = ["봄/가을"]

    keywords = sorted(set(re.findall(r"[가-힣A-Za-z0-9]+", cleaned)))[:12]
    return StyleAnalysis(
        tpo=tpos[0],
        mood=primary_mood,
        colors=colors,
        categories=categories,
        keywords=keywords,
        season=seasons[0],
    )


def infer_categories(mood: str, tpo: str) -> list[str]:
    if tpo == "공식 석상" or mood == "포멀":
        return ["린넨셔츠", "블레이저", "와이드슬랙스", "로퍼", "악세사리"]
    if tpo == "휴양지" or mood == "리조트":
        return ["린넨셔츠", "치노팬츠", "샌들", "악세사리"]
    if mood == "스트릿":
        return ["티셔츠", "데님팬츠", "부츠", "스니커즈", "악세사리"]
    if mood == "로맨틱":
        return ["블라우스", "니트", "스커트", "로퍼", "악세사리"]
    return ["맨투맨", "린넨셔츠", "치노팬츠", "스니커즈", "악세사리"]


def build_query(
    gender: str,
    height: int,
    weight: int,
    budget: tuple[int, int],
    analysis: StyleAnalysis,
) -> dict[str, Any]:
    fit = "regular"
    if height >= 180:
        fit = "long-friendly"
    if weight >= 85:
        fit = "relaxed"
    if weight <= 50:
        fit = "slim-friendly"

    return {
        "gender": gender,
        "height_cm": height,
        "weight_kg": weight,
        "fit_hint": fit,
        "tpo": analysis.tpo,
        "mood": analysis.mood,
        "colors": analysis.colors,
        "categories": analysis.categories,
        "season": analysis.season,
        "min_price": budget[0],
        "max_price": budget[1],
        "keywords": analysis.keywords,
    }


def score_item(item: dict[str, Any], query: dict[str, Any]) -> int:
    score = 0
    if item["category"] in query["categories"]:
        score += 40
        category_rank = query["categories"].index(item["category"])
        score += max(0, 14 - category_rank * 3)
    if query["mood"] in item["moods"]:
        score += 26
    if query["tpo"] in item["tpos"]:
        score += 22
    if set(query["colors"]).intersection(item["colors"]):
        score += 14
    if item["price"] <= query["max_price"]:
        score += 8
    else:
        score -= 80
    return score


def ranked_candidates(slot: str, query: dict[str, Any], limit: int = 5) -> list[dict[str, Any]]:
    candidates = [item for item in MOCK_CATALOG if item["slot"] == slot]
    return sorted(candidates, key=lambda item: score_item(item, query), reverse=True)[:limit]


def outfit_score(outfit: list[dict[str, Any]], query: dict[str, Any]) -> int:
    total = sum(item["price"] for item in outfit)
    score = sum(score_item(item, query) for item in outfit)
    min_price = query["min_price"]
    max_price = query["max_price"]
    if total > max_price:
        score -= (total - max_price) // 100
    elif total < min_price:
        score -= (min_price - total) // 1000
    else:
        score += 45
        score += max(0, 20 - ((max_price - total) // 50_000))
    if any(item["slot"] == "악세사리" for item in outfit):
        score += 12
    if any(item["slot"] == "아우터" for item in outfit):
        score += 8
    return int(score)


def recommend_outfit(query: dict[str, Any]) -> list[dict[str, Any]]:
    required_slots = ["상의", "하의", "신발"]
    optional_slot_sets = [
        ["아우터", "악세사리"],
        ["악세사리"],
        ["아우터"],
        [],
    ]
    max_price = query["max_price"]
    best_combo: list[dict[str, Any]] | None = None
    best_score = -10**9

    for require_minimum in [True, False]:
        best_combo = None
        best_score = -10**9
        for optional_slots in optional_slot_sets:
            slots = required_slots + optional_slots
            candidate_groups = [ranked_candidates(slot, query) for slot in slots]
            for combo in product(*candidate_groups):
                outfit = [item.copy() for item in combo]
                total = sum(item["price"] for item in outfit)
                if total > max_price:
                    continue
                if require_minimum and total < query["min_price"]:
                    continue
                current_score = outfit_score(outfit, query)
                if current_score > best_score:
                    best_combo = outfit
                    best_score = current_score
            if best_combo is not None:
                break
        if best_combo is not None:
            break

    if best_combo is None:
        affordable = [item for item in MOCK_CATALOG if item["price"] <= max_price]
        if affordable:
            best_combo = [max(affordable, key=lambda item: score_item(item, query)).copy()]
        else:
            best_combo = [min(MOCK_CATALOG, key=lambda item: item["price"]).copy()]

    slot_order = {"상의": 0, "하의": 1, "아우터": 2, "신발": 3, "악세사리": 4}
    picks = sorted(best_combo, key=lambda item: slot_order[item["slot"]])
    for item in picks:
        item["score"] = max(score_item(item, query), 0)
        item["reason"] = make_reason(item, query)
    return picks


def make_reason(item: dict[str, Any], query: dict[str, Any]) -> str:
    color_hint = ", ".join(set(query["colors"]).intersection(item["colors"])) or item["colors"][0]
    return (
        f"{query['tpo']} 상황의 {query['mood']} 무드에 맞고, "
        f"{color_hint} 계열로 전체 톤을 안정적으로 묶어줍니다."
    )


def money(value: int) -> str:
    if value >= 1_000_000:
        return "상한 없음"
    return f"{value:,}원"


def render_tags(labels: list[str]) -> str:
    return '<div class="tag-row">' + "".join(f'<span class="tag">{label}</span>' for label in labels) + "</div>"


def render_outfit_summary(outfit: list[dict[str, Any]], query: dict[str, Any]) -> str:
    by_slot = {item["slot"]: item for item in outfit}
    total = sum(item["price"] for item in outfit)
    top = by_slot.get("상의", {}).get("name", "")
    bottom = by_slot.get("하의", {}).get("name", "")
    shoes = by_slot.get("신발", {}).get("name", "")
    accessory = by_slot.get("악세사리", {}).get("name")
    outer = by_slot.get("아우터", {}).get("name")
    budget_note = "예산 안에 맞췄습니다." if total <= query["max_price"] else "예산을 초과합니다."
    optional_note = []
    if outer:
        optional_note.append(f"{outer}로 레이어를 더했습니다")
    if accessory:
        optional_note.append(f"{accessory}로 마무리했습니다")
    if not optional_note:
        optional_note.append("예산을 맞추기 위해 핵심 착장 위주로 구성했습니다")
    lines = "".join(
        f'<div class="outfit-line"><b>{item["slot"]}</b>{item["name"]} · {money(item["price"])}</div>'
        for item in outfit
    )
    return f"""
    <div class="outfit-summary">
      <h3>{query['tpo']}에 맞춘 {query['mood']} 코디: {top} + {bottom} + {shoes}</h3>
      <p>
        {", ".join(optional_note)}.
        예상 총액은 <strong>{money(total)}</strong>이고, 선택 예산 상한 <strong>{money(query['max_price'])}</strong> 기준으로 {budget_note}
      </p>
      <div class="outfit-list">{lines}</div>
    </div>
    """


def apply_preset(label: str) -> None:
    if label == "value":
        st.session_state.budget = (0, 50_000)
    elif label == "unlimited":
        st.session_state.budget = (0, 1_000_000)


def main() -> None:
    st.markdown(BRAND_CSS, unsafe_allow_html=True)
    st.markdown(
        """
        <div class="hero">
          <div class="hero-copy">
            <div class="eyebrow">Personal AI Stylist</div>
            <h1>내일 뭐 입지?</h1>
            <p>
              신체 정보, 예산, 말하듯 적은 스타일 요청을 바탕으로 AI가 의미 태그를 분석하고
              바로 쇼핑/DB 필터에 넣을 수 있는 JSON 쿼리와 코디 세트를 제안합니다.
            </p>
          </div>
          <div class="lookbook"></div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if "budget" not in st.session_state:
        st.session_state.budget = (20_000, 150_000)

    left, right = st.columns([0.95, 1.05], gap="large")

    with left:
        st.markdown('<div class="section-title"><span></span>프로필 입력</div>', unsafe_allow_html=True)
        gender = st.radio(
            "성별",
            ["남성", "여성", "성별 무관"],
            horizontal=True,
            help="젠더리스/공용 추천을 위해 성별 무관 옵션을 제공합니다.",
        )

        spec_a, spec_b = st.columns(2)
        with spec_a:
            height = st.number_input("키(cm)", min_value=100, max_value=250, value=172, step=1)
        with spec_b:
            weight = st.number_input("몸무게(kg)", min_value=30, max_value=200, value=65, step=1)

        st.markdown('<div class="section-title"><span></span>예산 설정</div>', unsafe_allow_html=True)
        preset_a, preset_b = st.columns(2)
        with preset_a:
            st.button("가성비 위주(5만 원 이하)", use_container_width=True, on_click=apply_preset, args=("value",))
        with preset_b:
            st.button("예산 상관없음", use_container_width=True, on_click=apply_preset, args=("unlimited",))

        budget = st.slider(
            "구매 예산 범위",
            min_value=0,
            max_value=1_000_000,
            value=st.session_state.budget,
            step=10_000,
            format="%d원",
            key="budget",
        )
        st.caption(f"선택 예산: {money(budget[0])} ~ {money(budget[1])}")

        st.markdown('<div class="section-title"><span></span>원하는 분위기</div>', unsafe_allow_html=True)
        example_prompt = "제주도 바닷가에서 꾸안꾸 느낌으로 입을 린넨 셔츠 코디 추천해줘"
        prompt = st.text_area(
            "자연어 요청",
            value="",
            max_chars=200,
            height=118,
            placeholder=f"예시: {example_prompt}",
            key="style_prompt",
            label_visibility="collapsed",
        )
        st.caption(f"{len(prompt)} / 200자")

        submitted = st.button("AI 코디 생성", type="primary", use_container_width=True)

    valid_prompt = 5 <= len(prompt.strip()) <= 200
    has_prompt = bool(prompt.strip())
    if has_prompt and not valid_prompt:
        st.warning("자연어 요청은 최소 5자, 최대 200자로 입력해 주세요.")

    analysis = analyze_style(prompt if valid_prompt else example_prompt)
    query = build_query(gender, int(height), int(weight), budget, analysis)
    outfit = recommend_outfit(query)

    with right:
        st.markdown('<div class="section-title"><span></span>AI 분석 결과</div>', unsafe_allow_html=True)
        st.markdown(
            f"""
            <div class="metric-strip">
              <div class="metric"><b>TPO</b><strong>{analysis.tpo}</strong></div>
              <div class="metric"><b>Mood</b><strong>{analysis.mood}</strong></div>
              <div class="metric"><b>Season</b><strong>{analysis.season}</strong></div>
              <div class="metric"><b>Budget</b><strong>{money(budget[0])} ~ {money(budget[1])}</strong></div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown(render_tags(["색상: " + c for c in analysis.colors] + ["아이템: " + c for c in analysis.categories]), unsafe_allow_html=True)

        st.markdown('<div class="section-title"><span></span>DB 검색 JSON</div>', unsafe_allow_html=True)
        st.markdown(
            f'<pre class="json-box">{json.dumps(query, ensure_ascii=False, indent=2)}</pre>',
            unsafe_allow_html=True,
        )

    st.markdown('<div class="section-title"><span></span>추천 코디 세트</div>', unsafe_allow_html=True)
    if submitted and not valid_prompt:
        st.info("입력 길이를 조정하면 코디를 생성할 수 있습니다.")
    st.markdown(render_outfit_summary(outfit, query), unsafe_allow_html=True)

    with st.expander("Mock AI 로직 설명"):
        st.write(
            "키워드 룰 기반으로 TPO, Mood, Color, Category, Season을 추출한 뒤 "
            "성별/신체/예산과 결합해 DB 필터용 JSON을 만들고, 카탈로그 점수화를 통해 슬롯별 베스트 아이템을 고릅니다."
        )


if __name__ == "__main__":
    main()
