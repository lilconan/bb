"""진단 1단계: 수집한 작품을 한 형식으로 모으고, 작품마다 원래 태그를 뷰어 선택지 id로 바꿔 색인을 만든다.

입력: data/records, data/adult 의 syosetu·AniList·MangaDex 자료, data/options/mapped.jsonl(태그 → 칸·이름),
      data/options/curated.json(비슷한 이름 묶음), viewer/data.js·options.js(선택지), 아래 EXTRA_MAP(손으로 보강한 대응)
출력: data/index/works.jsonl  작품 한 건당 한 줄
      data/index/meta.json    건수와 연결 비율, 선택지 id 합치기 표, 새 선택지 후보
      data/index/review.md    사람이 눈으로 확인할 표본(대응표 상위 200개, 같은 작품 묶음 표본)
- AO3는 줄거리가 없어서 작품 색인에 넣지 않는다(2단계 통계에서 따로 쓴다).
- 성적 표현, 미성년 관련, 작품 형식(단편, 공모전 이름 등) 태그는 선택지에 잇지 않는다.
- 같은 칸 안에서 이름이 같은 선택지는 첫 번째 id(손으로 채운 기본 선택지 우선)로 합친다.
- AniList 만화와 MangaDex에서 제목이 같은 작품은 연도·원어 국가가 맞을 때만 한 작품(group)으로 묶는다.
실행: python3 scripts/31_build_works_index.py   (외부 호출 없음, 다시 실행하면 전체를 새로 만든다)
"""
import ast
import collections
import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "index"

# 0단계 실측에서 연결되지 않던 흔한 태그를 기존 선택지에 잇는다. (칸, 선택지 이름)
EXTRA_MAP = {
    "異世界転生": [("special", "환생"), ("era", "이세계 판타지")],
    "異世界転移": [("special", "차원이동"), ("era", "이세계 판타지")],
    "パラレルワールド": [("special", "차원이동")],
    "ダンジョン": [("era", "이세계 판타지")],
    "年の差": [("start", "나이 차이가 나는 사이")],
    "年下攻め": [("start", "나이 차이가 나는 사이"), ("bot_nature", "연상의")],
    "年下攻": [("start", "나이 차이가 나는 사이"), ("bot_nature", "연상의")],
    "年下×年上": [("start", "나이 차이가 나는 사이"), ("bot_nature", "연상의")],
    "年上受け": [("start", "나이 차이가 나는 사이"), ("bot_nature", "연상의")],
    "おっさん受け": [("start", "나이 차이가 나는 사이"), ("bot_nature", "연상의")],
    "年上攻め": [("start", "나이 차이가 나는 사이"), ("bot_nature", "연하인")],
    "三角関係": [("obstacle", "둘 사이에 끼어든 제삼자")],
    "love triangle": [("obstacle", "둘 사이에 끼어든 제삼자")],
    "浮気": [("obstacle", "둘 사이에 끼어든 제삼자")],
    "ntr": [("obstacle", "둘 사이에 끼어든 제삼자")],
    "バッドエンド": [("tone", "애절하고 아프게")],
    "psychological": [("tone", "어둡고 위태롭게")],
    "gore": [("tone", "어둡고 피폐하게")],
    "スプラッタ": [("tone", "어둡고 피폐하게")],
    "ハードボイルド": [("tone", "시리어스하고 진지하게")],
    "family life": [("tone", "잔잔한 일상처럼")],
    "cute boys doing cute things": [("tone", "말랑말랑하고 달콤하게")],
    "sports": [("stage", "스포츠 구단")],
    "crime": [("era", "현대 느와르(조직·암흑가)")],
    "mafia": [("era", "현대 느와르(조직·암흑가)"), ("top_role", "마피아 간부")],
    "music": [("era", "밴드물")],
    "video games": [("era", "가상 게임 세계")],
    "現代ファンタジー": [("era", "현대 도시"), ("special", "초능력")],
    "片思い": [("motif", "풋풋한 짝사랑")],
    "片想い": [("motif", "풋풋한 짝사랑")],
    "unrequited love": [("motif", "풋풋한 짝사랑")],
    "delinquents": [("start", "모범적인 사람과 제멋대로인 사람")],
    "奴隷": [("start", "주인과 아랫사람")],
    "セフレ": [("start", "하룻밤을 보내고 모른 척하는 사이")],
    "聖女": [("bot_role", "신관")],
    "coming of age": [("motif", "구원과 성장")],
    "共依存": [("top_attitude", "집착한다"), ("bot_attitude", "집착한다")],
    "敬語攻め": [("top_attitude", "꼬박꼬박 존댓말을 쓴다")],
    "バトル": [("motif", "이능력 배틀")],
    "主人公受け": [("arc_owner", "수")],
    "受け視点": [("arc_owner", "수")],
    "攻め視点": [("arc_owner", "공")],
    "魔法": [("special", "초능력")],
    # 1단계 표본 검토에서 고친 것(자동 대응이 틀렸던 태그)
    "騎士": [("top_role", "기사단장")],
    "友情": [("start", "가까운 친구")],
    "イケメン": [("top_nature", "외모가 뛰어난")],
    "主従": [("start", "주인과 아랫사람")],
    "婚約破棄": [("obstacle", "파혼")],
    "tsundere": [("bot_nature", "새침한")],
    "悪魔": [("special", "인외존재")],
    "demons": [("special", "인외존재")],
    "marriage": [("start", "이미 부부인 사이")],   # 넓은 '결혼' 태그가 계약 결혼에 잘못 이어져 있었다
    "arranged marriage": [("adhesion", "정략혼")],
    "forced marriage": [("adhesion", "정략혼")],
    "fake marriage": [("adhesion", "계약 결혼")],
    "marriage of convenience": [("adhesion", "계약 결혼")],
    "enemies to lovers": [("start", "서로 싫어하는 사이")],
    "enemies": [("start", "서로 싫어하는 사이")],
    "ケンカップル": [("start", "서로 싫어하는 사이"), ("top_attitude", "티격태격 다툰다")],
    "犬猿の仲": [("start", "서로 싫어하는 사이")],
    "rivals to lovers": [("start", "오랜 라이벌 사이")],
    "スクールラブ": [("tone", "풋풋하고 설레게")],   # 학교 배경은 고등학생일 수 있어 시대(대학 캠퍼스)에 잇지 않는다
    # --- 2026-12-19 보강: 자료에 한 번도 나오지 않던 선택지에 맞는 태그를 잇는다 ---
    "医者": [("top_role", "의사")],
    "doctors": [("top_role", "의사")],
    "外科医": [("top_role", "외과 전문의")],
    "研修医": [("bot_role", "병원 수련의")],
    "秘書": [("bot_role", "수행 비서")],
    "secretary": [("bot_role", "수행 비서")],
    "新人": [("bot_role", "신입 사원")],
    "新入社員": [("bot_role", "신입 사원")],
    "整備士": [("bot_role", "정비사")],
    "mechanic": [("bot_role", "정비사")],
    "没落貴族": [("bot_role", "몰락한 가문의 도련님")],
    "人質": [("bot_role", "볼모로 온 왕자")],
    "侍従": [("bot_role", "황제의 시종")],
    "記者": [("top_role", "기자")],
    "journalist": [("top_role", "기자")],
    "配信者": [("top_role", "인터넷 방송인")],
    "vtuber": [("top_role", "인터넷 방송인")],
    "streamer": [("top_role", "인터넷 방송인")],
    "将軍": [("top_role", "젊은 장군")],
    "裏社会": [("era", "현대 느와르(조직·암흑가)"), ("top_role", "조직의 실세")],
    "criminal organization": [("era", "현대 느와르(조직·암흑가)"), ("top_role", "조직의 실세")],
    "gangs": [("era", "현대 느와르(조직·암흑가)"), ("top_role", "조직폭력배")],
    "マフィア": [("era", "현대 느와르(조직·암흑가)"), ("top_role", "마피아 간부")],
    "殺し屋": [("top_role", "암살자"), ("bot_role", "암살자")],
    "探偵": [("top_role", "탐정"), ("bot_role", "탐정"), ("motif", "미스터리 추적")],
    "探偵小説": [("top_role", "탐정"), ("motif", "미스터리 추적")],
    "警察": [("top_role", "경찰관"), ("bot_role", "경찰관")],
    "宇宙人": [("bot_role", "외계인")],
    "芸能界": [("stage", "연예 기획사와 촬영장"), ("top_role", "연예인")],
    "showbiz": [("stage", "연예 기획사와 촬영장"), ("top_role", "연예인")],
    "acting": [("stage", "연예 기획사와 촬영장"), ("bot_role", "배우")],
    "同居": [("adhesion", "한집살이"), ("stage", "한집(동거하게 된 집)")],
    "同棲": [("adhesion", "한집살이"), ("stage", "한집(동거하게 된 집)")],
    "cohabitation": [("adhesion", "한집살이"), ("stage", "한집(동거하게 된 집)")],
    "living together": [("adhesion", "한집살이"), ("stage", "한집(동거하게 된 집)")],
    "racing": [("stage", "레이싱 서킷")],
    "cars": [("stage", "레이싱 서킷")],
    "swimming": [("stage", "수영장과 훈련 센터")],
    "水泳": [("stage", "수영장과 훈련 센터")],
    "gambling": [("stage", "카지노")],
    "カジノ": [("stage", "카지노")],
    "band": [("era", "밴드물"), ("stage", "동아리방과 작업실")],
    "屋敷": [("stage", "명문가의 저택")],
    "研究所": [("stage", "기억을 다루는 연구소")],
    "space": [("era", "근미래 SF"), ("stage", "궤도 정거장")],
    "宇宙": [("era", "근미래 SF"), ("stage", "궤도 정거장")],
    "ゾンビ": [("era", "아포칼립스(붕괴 이후)"), ("stage", "폐허가 된 도심")],
    "zombie": [("era", "아포칼립스(붕괴 이후)"), ("stage", "폐허가 된 도심")],
    "zombies": [("era", "아포칼립스(붕괴 이후)"), ("stage", "폐허가 된 도심")],
    "パンデミック": [("era", "아포칼립스(붕괴 이후)"), ("stage", "봉쇄된 대피소")],
    "pandemic": [("era", "아포칼립스(붕괴 이후)"), ("stage", "봉쇄된 대피소")],
    "survival": [("era", "아포칼립스(붕괴 이후)"), ("top_role", "생존자 무리의 리더")],
    "憑依": [("special", "빙의·영혼 바뀜")],
    "possession": [("special", "빙의·영혼 바뀜")],
    "入れ替わり": [("special", "빙의·영혼 바뀜"), ("special", "몸이 바뀐 사이")],
    "body swap": [("special", "빙의·영혼 바뀜"), ("special", "몸이 바뀐 사이")],
    "time loop": [("special", "같은 하루가 반복된다")],
    "タイムループ": [("special", "같은 하루가 반복된다")],
    "ループ": [("special", "같은 하루가 반복된다")],
    "sentinel/guide": [("special", "가이드버스"), ("adhesion", "오직 서로만 가능한 치료(진정)")],
    "センチネルバース": [("special", "가이드버스"), ("adhesion", "오직 서로만 가능한 치료(진정)")],
    "前世": [("special", "환생")],
    "輪廻転生": [("special", "환생")],
    "魔術": [("special", "초능력")],
    "異能力": [("special", "초능력")],
    "特殊能力": [("special", "초능력")],
    "狐": [("special", "수인")],
    "memory manipulation": [("special", "기억 상실·기억 거래")],
    "age gap": [("start", "나이 차이가 나는 사이")],
    "age difference": [("start", "나이 차이가 나는 사이")],
    "年齢差": [("start", "나이 차이가 나는 사이")],
    "年上受": [("start", "나이 차이가 나는 사이"), ("bot_nature", "연상의")],
    "first meetings": [("start", "초면")],
    "strangers to lovers": [("start", "초면")],
    "rivals": [("start", "오랜 라이벌 사이")],
    "ライバル": [("start", "오랜 라이벌 사이")],
    "love/hate": [("start", "서로 싫어하는 사이")],
    "主従関係": [("start", "주인과 아랫사람")],
    "夫婦": [("start", "이미 부부인 사이")],
    "不良": [("start", "모범적인 사람과 제멋대로인 사람")],
    "身分差": [("obstacle", "넘을 수 없는 신분 차이"), ("start", "신분이 다른 두 사람")],
    "政略結婚": [("adhesion", "정략혼"), ("start", "정략으로 맺어진 사이")],
    "相棒": [("adhesion", "한 조가 된 파트너")],
    "バディ": [("adhesion", "한 조가 된 파트너")],
    "partners": [("adhesion", "한 조가 된 파트너")],
    "護衛": [("adhesion", "경호와 감시")],
    "bodyguard": [("adhesion", "경호와 감시")],
    "bodyguards": [("adhesion", "경호와 감시")],
    "借金": [("adhesion", "갚아야 할 빚")],
    "debt": [("adhesion", "갚아야 할 빚")],
    "forced proximity": [("adhesion", "함께 갇힌 고립 상황")],
    "trapped": [("adhesion", "함께 갇힌 고립 상황")],
    "stuck together": [("adhesion", "함께 갇힌 고립 상황")],
    "義兄弟": [("adhesion", "부모의 재혼으로 한집에 살게 됨")],
    "stepbrothers": [("adhesion", "부모의 재혼으로 한집에 살게 됨")],
    "secret identity": [("twist", "정체 반전"), ("obstacle", "숨기고 있는 정체")],
    "正体": [("twist", "정체 반전"), ("obstacle", "숨기고 있는 정체")],
    "forbidden love": [("obstacle", "세계의 규칙이 금지한 결합")],
    "禁断": [("obstacle", "세계의 규칙이 금지한 결합")],
    "余命": [("obstacle", "시한부 설정")],
    "terminal illness": [("obstacle", "시한부 설정")],
    "betrayal": [("obstacle", "과거의 배신"), ("inner", "배신의 기억")],
    "裏切り": [("obstacle", "과거의 배신"), ("inner", "배신의 기억")],
    "abandonment": [("inner", "버려진 기억")],
    "abandonment issues": [("inner", "버려진 기억")],
    "grief/mourning": [("motif", "과거의 상실"), ("inner", "지키지 못한 사람")],
    "トラウマ": [("top_nature", "상처를 숨기고 사는"), ("bot_nature", "상처가 많아 마음을 닫은")],
    "trauma": [("top_nature", "상처를 숨기고 사는"), ("bot_nature", "상처가 많아 마음을 닫은")],
    "出生の秘密": [("twist", "출생의 비밀")],
    "下剋上": [("twist", "지위 반전")],
    "成り上がり": [("twist", "지위 반전")],
    "time skip": [("twist", "시간 반전")],
    "kidnapping": [("motif", "위기 속 구출")],
    "俺様": [("top_nature", "오만하고 거침없는")],
    "俺様攻め": [("top_nature", "오만하고 거침없는")],
    "ヤンデレ攻め": [("top_nature", "집착하는")],
    "ワンコ攻め": [("top_nature", "대형견처럼 솔직한")],
    "わんこ攻め": [("top_nature", "대형견처럼 솔직한")],
    "ワンコ": [("top_nature", "대형견처럼 솔직한")],
    "ヘタレ攻め": [("top_nature", "서툴고 순진한")],
    "腹黒攻め": [("top_nature", "속을 알 수 없는 계략가인")],
    "紳士": [("top_nature", "다정하고 사려 깊은")],
    "クール受け": [("bot_nature", "무심하고 담담한")],
    "強気受け": [("bot_nature", "당당한"), ("bot_attitude", "지지 않고 맞선다")],
    "襲い受け": [("bot_attitude", "주도권을 쥐려 한다")],
    "流され受け": [("bot_attitude", "마지못해 끌려간다")],
    "teasing": [("top_attitude", "짓궂게 놀린다"), ("bot_attitude", "짓궂게 놀린다")],
    "flirting": [("top_attitude", "놀리며 떠본다"), ("bot_attitude", "장난스럽게 유혹한다")],
    "protective": [("top_attitude", "과보호한다")],
    "overprotective": [("top_attitude", "과보호한다")],
    "protectiveness": [("top_attitude", "과보호한다")],
    "過保護": [("top_attitude", "과보호한다")],
    "possessive": [("top_attitude", "집착한다")],
    "regret": [("top_attitude", "뒤늦게 후회한다"), ("bot_attitude", "뒤늦게 후회한다")],
    "後悔": [("top_attitude", "뒤늦게 후회한다"), ("bot_attitude", "뒤늦게 후회한다")],
    "one-sided attraction": [("motif", "풋풋한 짝사랑"), ("top_attitude", "남몰래 짝사랑한다"), ("bot_attitude", "남몰래 짝사랑한다")],
    "denial of feelings": [("top_attitude", "일부러 밀어낸다"), ("bot_attitude", "예의 바르게 벽을 친다")],
    "manipulation": [("top_attitude", "이용하려고 접근한다"), ("bot_attitude", "속셈을 감추고 접근한다")],
    "emotional manipulation": [("top_attitude", "이용하려고 접근한다")],
    "献身": [("top_attitude", "말없이 헌신한다"), ("bot_attitude", "묵묵히 헌신한다")],
    "past relationship(s)": [("rival", "미련이 남은 전 연인")],
    "元カレ": [("rival", "미련이 남은 전 연인")],
    "exes to lovers": [("start", "헤어졌다 다시 만난 사이")],
    "婚約者": [("rival", "집안이 정해 준 약혼자")],
    "ストーカー": [("rival", "집착하는 추종자")],
    "stalking": [("rival", "집착하는 추종자")],
    "執事": [("bot_role", "집사"), ("ally", "말없이 지켜보는 집사")],
    "blackmail": [("blocker", "약점을 쥔 협박범")],
    "脅迫": [("blocker", "약점을 쥔 협박범")],
}
# 이름이 거의 같은 선택지(손으로 만든 것과 수집 자료에서 뽑은 것)는 하나로 센다. (칸, 이름) → 합칠 대상 이름
ALIAS = {
    ("start", "오랜 라이벌"): "오랜 라이벌 사이",
    ("start", "소꿉친구"): "소꿉친구 사이",
    ("special", "가이드버스(폭주하는 능력자와 진정시키는 가이드)"): "가이드버스",
    ("special", "회귀(한 번 실패한 삶을 다시 산다)"): "회귀",
    ("special", "인외존재(한쪽이 사람이 아니다)"): "인외존재",
    ("special", "기억 상실·기억 거래"): "기억 상실",
    ("top_attitude", "과하게 보호한다"): "과보호한다",
    ("top_attitude", "뒤늦게 후회하며 매달린다"): "뒤늦게 후회한다",
    ("top_attitude", "티 내지 못하고 짝사랑한다"): "남몰래 짝사랑한다",
    ("top_attitude", "거침없이 직진한다"): "숨김없이 직진한다",
    ("bot_nature", "자존심 강한"): "자존심 강하고 도도한",
    ("bot_nature", "외유내강의"): "겉은 유해도 속이 단단한",
    ("obstacle", "집안의 반대와 정해진 혼처"): "집안의 반대",
    ("obstacle", "풀리지 않은 오해"): "풀리지 않는 오해",
    ("tone", "달달하고 포근하게"): "말랑말랑하고 달콤하게",
    ("tone", "아슬아슬한 긴장감으로"): "아슬아슬하고 긴장감 있게",
    ("adhesion", "2인 1조 임무"): "한 조가 된 파트너",
}
# 공·수 표시가 없는 신분·성격·태도 태그는 반대쪽의 같은 이름 선택지에도 잇는다(예: 勇者 → 공의 용사, 수의 용사)
SIDE_MARK = re.compile("攻|受|\\bseme\\b|\\buke\\b|\\btop\\b|\\bbottom\\b", re.IGNORECASE)   # 영어는 낱말 단위로만 본다(Duke의 uke 등을 잘못 잡지 않게)
# EXTRA_MAP에 있는 태그는 자동 대응(mapped.jsonl)을 쓰지 않고 이 표만 쓴다.
# 잇지 않는 태그(성적 표현, 미성년 관련, 작품 형식, 너무 넓은 장르). 대응표에 있어도 건너뛴다.
NO_MAP = {t.lower() for t in """ボーイズラブ|ＢＬ|BL|R15|R18|R-18|Boys' Love|Romance|Drama|恋愛|冒険|ガールズラブ|残酷な描写あり|男主人公|女主人公|Male Protagonist
Primarily Male Cast|Primarily Adult Cast|Primarily Teen Cast|Full Color|Long Strip|Web Comic|Oneshot|Doujinshi|Anthology|Adaptation|Shoujo|Foreign
短編|二次創作|創作BL|私小説|番外編|オリジナル|AI直接使用|ご都合主義|腐女子|ゲイ|同性愛|ホモ|メンズラブ|ブロマンス|Bisexual|LGBTQ+ Themes
学園|学校|学生|学校/学園|School|School Life|高校生|少年|変態|異種姦|Hentai|Nudity|Fellatio|Rape|レイプ|強姦|強姦/レイプ|無理矢理|無理やり|凌辱|輪姦|近親相姦|Incest|Inseki|兄弟|双子
調教|監禁|拘束|媚薬|触手|中出し|Nakadashi|らぶえっち|エロ|アホエロ|淫語|濁点喘ぎ|♡喘ぎ|結腸責め|乳首責め|んほぉ系|潮吹き|快楽堕ち|メス堕ち|連続絶頂
アナル|フェラ|自慰|玩具|小スカ|3P|複数|Threesome|Handjob|Masturbation|Bondage|Sex Toys|Fingering|Virginity|Prostitution|SM|鬼畜|Sexual Violence""".replace("\n", "|").split("|")}
# 맞는 선택지가 없어 새 선택지로 둘지 사용자가 정할 태그
NEW_CANDIDATES = ["ハッピーエンド", "ハピエン", "体格差", "Crossdressing", "女装", "男の娘", "TS", "性転換", "女体化", "TSF",
                  "Gender Bending", "男性妊娠", "妊娠", "主人公最強", "悪役令嬢", "逆ハーレム", "総受け", "リバ", "天災", "怪獣", "Otaku Culture"]


def lit(v):
    try:
        return ast.literal_eval(v) if isinstance(v, str) and v[:1] in "[{" else v
    except (ValueError, SyntaxError, TypeError, MemoryError, RecursionError):
        return v


def norm_label(t):
    return re.sub("[\\s·,()（）]", "", t)


def norm_title(t):
    return re.sub(r"[\W_]+", "", unicodedata.normalize("NFKC", str(t)).lower())


def load_options():
    """뷰어의 선택지를 칸별로 읽는다. id는 '칸:선택지id'로 만든다. 같은 id를 여러 칸에서 쓰는 선택지가 있어서
    (예: guide = 특수 설정 '가이드버스'이자 수 역할 '등급 미상의 가이드') 칸을 붙여야 서로 섞이지 않는다(2026-12-19 QA)."""
    js = """global.window={};require(process.argv[1]+"/viewer/data.js");require(process.argv[1]+"/viewer/options.js");
const D=window.DATA,E=window.EXTRA,o={};for(const s of D.slots){o[s.id]=(s.options||[]).map(x=>({id:s.id+":"+x.id,label:x.label,hand:1})).concat((E[s.id]||[]).map(x=>({id:s.id+":"+x.id,label:x.label})));}
for(const k in E)if(!o[k])o[k]=E[k].map(x=>({id:k+":"+x.id,label:x.label}));process.stdout.write(JSON.stringify(o));"""
    out = subprocess.run(["node", "-e", js, str(ROOT)], capture_output=True, check=True)
    return json.loads(out.stdout.decode("utf-8"))


def build_tag_map(opts):
    # 24번 스크립트의 이름 고치기와 칸 이름 표를 그대로 쓴다(정의 부분만 읽는다)
    with open(ROOT / "scripts" / "24_build_viewer_options.py", encoding="utf-8") as fh:
        src = fh.read()
    head = src.split("\nout = {}")[0].replace('with open(ROOT / "data" / "options" / "curated.json", encoding="utf-8") as fh:\n    cur = json.load(fh)\n', "")
    ns = {"__file__": str(ROOT / "scripts" / "24_build_viewer_options.py")}
    exec(head, ns)  # noqa: S102 — 프로젝트 안의 24번 스크립트 정의부만 읽어 쓴다
    rename, slot_map = ns["RENAME"], ns["SLOT_MAP"]

    canon, lab2id = {}, {}   # 같은 칸에서 이름이 같은 선택지는 첫 id로 합친다
    for slot, arr in opts.items():
        for o in arr:
            k = (slot, norm_label(o["label"]))
            if k not in lab2id:
                lab2id[k] = o["id"]
            canon[o["id"]] = lab2id[k]

    for (slot, lab), tgt in ALIAS.items():
        a, b = lab2id.get((slot, norm_label(lab))), lab2id.get((slot, norm_label(tgt)))
        if not a or not b:
            sys.exit(f"ALIAS의 선택지를 찾지 못했습니다: {lab} / {tgt}")
        for k in list(canon):
            if canon[k] == a:
                canon[k] = b

    def find(slot, label, fuzzy=True):
        nl = norm_label(label)
        if (slot, nl) in lab2id:
            return lab2id[(slot, nl)]
        if fuzzy and len(nl) >= 2:
            hits = {lab2id[(s, l)] for (s, l) in lab2id if s == slot and (nl in l or l in nl)}
            if len(hits) == 1:
                return hits.pop()
        return None

    with open(ROOT / "data" / "options" / "curated.json", encoding="utf-8") as fh:
        cur = json.load(fh)
    member = {}
    for key, items in cur.items():
        for x in items:
            for m in x.get("members", []) + [x["label"]]:
                member[(key, m)] = x["label"]

    tag2ids = collections.defaultdict(set)
    with open(ROOT / "data" / "options" / "mapped.jsonl", encoding="utf-8") as fh:
        for line in fh:
            m = json.loads(line)
            raw = m["raw"].strip().lower()
            if m["slot"] == "skip" or not m["label"] or raw in NO_MAP:
                continue
            if m["slot"] in ("nature", "attitude", "role"):
                keys = [m["slot"] + "_" + w for w in (["top", "bottom"] if not m["who"] else ["top" if m["who"] == "top" else "bottom"])]
            else:
                keys = [m["slot"]]
            for key in keys:
                vslot = slot_map.get(key, key)
                lab = member.get((key, m["label"]), m["label"])
                for cand in (rename.get(lab, lab), lab, m["label"], rename.get(m["label"], m["label"])):
                    oid = find(vslot, cand)
                    if oid:
                        tag2ids[raw].add(oid)
                        break
    side_of = {}
    for slot, arr in opts.items():
        for o in arr:
            side_of[o["id"]] = (slot, o["label"])
    for raw, ids in list(tag2ids.items()):
        if SIDE_MARK.search(raw):
            continue
        for i in list(ids):
            slot, label = side_of.get(i, ("", ""))
            m = re.match(r"^(top|bot)_(role|nature|attitude)$", slot)
            if m:
                other = find(("bot_" if m.group(1) == "top" else "top_") + m.group(2), label, fuzzy=False)
                if other:
                    ids.add(other)
    missing = []
    for raw in EXTRA_MAP:
        tag2ids.pop(raw.lower(), None)
    for raw, pairs in EXTRA_MAP.items():
        for slot, label in pairs:
            oid = find(slot, label, fuzzy=False)
            if oid:
                tag2ids[raw.lower()].add(oid)
            else:
                missing.append((raw, slot, label))
    if missing:
        sys.exit(f"EXTRA_MAP의 선택지를 찾지 못했습니다: {missing!r}")
    return tag2ids, canon


def iter_source(name, path):
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            r = json.loads(line)
            if name.startswith("syosetu"):
                tags = [t for t in (lit(r.get("keywords")) or []) if isinstance(t, str)]
                title = r.get("title") or ""
                year = (r.get("general_firstup") or "")[:4]
                pop = {"fav": int(r.get("fav_novel_cnt") or 0), "votes": int(r.get("all_hyoka_cnt") or 0), "point": int(r.get("global_point") or 0)}
                lang, country, kind = "ja", "JP", "novel"
            elif name == "anilist":
                tags = list(lit(r.get("genres")) or []) + [t["name"] for t in (lit(r.get("tags")) or []) if isinstance(t, dict) and not t.get("spoiler")]
                tt = lit(r.get("title")) or {}
                title = (tt.get("native") or tt.get("romaji") or tt.get("english") or "") if isinstance(tt, dict) else str(tt)
                year = str(r.get("start_year") or "")
                pop = {"popularity": int(r.get("popularity") or 0), "favourites": int(r.get("favourites") or 0),
                       "score": int(r.get("average_score")) if str(r.get("average_score") or "").isdigit() else None}
                country = r.get("country_of_origin") or ""
                lang, kind = {"JP": "ja", "KR": "ko", "CN": "zh", "TW": "zh"}.get(country, ""), (r.get("type") or "").lower()
            else:  # mangadex
                tags = list(lit(r.get("tags")) or [])
                tt = lit(r.get("title")) or {}
                title = (list(tt.values()) or [""])[0] if isinstance(tt, dict) else str(tt)
                year = str(r.get("year") or "")
                pop = {}
                lang = r.get("original_language") or ""
                country, kind = {"ja": "JP", "ko": "KR", "zh": "CN", "zh-hk": "CN"}.get(lang, ""), "manga"
            year = year if re.match(r"^\d{4}$", year) else ""
            gl = name.startswith("syosetu") and any(t in ("ガールズラブ", "GL", "百合") for t in tags)
            blr = r.get("bl_tag_rank") if name == "anilist" else None
            yield r, {"gl": gl, "bl_rank": int(blr) if str(blr or "").isdigit() else None, "source": name, "sid": r["source_id"], "adult": str(r.get("adult")) == "True", "lang": lang, "country": country, "kind": kind,
                          "title": title, "year": int(year) if year else None, "url": r.get("url"), "tags": tags, "pop": pop}


def titles_of(name, r):
    if name == "anilist":
        tt = lit(r.get("title")) or {}
        return [x for x in (tt.values() if isinstance(tt, dict) else [tt]) if x]
    out = list((lit(r.get("title")) or {}).values())
    for d in lit(r.get("alt_titles")) or []:
        if isinstance(d, dict):
            out += list(d.values())
    return [x for x in out if x]


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    opts = load_options()
    tag2ids, canon = build_tag_map(opts)
    label_of = {o["id"]: (s, o["label"]) for s, arr in opts.items() for o in arr}
    files = [("syosetu", "records/syosetu.jsonl"), ("syosetu_r18", "adult/syosetu_r18.jsonl"), ("anilist", "records/anilist.jsonl"),
             ("anilist", "adult/anilist.jsonl"), ("mangadex", "records/mangadex.jsonl"), ("mangadex", "adult/mangadex.jsonl")]
    works, raws = [], {}
    tag_hits = collections.Counter()
    for name, rel in files:
        for r, w in iter_source(name, ROOT / "data" / rel):
            ids = set()
            for t in w["tags"]:
                hit = tag2ids.get(str(t).strip().lower())
                if hit:
                    ids |= {canon.get(i, i) for i in hit}
                    tag_hits[(name.split("_")[0], str(t))] += 1
            w["opts"] = sorted(ids)
            w["id"] = "{}:{}".format(name, w["sid"])
            if name in ("anilist", "mangadex"):
                raws[w["id"]] = titles_of(name, r)
            works.append(w)

    # 같은 작품 묶기: AniList 만화 ↔ MangaDex, 제목이 같고 연도 차이 2년 이하, 원어 국가 같음, 짧은 흔한 제목은 연도가 있어야 함
    by_id = {w["id"]: w for w in works}
    idx = collections.defaultdict(set)
    for w in works:
        if w["source"] == "anilist" and w["kind"] == "manga":
            for t in raws[w["id"]]:
                n = norm_title(t)
                if len(n) >= 2:
                    idx[n].add(w["id"])
    groups, rejected = [], collections.Counter()
    for w in works:
        if w["source"] != "mangadex":
            continue
        cands, hits, first = {}, collections.defaultdict(set), {}
        for pos, t in enumerate(raws[w["id"]]):
            n = norm_title(t)
            for a in idx.get(n, ()):
                cands[a] = min(cands.get(a, 99), len(n))
                hits[a].add(n)
                first.setdefault(a, pos)   # MangaDex 제목 목록에서 처음 맞은 자리(자기 제목이 앞에, 실린 단편집 제목이 뒤에 온다)
        best = None
        # 후보 순서를 늘 같게 정한다(예전에는 연도 차이만 보아서, 같은 차이인 후보끼리는 실행할 때마다 순서가 바뀌었다).
        # 연도 차이가 작은 것 → 대표 제목끼리 맞는 것 → MangaDex 제목 목록의 앞쪽 이름과 맞는 것 → 겹치는 제목(원제, 로마자, 영어 등)이 더 많은 것
        # → AniList 인기가 높은 것 → id 순서.
        # MangaDex의 다른 이름 목록에는 같은 작가의 다른 작품이나 그 작품이 실린 단편집 제목이 섞여 있기도 해서,
        # 다른 이름 하나만 맞은 후보보다 대표 제목이 맞거나 여러 제목이 맞은 후보가 같은 작품일 가능성이 높다
        my_titles, my_main = {norm_title(t) for t in raws[w["id"]]}, norm_title(w["title"])
        def rank(kv, wy=w["year"] or 0, hits=hits, first=first, main=my_main, mine=my_titles):
            aw = by_id[kv[0]]
            theirs = {norm_title(t) for t in raws[kv[0]]}
            primary = (main in theirs) + (norm_title(aw["title"]) in mine)
            return (abs((aw["year"] or 0) - wy), -primary, first[kv[0]], -len(hits[kv[0]]), -((aw.get("pop") or {}).get("popularity") or 0), kv[0])
        for a, ln in sorted(cands.items(), key=rank):
            aw = by_id[a]
            if aw["country"] and w["country"] and aw["country"] != w["country"]:
                rejected["원어 국가 다름"] += 1
                continue
            if aw["year"] and w["year"] and abs(aw["year"] - w["year"]) > 2:
                rejected["연도 3년 이상 차이"] += 1
                continue
            if ln <= 4 and not (aw["year"] and w["year"]):
                rejected["짧은 제목에 연도 없음"] += 1
                continue
            best = a
            break
        if best:
            w["group"] = by_id[best]["group"] = by_id[best].get("group") or best
            groups.append((w["id"], best))
    for w in works:
        w.setdefault("group", w["id"])

    with open(OUT / "works.jsonl", "w", encoding="utf-8") as f:
        for w in works:
            w.pop("tags", None)
            f.write(json.dumps(w, ensure_ascii=False) + "\n")

    # 통계와 표본
    stat = collections.OrderedDict()
    for w in works:
        k = w["source"] + ("(성인)" if w["adult"] and w["source"] != "syosetu_r18" else "")
        s = stat.setdefault(k, {"works": 0, "ge1": 0, "ge3": 0, "n": []})
        s["works"] += 1
        s["ge1"] += len(w["opts"]) >= 1
        s["ge3"] += len(w["opts"]) >= 3
        s["n"].append(len(w["opts"]))
    summary = {}
    for k, s in stat.items():
        n = sorted(s["n"])
        summary[k] = {"works": s["works"], "opts_median": n[len(n) // 2], "ge1_pct": round(s["ge1"] / s["works"] * 100, 1), "ge3_pct": round(s["ge3"] / s["works"] * 100, 1)}
    n_groups = len({w["group"] for w in works})
    meta = {"works": len(works), "distinct_works": n_groups, "grouped_pairs": len(groups), "group_rejected": dict(rejected), "by_source": summary,
            "options_total": len(label_of), "options_after_merge": len(set(canon.values())), "tags_mapped": len(tag2ids),
            "new_candidates": NEW_CANDIDATES, "canon": {k: v for k, v in canon.items() if k != v}}
    with open(OUT / "meta.json", "w", encoding="utf-8") as fh:
        json.dump(meta, fh, ensure_ascii=False, indent=1)

    lines = ["# 1단계 확인 표본", "", "`scripts/31_build_works_index.py`가 만든 색인을 사람이 확인하기 위한 표본입니다. 이상한 줄에 표시해 주세요.", "",
             "## 1. 태그 → 선택지 대응 상위 200개(작품 수 순)", "", "| 순위 | 자료 | 원래 태그 | 작품 수 | 연결된 선택지 |", "|---|---|---|---|---|"]
    for i, ((src, t), c) in enumerate(tag_hits.most_common(200), 1):
        labs = sorted({"{}: {}".format(*label_of[canon.get(x, x)]) for x in tag2ids[t.strip().lower()]})
        lines.append("| {:d} | {} | {} | {:d} | {} |".format(int(i), src, t.replace("|", "/"), int(c), ", ".join(labs)))
    import random
    random.seed(11)
    lines += ["", "## 2. 같은 작품으로 묶은 MangaDex ↔ AniList 표본 50쌍", "", "| 번호 | MangaDex | AniList | 연도 | 원어 |", "|---|---|---|---|---|"]
    for i, (m, a) in enumerate(random.sample(groups, min(50, len(groups))), 1):
        mw, aw = by_id[m], by_id[a]
        lines.append("| {:d} | {} | {} | {} / {} | {} / {} |".format(int(i), mw["title"][:40].replace("|", "/"), aw["title"][:40].replace("|", "/"), mw["year"], aw["year"], mw["country"], aw["country"]))
    lines += ["", "## 3. 맞는 선택지가 없어 새로 둘지 정할 태그", ""] + [f"- {t}" for t in NEW_CANDIDATES]
    with open(OUT / "review.md", "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print(json.dumps({k: v for k, v in meta.items() if k not in ("canon", "new_candidates")}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
