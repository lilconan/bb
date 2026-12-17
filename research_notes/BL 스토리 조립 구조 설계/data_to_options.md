# 수집 자료에서 조립 칸의 선택지를 뽑아내는 방법 (로컬 자료 분석, 기준 시점 2026-12-17)

읽는 법
- 이 노트의 수치는 대부분 로컬 파일을 직접 읽어 집계한 것이다. 출처 링크가 파일 경로이면 "그 파일을 직접 집계한 결과"라는 뜻이다. 집계 스크립트와 중간 결과는 스크래치패드 폴더 `/private/tmp/claude-501/-Users-conanconan-BL/e912207b-285b-49fe-bbbe-0f7056b479a3/scratchpad/`에 있다(`peek.py`, `agg1.py`~`agg4.py`, `ao3.py`, `ao3b.py`, `cls.py`, 결과 `ao3_top300.json`, `ao3_cooc.json`, `kw_syosetu.jsonl.json`, `kw_syosetu_r18.jsonl.json`). 이 폴더는 재부팅이나 정리로 지워질 수 있으니, 다시 쓸 스크립트는 `scripts/`로 옮겨야 한다.
- 프로젝트 파일은 읽기만 했고 수정하지 않았다. `.env`는 열지 않았고 API는 호출하지 않았다.
- 성인 등급(`data/adult/`) 자료는 항목 구성과 태그 집계만 확인했다. 성행위 묘사 태그는 이름을 옮기지 않고 "성적 내용 태그"로 묶어 적었다.
- 조립 칸 이름: 세계관, 공 캐릭터, 수 캐릭터, 주변 인물, 관계·트로프, 장애물, 줄거리 전개, 반전, 결말, 훅, 제목 패턴.

---

## 1. 각 JSONL 파일에는 어떤 항목이 있고, 조립 칸에 쓸 수 있는 항목은 무엇인가

### Takeaway
14개 파일 가운데 "칸에 바로 꽂히는 구조화된 값"을 가진 것은 `youtube_story`(칸 전부), `anilist`(분류가 붙은 태그), `syosetu`·`syosetu_r18`(공·수 유형 키워드), `ao3_meta`(AU·관계·결말 태그), `mangadex`(73종 고정 태그)이다. `wikipedia`, `reddit_arctic`, 캐릭터 카드, `webnovelbench`는 값이 긴 글 안에 있어 LLM 추출을 거쳐야 칸에 들어간다.

### Cited Findings

파일별 줄 수(2026-12-17 12시 기준, `wc -l`)
- 일반: anilist 12,129 / ao3_meta 2,807,482 / jaicards_bl 364 / jaicards_male 8,542 / mangadex 7,612 / reddit_arctic 39,380 / syosetu 23,848 / webnovelbench 4,334 / wikipedia 953 / youtube_story 15 / youtube_videos 2,379 — [data/records](/Users/conanconan/BL/data/records)
- 성인: anilist 8,801 / ao3_meta 1,377,791 / hf_chub_bl 37 / hf_chub_male 1,319 / jaicards_bl 5,712 / jaicards_male 83,450 / mangadex 5,975 / reddit_arctic 620 / syosetu_r18 32,302 / youtube_videos 6 — [data/adult](/Users/conanconan/BL/data/adult)
- README의 표는 `jaicards_bl / hf_chub_bl` 성인 5,749건, `jaicards_male / hf_chub_male` 성인 84,769건으로 합쳐 적었다. 실제 파일은 jaicards_bl 5,712 + hf_chub_bl 37, jaicards_male 83,450 + hf_chub_male 1,319로 나뉜다. `hf_chub_*`는 성인 폴더에만 있다 — [README](/Users/conanconan/BL/data/README.md)

**syosetu (일반 23,848건)** — [syosetu.jsonl](/Users/conanconan/BL/data/records/syosetu.jsonl)
- 항목: `source_id, url, title, story(줄거리 소개글), keywords(목록), biggenre_name, genre_name, status, novel_type, general_all_no(회차 수), length(글자 수), kaiwaritu(대화 비율), istensei, istenni, isbl, isgl, iszankoku, isr15, global_point, daily~yearly_point, all_point, all_hyoka_cnt, fav_novel_cnt, impression_cnt, review_cnt, general_firstup, general_lastup` 등 44개.
- 표본 1: 제목 「アリスな世界！」, keywords `["ボーイズラブ"]`, genre `ノンジャンル`, story 149자, global_point 52.
- 표본 2: 제목 「季節外れの雛罌粟」, keywords `["ボーイズラブ","夢","ハッピーエンド","大学生","現代(モダン)"]`, genre `現実世界〔恋愛〕`, status `short`.
- 작품당 키워드 평균 9.0개, 키워드가 없는 작품 0건. 서로 다른 키워드 21,233종(5회 이상 1,873종, 20회 이상 606종, 100회 이상 178종).
- 큰 장르 분포: 恋愛 9,343 / ファンタジー 5,063 / ノンジャンル 3,816 / 文芸 3,729 / その他 1,302 / SF 595. 상태: 연재 중단(stalled) 11,033 / 단편 6,985 / 완결 5,012 / 연재 중 818.
- 인기 지표 `global_point`: 중앙값 8, 상위 10% 경계 146, 최댓값 252,208.
- 칸 대응: 세계관 ← `keywords`(現代, 西洋, 和風, 中世, 異世界転生 등)와 `genre_name`, `istensei`·`istenni` / 공·수 ← `keywords` 가운데 `~攻め`, `~受け`, `A×B` 꼴 / 관계·트로프 ← `keywords`(年の差, 身分差, 幼馴染) / 결말 ← `keywords`(ハッピーエンド 2,822, バッドエンド 409, 悲恋 1,416) / 전제 문장 ← `story` / 근거 ← `global_point`, `fav_novel_cnt`, `url`.

**syosetu_r18 (성인 32,302건)** — [syosetu_r18.jsonl](/Users/conanconan/BL/data/adult/syosetu_r18.jsonl)
- 항목은 일반과 같되 `biggenre`, `genre`, `isr15`가 없고 `nocgenre`, `nocgenre_name`이 있다(`nocgenre_name`은 전부 비어 있었다).
- 작품당 키워드 평균 8.1개, 키워드 없는 작품 32건. 서로 다른 키워드 32,815종(5회 이상 3,137종, 20회 이상 978종, 100회 이상 267종).
- 상태: 완결 12,500 / 단편 11,550 / 연재 중단 7,540 / 연재 중 712. `global_point` 중앙값 342, 상위 10% 경계 6,627, 최댓값 145,879. 일반 파일보다 완결 비율과 점수가 훨씬 높다.
- 칸 대응은 일반과 같고, 공·수 유형 키워드가 훨씬 풍부하다(3번 질문 참조).

**mangadex (일반 7,612 / 성인 5,975)** — [mangadex.jsonl](/Users/conanconan/BL/data/records/mangadex.jsonl)
- 항목: `source_id, url, age_rating, title{언어:제목}, alt_titles[], description{언어:글}, original_language, status, year, publication_demographic, tags[]`.
- 표본 1: 「Patalliro!」, tags `Action, Comedy, Boys' Love, Crime, Adventure, Military, Police, Slice of Life, Supernatural, Mystery`, 1979년, 원어 ja.
- 표본 2: 「Spiritual Police」, tags `Boys' Love, Drama, Mystery`.
- 태그는 사이트가 정한 고정 목록이며 일반 파일에 73종, 성인 파일에 72종만 나온다. 줄거리 글은 일반 7,209건(영어 7,105), 성인 5,432건(영어 5,287)에 있다. 원어는 일반 ja 5,811 / zh 914 / ko 673, 성인 ja 4,418 / ko 1,426.
- 인기 지표가 없다(조회수·평점 항목 없음).
- 칸 대응: 세계관 ← `tags`(School Life, Office Workers, Historical, Fantasy, Supernatural, Mafia, Wuxia, Isekai 등) / 전제 문장 ← `description.en` / 공·수·관계는 태그에 없다.

**anilist (일반 12,129 / 성인 8,801)** — [anilist.jsonl](/Users/conanconan/BL/data/records/anilist.jsonl)
- 항목: `source_id, url, title{romaji, english, native}, type, format, country_of_origin, start_year, status, description, genres[], tags[{name, rank, spoiler, category}], bl_tag_rank, popularity, average_score, favourites`.
- 표본 1: 「蒼穹のファフナー」(ANIME/TV), tags에 `Post-Apocalyptic(Setting-Universe, rank 83)`, `Tragedy(Theme-Drama, spoiler true)` 등, `bl_tag_rank` 40, popularity 14,470.
- 표본 2: 「機動戦士ガンダム 逆襲のシャア」(ANIME/MOVIE), `bl_tag_rank` 20.
- 두 표본 모두 BL 전용 작품이 아니다. `bl_tag_rank`(BL 태그의 동의 비율)가 낮은 작품이 섞여 있다.
- 유형: 일반은 MANGA 10,672 / ONE_SHOT 862 / NOVEL 224 / 애니메이션 368. 국가: 일반 JP 10,164 / CN 1,156 / KR 781, 성인 JP 5,723 / KR 3,056. 줄거리 글이 없는 기록이 일반 2,055건, 성인 1,392건.
- 태그마다 `category`(예: `Setting-Scene`, `Setting-Universe`, `Setting-Time`, `Cast-Traits`, `Cast-Main Cast`, `Theme-Romance`, `Theme-Drama`, `Theme-Other-Organisations`)와 `rank`(0~100), `spoiler` 표시가 있다. rank 50 이상만 세면 일반 356종, 성인 293종이다.
- 칸 대응: 세계관 ← `Setting-*`, `Theme-Fantasy`, `Theme-Sci-Fi`, `Theme-Other-Organisations` / 캐릭터 속성 ← `Cast-Traits` / 관계·트로프 ← `Theme-Romance` / 장애물·줄거리 사건 ← `Theme-Drama`(Tragedy, Revenge, Bullying, Fake Relationship 등) / 반전 후보 ← `spoiler: true`인 태그 / 근거 ← `popularity`, `average_score`, `favourites`, `url`.

**wikipedia (953건)** — [wikipedia.jsonl](/Users/conanconan/BL/data/records/wikipedia.jsonl)
- 항목: `source_id, url, title, lang, license, revision_id, wikidata_id, categories[], kinds[], has_plot, has_characters, plot_headings[], character_headings[], section_headings[], intro, plot, characters, text, text_chars`.
- 표본 1: 「Royal Blood & Mafia Knight」(영어, drama) — intro에 "AI-generated boys' love short-form web series"라고 적힌 작품이며, plot 2,596자, characters 2,279자.
- 표본 2: 「Addicted (web series)」(영어, drama) — plot 902자, characters 비어 있음.
- 종류: manga 351 / manga_anime 294 / drama 274 / novel 95 / film 10. 언어: en 557 / ja 267 / zh 97 / ko 32. 줄거리 있음 686건, 등장인물 있음 719건. 줄거리 글 길이 중앙값 454자.
- 칸 대응: 줄거리 전개·반전·결말 ← `plot`(LLM 추출 필요) / 공·수·주변 인물 ← `characters`(LLM 추출 필요). 인기 지표는 없다. 라이선스는 CC BY-SA 4.0으로 기록되어 있다.

**reddit_arctic (일반 39,380 / 성인 620)** — [reddit_arctic.jsonl](/Users/conanconan/BL/data/records/reddit_arctic.jsonl)
- 항목: `source_id, url, subreddit, title, selftext, flair, created_utc, created_at, score, num_comments, lang`. 댓글 본문은 없다.
- 표본 1: r/MM_RomanceBooks, 제목 "Toxic Unethical Relationship w/ Manipulation & Vulnerable MC", flair `Book Request`, score 41, 댓글 50.
- 표본 2: r/MM_RomanceBooks, 제목 "Need recs without too much fluff but also not pitch black", flair `Book Request`.
- 게시판: MM_RomanceBooks 14,819 / DanmeiNovels 13,825 / ThaiBL 6,869 / boyslove 3,861 / BLDrama 6. 많이 쓰인 flair: MM_RomanceBooks의 Book Request 7,441, DanmeiNovels의 Recommendations 4,652. 본문 길이 중앙값 519자.
- 제목에 특정 표현이 들어간 글 수(단순 문자열 검색): fantasy 282, omegaverse 249, transmigrat- 227, historical 216, boss 204, enemies to lovers 175, mpreg 140, sports 131, mafia 125, possessive 123, hockey 114, revenge 111, friends to lovers 97, slow burn 96, age gap 96, second chance 74, rebirth 72, arranged marriage 68.
- 칸 대응: 직접 대응하는 항목은 없다. `Book Request`·`Recommendations` 글의 제목은 "독자가 원하는 조합"을 문장으로 적은 것이어서 관계·트로프 칸과 장애물 칸의 수요 근거(`score`, `num_comments`)로 쓸 수 있다.

**ao3_meta (일반 2,807,482 / 성인 1,377,791)** — [ao3_meta.jsonl](/Users/conanconan/BL/data/records/ao3_meta.jsonl)
- 항목: `source_id, url, dataset, age_rating, rpf, title, category[], fandoms[], relationships[], characters[], additional_tags[], warnings[], lang, published, completed, chapters, words`. 요약문과 조회수·추천 수(kudos, hits)는 없다.
- 표본 1: id 16, 제목 없음, 태그 없음, `rpf: true`(실존 인물 팬픽 표시), 2008년.
- 표본 2: id 169, 「The First Day」, fandom `due South`, additional_tags `["Flash Fic","Ficlet"]`, 730단어.
- 칸 대응은 2번 질문에 적었다. 인기 지표가 없으므로 근거는 "이 태그가 붙은 작품 수"뿐이다.

**jaicards_bl (일반 364 / 성인 5,712), jaicards_male (일반 8,542 / 성인 83,450)** — [jaicards_bl.jsonl](/Users/conanconan/BL/data/records/jaicards_bl.jsonl)
- 항목: `source_id, url(데이터셋 주소로 모두 같음), dataset, bl_marker, name, tags[], description, personality, scenario, first_mes, mes_example, alternate_greetings[], creator_notes, created_at, chat_count, message_count`.
- 표본 1: 「Travis Phelps」, tags `Submissive, Male, Fictional, Game`, description 1,491자, scenario 338자, chat_count 162(기존 게임 캐릭터).
- 표본 2: 「Reo Mikage」, tags `Male, Fictional, Anime`, description 3,572자(기존 애니메이션 캐릭터).
- `personality`는 네 파일 모두 전부 비어 있다. 글 길이 중앙값: 일반 BL description 661자·scenario 94자, 성인 BL description 1,667자·scenario 139자.
- 태그는 사이트 고정 목록(37~45종)이며 상위는 Male, Fictional, Dominant, OC, Submissive, Game, MLM, Non-human, Anime, Scenario, Villain, Hero, Royalty, Historical, Vampire 등이다. 직업·성격 태그는 없다.
- `bl_marker`: 일반 BL은 text 323 / tag 41, 성인 BL은 text 4,811 / tag 901. 대부분 "본문에 남남 표현이 있다"는 이유로 BL로 분류된 것이다.
- `OC`(창작 캐릭터) 태그는 일반 BL 114건, 성인 BL 1,995건, 일반 male 1,762건뿐이다. 나머지는 기존 작품의 캐릭터가 많다.
- 칸 대응: 공·수 캐릭터(직업, 성격, 겉모습, 속마음) ← `description`(LLM 추출 필요) / 관계의 시작 상태·장애물 ← `scenario` / 훅 ← `first_mes`의 첫 문장 / 근거 ← `chat_count`, `message_count`. 카드별 주소가 없어 출처 링크는 데이터셋 주소와 `source_id`로만 남길 수 있다.

**hf_chub_bl (성인 37), hf_chub_male (성인 1,319)** — [hf_chub_bl.jsonl](/Users/conanconan/BL/data/adult/hf_chub_bl.jsonl)
- 항목은 jaicards와 같고 `tagline`, `star_count`, `token_count`가 더 있다. `message_count`는 없다.
- 태그가 자유 입력이다(37건에 164종, 1,319건에 1,198종). 상위: Male, OC, Malepov, Human, Dominant, Drama, Fantasy, Romance, Muscular, tsundere, kemonomimi 등.
- 건수가 적어 보조 자료로만 쓸 만하다.

**webnovelbench (4,334건)** — [webnovelbench.jsonl](/Users/conanconan/BL/data/records/webnovelbench.jsonl)
- 항목: `source_id, url, dataset, lang(zh), title, chapter_components[], chapter_scores[]`. 작품마다 회차 10개(중앙값 10, 최대 10).
- `chapter_components`의 한 회차는 `<主要人物>`(주요 인물 목록), `<主要情节>`(번호가 붙은 사건 요약 6개 안팎), `<重要场景>`(주요 장소)로 태그가 붙어 있다. `chapter_scores`에는 인물별 대사 발췌가 있다.
- 표본 1: 「废土」(포스트 아포칼립스 액션), 표본 2: 「百鬼夜行」(괴담). 둘 다 BL이 아니다.
- 칸 대응: 줄거리 전개 칸에 "한 회차가 사건 6개로 나뉘는 방식"의 참고 자료가 된다. 세계관·캐릭터·관계 칸에는 쓰기 어렵다(BL 전용이 아니고 장르 표시가 없다).

**youtube_videos (일반 2,379 / 성인 6)** — [youtube_videos.jsonl](/Users/conanconan/BL/data/records/youtube_videos.jsonl)
- 항목: `source_id, url, channel_seed, channel_group, channel_id, channel_title, title, description, tags[], published_at, duration_sec, video_type, has_caption, default_language, default_audio_language, views, likes, comments, bl_hint, stats_fetched_at`.
- 표본 1: CLIFF STUDIO 「《OUT OF LINE》 아웃 오브 라인 | EP.04 BORDERLINE | BL AI Drama」, 555초, `episode`, 조회수 352,421.
- 표본 2: CLIFF STUDIO 「Sunday morning, a month before the outbreak 🍒 | OUT OF LINE」, 37초, `short_60s`, 조회수 129,032.
- 묶음: en_longform 1,537 / ko_series 807 / zh_short 35. 유형: longform 1,161 / short_60s 695 / episode 306 / clip_trailer 217.
- 칸 대응: 제목 패턴·훅(제목 문장) ← `title` / 근거 ← `views`, `likes`, `comments`, `url`. 6번 질문 참조.

**youtube_story (15건, 계속 늘어나는 중)** — [youtube_story.jsonl](/Users/conanconan/BL/data/records/youtube_story.jsonl)
- 항목: `source_id, url, channel_seed, channel_group, title, duration_sec, views, model, extracted_at, tokens{prompt, output}, story{…}`. 5번 질문 참조.

### Inferences
- 칸별로 "1순위 자료"를 정하면 다음과 같다(직접 집계한 결과를 바탕으로 한 판단).

| 칸 | 1순위 (구조화된 값) | 2순위 (집계로 보강) | 3순위 (LLM 추출) |
|---|---|---|---|
| 세계관 | `youtube_story.story.world`, 리디 장르 14개 | `anilist` Setting·Theme 태그, `ao3_meta`의 `Alternate Universe - X`, `syosetu` 키워드, `mangadex` 태그 | `wikipedia.plot` |
| 공 캐릭터 | `youtube_story.characters`(role=공), 리디 인물(공) 32개 | `syosetu_r18`의 `~攻め` 키워드 | 캐릭터 카드 `description` |
| 수 캐릭터 | `youtube_story.characters`(role=수), 리디 인물(수) 37개 | `syosetu_r18`의 `~受け` 키워드 | 캐릭터 카드 `description` |
| 주변 인물 | `youtube_story.characters`(role=라이벌·조력자·기타) | — | `wikipedia.characters` |
| 관계·트로프 | romance-trope-taxonomy(관계 30종), 리디 관계 20개 | `ao3_meta` 태그, `syosetu`의 `A×B` 키워드, `anilist` Theme-Romance | `reddit_arctic` 요청 글 |
| 장애물 | `youtube_story.world.taboo_or_obstacle`, `relationship.obstacle` | `anilist` Theme-Drama, `ao3_meta`의 사건 태그 | `wikipedia.plot`, 카드 `scenario` |
| 줄거리 전개 | `youtube_story.beats`, `relationship.start/turning_point/end_state` | romance-trope-taxonomy의 plot-device 30종 | `wikipedia.plot`, `webnovelbench` |
| 반전 | `youtube_story.twist` | `anilist`의 spoiler 태그 | `wikipedia.plot` |
| 결말 | `youtube_story.ending`, `last_shot` | `ao3_meta` 결말 태그, `syosetu` 결말 키워드 | — |
| 훅 | `youtube_story.hook` | `youtube_videos.title`(영어 장편의 문장형 제목) | 카드 `first_mes` |
| 제목 패턴 | `youtube_videos.title` | `syosetu.title`, `wikipedia.title` | — |

- `mangadex`와 `webnovelbench`는 선택지 원천으로서의 가치가 낮다. 앞의 것은 태그가 73종뿐이고 인기 지표가 없으며, 뒤의 것은 BL이 아니다.
- `syosetu_r18`에서 `高校生`과 `学園` 키워드가 0건인 것은 수집 단계에서 미성년 관련 표시를 제외한 결과로 보인다(README에 "미성년 관련 표시가 있는 항목은 등급과 관계없이 제외"라고 적혀 있다). 학원물 세계관의 일본어 근거는 일반 파일에서만 얻을 수 있다.

### Gaps
- `data/raw/`의 API 응답 원문에 `records/`에 없는 항목(예: MangaDex의 평점·팔로 수)이 있는지는 확인하지 않았다.
- 성인 `reddit_arctic`과 성인 `youtube_videos`는 줄 수만 세고 내용은 보지 않았다.
- `syosetu_r18.nocgenre`의 숫자 코드가 어느 사이트(ムーンライト 등)를 뜻하는지는 확인하지 않았다.

---

## 2. `downloads/`의 트로프 분류 자료는 어떤 구조이며, 관계·트로프 칸에 바로 쓸 수 있는가

### Takeaway
romance-trope-taxonomy의 116종은 6개 분류와 영어 정의·별칭·"함께 나오는 트로프"가 붙어 있어 관계·트로프 칸과 줄거리 장치 칸의 뼈대로 바로 쓸 수 있다. 다만 남녀 로맨스 출판사 한 곳의 목록이어서 BL 고유 항목이 없고 한국어·일본어 라벨도 없으므로, 뼈대로만 쓰고 BL 항목은 리디 목록과 로컬 집계로 채워야 한다.

### Cited Findings

**romance-trope-taxonomy** — [tropes.jsonl](/Users/conanconan/BL/data/downloads/romance-trope-taxonomy/tropes.jsonl), [README](/Users/conanconan/BL/data/downloads/romance-trope-taxonomy/README.md)
- 라이선스 CC BY 4.0, 제작 Mozaika Publications. 116줄(트로프 하나가 한 줄).
- 항목: `slug, category, labels{언어:라벨}, aliases{언어:[별칭]}, definitions{언어:정의}, definition_en, member_slugs, work_count, example_works[{title, author, url}], related_tropes[{slug, co_occurrence}], catalog_url`.
- 라벨 언어는 영어, 독일어, 프랑스어, 스페인어, 이탈리아어, 브라질 포르투갈어, 네덜란드어다. 별칭에 러시아어와 일본어가 일부 있다(예: age-gap의 일본어 별칭 `年の差ロマンス`). 한국어는 없다.
- 분류별 개수와 전체 목록:
  - subgenre 38: adventure-romance, ai-romance, alien-romance, artificial-being, billionaire-romance, bratva, contemporary-romance, cyberpunk, digital-afterlife, dreamwalking, dystopian-romance, espionage, gambling-romance, mafia-romance, magic, mermaid-romance, multiverse, mystery, portal-fantasy, post-apocalyptic, psychic-romance, romantic-comedy, romantic-thriller, royal-romance, sci-fi-romance, secret-agent, shapeshifter-romance, space-romance, sports-romance, spy-romance, superhero, superpowers, survival-romance, time-stop, time-travel, urban-fantasy, vampire-romance, virtual-reality
  - relationship-dynamic 30: age-gap, boss-employee, caretaker-romance, childhood-friends, class-divide, criminal-protector, enemies-to-lovers, fated-mates, forbidden-love, found-family, friends-to-lovers, grumpy-sunshine, hurt-comfort, immortal-romance, landlord-tenant, long-distance-romance, love-at-first-sight, love-triangle, mentor-mentee, obsessive-love, opposites-attract, possessive-hero, protective-sibling, reluctant-allies, rivals-to-lovers, second-chance, twin-romance, wealth-gap, widow-romance, workplace-romance
  - character-archetype 11: alpha-hero, antihero, billionaire-hero, career-heroine, guarded-hero, journalist-heroine, mafia-boss, protector-hero, single-parent, warrior-heroine, witch-heroine
  - plot-device 30: amnesia, arranged-marriage, betrayal, contract-relationship, corporate-conspiracy, dating-app-romance, fake-dating, fake-marriage, family-feud, family-reconciliation, forced-proximity, marriage-of-convenience, meddling-family, miscommunication, mistaken-identity, on-the-run, one-night-stand, only-one-bed, pet-romance, political-conspiracy, pregnancy, prophecy, race-against-time, rescue-mission, secret-baby, secret-heritage, secret-identity, secret-royalty, secret-society, wedding-romance
  - setting 5: cultural-exchange, fish-out-of-water, high-school-romance, small-town, vacation-romance
  - tone-heat 2: dangerous-attraction, slow-burn
- `work_count`는 이 출판사 도서 가운데 해당 트로프가 붙은 권수이며 값이 작다(최대 forced-proximity 42, found-family 31, enemies-to-lovers 29, 대부분 한 자릿수).
- `related_tropes`에 동시 출현 횟수가 들어 있다(예: 한 트로프의 관련 항목으로 billionaire-romance 11, forced-proximity 10, grumpy-sunshine 9).

**fantasy-romance-trope-spice** — [taxonomy.csv](/Users/conanconan/BL/data/downloads/fantasy-romance-trope-spice/taxonomy.csv), [README](/Users/conanconan/BL/data/downloads/fantasy-romance-trope-spice/README.md)
- 라이선스 CC BY 4.0. 판타지 로맨스 소설 60권(33개 시리즈)의 표이며 분류 체계가 아니라 "작품 × 트로프" 표다.
- 항목: `book_slug, title, author, pub_year, pages, series_slug, series_position, is_series_starter, setting_archetype, spice_tier_1_to_5, trope_count, primary_trope, trope_tags_pipe, has_enemies_to_lovers, has_fated_mates, has_forced_proximity, has_slow_burn, evidence_source_count, romantasyguide_url`.
- 트로프 33종과 빈도: enemies_to_lovers 27, slow_burn 27, dual_pov 22, rebellion 17, captor_captive 14, morally_grey_hero 14, revenge 14, hidden_identity 13, forbidden_love 13, found_family 12, deadly_trials 11, fated_mates 11, chosen_one 11, assassin 11, arranged_marriage 10, love_triangle 9, court_intrigue 9, warrior_heroine 7, retelling 6, forced_proximity 6, who_did_this_to_you 6, academy 6, disguised_royalty 5, dark_romance 5, only_one_bed 4, bodyguard 4, healer_heroine 4, marriage_of_convenience 4, grumpy_sunshine 3, touch_her_and_die 3, rivals_to_lovers 2, wounded_hero 2, secret_baby 1.
- 배경 유형 10종: fae 13, gothic 11, court_politics 10, vampires 6, mythology_retelling 6, urban_fantasy 4, dragons 4, trials 4, persian_silk_road 1, arabian_desert 1.

### Inferences
- romance-trope-taxonomy의 relationship-dynamic 30종과 plot-device 30종은 "관계·트로프" 칸과 "줄거리 전개(장치)" 칸으로 나누어 넣기에 알맞다. `youtube_story`의 `tropes` 값이 영어 스네이크 표기(`enemies_to_lovers`)이므로, 이 목록의 `slug`(하이픈 표기)를 기준 이름으로 삼고 밑줄·하이픈만 통일하면 바로 맞물린다.
- character-archetype 11종 가운데 heroine 4종(career, journalist, warrior, witch)은 여성 주인공용이어서 BL에는 맞지 않는다. 공·수 칸에는 쓰지 않는 편이 낫다.
- BL에서 많이 쓰이지만 이 목록에 없는 것: 오메가버스·가이드버스 같은 세계관 규칙, 공·수 유형, 다공일수, 리버스, 하극상, 키잡물, 회귀·빙의·환생. 이 항목들은 리디 목록(9번 질문)에서 가져와야 한다.
- fantasy-romance-trope-spice는 60권뿐이어서 선택지 원천으로는 작다. 대신 "한 작품에 트로프가 평균 몇 개 붙는가"(`trope_count`)와 "어떤 트로프가 주 트로프인가"(`primary_trope`)를 보여 주므로, 조립 도구에서 트로프를 몇 개까지 고르게 할지 정하는 참고가 된다. `who_did_this_to_you`, `touch_her_and_die` 같은 "장면형 트로프"는 4분 영상의 한 장면 선택지로 쓸 만하다.

### Gaps
- 116종 각각의 영어 정의와 별칭을 전부 읽지는 않았다. 한국어 라벨을 붙이는 작업(116건)은 하지 않았다.
- `member_slugs`(합쳐진 세부 태그)의 내용은 확인하지 않았다.

---

## 3. `ao3_meta`의 추가 태그를 집계하면 어떤 태그가 상위에 나오는가, 동시 출현 집계는 가능한가

### Takeaway
일반 등급 파일의 앞 30만 건에서 상위 200개 태그를 손으로 나누면 분위기·톤이 약 36%, 관계·트로프가 약 21%, 세계관(AU)이 약 12%, 형식·메타·기타가 약 12%이고, 캐릭터 속성은 5% 미만이다. 동시 출현 집계는 30만 건·상위 1,000개 태그 기준으로 2.4초에 끝나므로 전체 280만 건도 1~2분이면 가능하다.

### Cited Findings
아래는 모두 [ao3_meta.jsonl](/Users/conanconan/BL/data/records/ao3_meta.jsonl)의 앞 300,000줄을 줄 단위로 읽어 집계한 결과다(스크립트 `ao3.py`, `ao3b.py`, `cls.py`).

표본의 성격
- 읽는 데 8.7초가 걸렸다. 등급: Teen And Up 129,137 / General 95,140 / Mature 75,723. 언어: 영어 279,422(93%), 러시아어 6,483, 중국어 4,749, 스페인어 3,426.
- 실존 인물 팬픽 표시(`rpf: true`)가 40,244건(13%) 있다.
- 파일은 발행 순서로 정렬되어 있지 않다. 앞 30만 건의 발행 연도는 2017년이 191,763건(64%), 2013년 25,533, 2014년 24,828, 2010년 19,272이고 2018년 이후는 641건뿐이다. 즉 이 표본은 2017년에 치우쳐 있고 최근 유행을 반영하지 못한다.
- 팬덤은 11,716종이며 상위는 Supernatural 13,077, Harry Potter 10,951, Voltron 8,496, Teen Wolf 7,963, Sherlock 7,800, Yuri!!! on Ice 7,325, Haikyuu!! 5,460이다.

태그의 분포
- 태그가 하나도 없는 작품 34,686건(12%). 작품당 평균 5.68개. 태그 사용 총 1,704,371회, 서로 다른 태그 466,659종.
- 한 번만 쓰인 태그가 401,809종(전체의 86%)이다. 2회 이상 64,850종이 사용의 76.4%, 5회 이상 21,473종이 70.1%, 20회 이상 6,245종이 62.3%, 100회 이상 1,530종이 50.8%, 500회 이상 337종이 36.2%, 1,000회 이상 156종이 28.9%를 차지한다.

상위 40개 태그(사용 횟수)
- Fluff 51,549 / Angst 31,256 / Romance 16,574 / Established Relationship 16,278 / Hurt/Comfort 15,184 / Alternate Universe 13,686 / Humor 11,544 / Fluff and Angst 8,255 / Drabble 7,836 / Alternate Universe - Modern Setting 7,698 / Alternate Universe - Canon Divergence 7,353 / First Kiss 7,222 / Drama 5,933 / Angst with a Happy Ending 5,864 / Alternate Universe - College/University 5,551 / Slow Burn 5,478 / Emotional Hurt/Comfort 5,360 / Kissing 5,233 / Pining 5,202 / Domestic Fluff 5,099 / Friends to Lovers 5,097 / Slash 4,991 / Friendship 4,782 / AU 4,371 / Pre-Slash 4,286 / One Shot 4,138 / (성적 내용 태그 1개) / First Time 4,017 / Light Angst 3,868 / Crack 3,814 / Happy Ending 3,667 / Mutual Pining 3,638 / Canon Compliant 3,618 / Alternate Universe - High School 3,329 / Post-Canon 3,185 / Getting Together 3,079 / Love 3,043 / Fluff and Humor 3,021 / Mpreg 2,943 / Depression 2,863
- 41~100위의 주요 항목: Love Confessions 2,662 / Unrequited Love 2,426 / Alternate Universe - Soulmates 2,412 / Alpha/Beta/Omega Dynamics 2,354 / Polyamory 2,351 / Jealousy 1,948 / Misunderstandings 1,708 / Kid Fic 1,607 / Alternate Universe - Fantasy 1,606 / Soulmates 1,573 / Alternate Universe - Coffee Shops & Cafés 1,277 / Unresolved Sexual Tension 1,264 / Kidnapping 1,160 / Idiots in Love 1,100 / Sickfic 1,071 / Sharing a Bed 1,066 / Fake/Pretend Relationship 1,025 / Secret Relationship 1,002 / Time Travel 998 / Enemies to Friends to Lovers 995.

상위 200개 태그를 묶음으로 나눈 비중(상위 200개의 사용 합계 531,708회 기준, 분류는 조사자가 직접 지정)

| 묶음 | 태그 수 | 사용 횟수 | 비중 | 예 |
|---|---|---|---|---|
| 분위기·톤 | 34 | 191,067 | 35.9% | Fluff, Angst, Hurt/Comfort, Humor, Crack, Dark |
| 관계·트로프 | 46 | 110,655 | 20.8% | Established Relationship, Slow Burn, Pining, Friends to Lovers, Fake/Pretend Relationship |
| 세계관·배경(AU) | 21 | 65,832 | 12.4% | Alternate Universe - Modern Setting, College/University, Soulmates, Alpha/Beta/Omega Dynamics |
| 형식·메타·팬덤 고유·기타 | 36 | 65,056 | 12.2% | Drabble, One Shot, Canon Compliant, Podfic, Destiel - Freeform, Don't copy to another site |
| 사건·소재 | 30 | 43,648 | 8.2% | Kidnapping, Character Death, Sickfic, Nightmares, Torture |
| 캐릭터 속성·심리 | 18 | 24,830 | 4.7% | Depression, Anxiety, PTSD, Trans Male Character |
| 성적 내용 | 12 | 20,031 | 3.8% | (이름 생략) |
| 결말 | 3 | 10,589 | 2.0% | Angst with a Happy Ending, Happy Ending, Fix-It |

칸에 바로 쓸 수 있는 규칙적인 태그 꼴
- `Alternate Universe - X` 꼴: 1,764종, 20회 이상 233종. 상위: Modern Setting 7,698 / Canon Divergence 7,353 / College/University 5,551 / High School 3,329 / Soulmates 2,412 / Fantasy 1,606 / Human 1,505 / Coffee Shops & Cafés 1,277 / Vampire 690 / Magic 591 / Historical 578 / Royalty 526 / Fairy Tale 418 / Reincarnation 396 / Superheroes/Superpowers 371 / Werewolf 342 / Zombie Apocalypse 260 / Space 256 / Detectives 256 / Medieval 253 / Victorian 242 / Flower Shop 237 / Time Travel 232 / Office 229 / Roommates/Housemates 213 / Neighbors 212 / Dystopia 175 / Merpeople 169 / Rock Band 158 / Gods & Goddesses 156 / Police 154 / Spies & Secret Agents 148 / Fashion & Models 145 / Hospital 145 / Pirate 144 / Teachers 144 / Angels & Demons 138 / Bakery 130 / Arranged Marriage 129 / Post-Apocalypse 126 / Actors 119 / Gangsters 118 / Ghosts 116 / Tattoo Parlor 113.
  - 이 가운데 Canon Divergence, Canon, Fusion, No Powers, Human, Everyone Lives/Nobody Dies, Hogwarts, No Hale Fire 등은 원작이 있어야 뜻이 통하는 태그라서 창작 세계관 선택지에서는 빼야 한다.
- `A to B` 꼴(관계 변화): 108종, 10회 이상 15종. Friends to Lovers 5,097 / Enemies to Friends to Lovers 995 / Enemies to Lovers 622 / Strangers to Lovers 501 / Enemies to Friends 220 / Strangers to Friends to Lovers 93 / Partners to Lovers 39 / Rivals to Lovers 28 / Best Friends to Lovers 24 / Exes to Lovers 15 / Childhood Friends to Lovers 10.
- `형용사 + 인물 이름` 꼴(캐릭터 속성): 앞 단어별 사용 횟수는 Protective 3,770 / Hurt 3,107 / Trans 3,010 / Gay 2,852 / Alpha 2,512 / Bottom 2,364 / Bisexual 2,251 / Omega 2,166 / Top 2,103 / Pining 1,938 / Sad 1,842 / BAMF 1,613 / Dark 1,193 / Oblivious 1,126 / Possessive 1,027 / Jealous 1,011 / Sick 933 / Insecure 855 / Soft 596 / Shy 493. 인물 이름이 붙어 있어 태그 하나하나는 빈도가 낮지만, 이름을 떼고 형용사만 세면 캐릭터 속성 목록이 된다.
- 결말 태그: Angst with a Happy Ending 5,864 / Happy Ending 3,667 / Eventual Happy Ending 599 / Ambiguous/Open Ending 589 / Sad Ending 461 / Hopeful Ending 427 / Bittersweet 330 / Bittersweet Ending 192 / Unhappy Ending 188 / Bad Ending 86 / Open Ending 53.

동시 출현 집계
- 상위 1,000개 태그끼리의 쌍을 30만 건에서 세는 데 2.4초가 걸렸고, 한 번이라도 함께 나온 쌍은 270,283개였다.
- 횟수 기준 상위 쌍: Angst + Fluff 6,213 / Established Relationship + Fluff 5,561 / Angst + Hurt/Comfort 4,907 / Fluff + Romance 4,359 / Fluff + Hurt/Comfort 3,075 / Fluff + Humor 3,039 / First Kiss + Fluff 2,508 / Alternate Universe - Modern Setting + Fluff 1,943 / Alternate Universe - College/University + Fluff 1,735 / Fluff + Friends to Lovers 1,724.
- 향상도(lift, 함께 나온 횟수 × 전체 작품 수 ÷ 두 태그 각각의 횟수) 기준 상위 쌍(150회 이상): 팟캐스트 형식 태그끼리(Audio Format: MP3 + Podfic 등, lift 240~550), 특정 팬덤의 인물 태그끼리(Voltron 인물 속성 쌍, lift 430), Alpha/Beta/Omega Dynamics + Alpha/Omega(lift 92), Alpha/Beta/Omega Dynamics + Mating Cycles/In Heat(lift 87), Alternate Universe - Soulmates + Soulmate-Identifying Marks(lift 82, 680회), Mystery + Suspense(lift 145), Homophobia + Homophobic Language(lift 71), Alternate Universe - Vampire + Vampires(lift 69).

### Inferences
- 횟수 기준 동시 출현은 Fluff·Angst처럼 흔한 태그가 다 차지하므로 쓸모가 없다. 향상도나 PMI로 정렬해야 "이 세계관에는 이 트로프가 잘 붙는다"는 정보가 나온다. 향상도 상위에는 형식 태그와 팬덤 고유 태그가 먼저 뜨므로, 집계 전에 (가) 형식·메타 태그 목록을 빼고 (나) 한 팬덤에서만 나오는 태그(팬덤 집중도가 높은 태그)를 빼야 한다.
- AO3 태그에서 가장 값진 것은 `Alternate Universe - X`(세계관 칸에 200종 이상), `A to B`(관계 변화), 결말 태그, 그리고 동시 출현표(칸과 칸 사이의 "잘 어울림" 점수)다. 분위기 태그는 양이 많지만 종류가 적어(Fluff, Angst, Hurt/Comfort, Crack, Dark 등 10여 종) 분위기 칸은 쉽게 채워진다.
- 캐릭터 속성은 AO3에서 얻기 어렵다(상위 200개의 5% 미만이고 대부분 정신건강 태그). 공·수 칸은 `syosetu_r18`과 리디 목록이 더 낫다.
- 전체 파일(일반 280만 건)은 표본의 9.4배이므로 읽기 약 80초, 상위 1,000개 태그의 쌍 집계 약 25초로 추정된다. 메모리는 작품별 태그 목록을 다 들고 있으면 수 GB가 되므로, 1차 통과에서 빈도만 세고 2차 통과에서 상위 태그의 쌍만 세는 두 번 읽기 방식이 안전하다(추정).
- 일반 파일에는 Mature 등급까지만 있다. Explicit 등급은 성인 파일(137만 건)에 있으므로 "일반 파일의 태그 분포"는 수위가 높은 작품이 빠진 분포다.

### Gaps
- 30만 건 표본은 2017년에 치우쳐 있다. 전체 파일이나 무작위 표본(예: 10줄마다 한 줄)으로 다시 집계하면 순위가 달라질 수 있다. 이번에는 과제 지시대로 앞부분만 읽었다.
- 실존 인물 팬픽(`rpf: true`, 표본의 13%)을 빼고 집계하지 않았다. 창작용 선택지를 만들 때는 빼는 편이 맞다고 보지만 영향은 측정하지 않았다.
- AO3가 태그를 대표 태그로 묶어 둔 정보(동의어 관계)는 이 데이터셋에 없다. `Humor`/`Humour`/`Comedy`, `AU`/`Alternate Universe`, `One Shot`/`Oneshot`처럼 같은 뜻의 표기가 따로 세어진다.
- 성인 파일(`data/adult/ao3_meta.jsonl`)은 집계하지 않았다.

---

## 4. `syosetu`·`syosetu_r18`의 키워드와 `mangadex`·`anilist`의 태그에서는 무엇이 상위에 나오는가, 일본어 키워드를 한국어 BL 용어에 대응시키려면

### Takeaway
공·수 유형은 `syosetu_r18`의 `~攻め`·`~受け`·`A×B` 키워드가 가장 풍부하다(20회 이상 142종). 세계관은 `anilist`의 분류 붙은 태그가 가장 깔끔하다. 일본어→한국어 대응은 "표기 정리 → 접미사 규칙으로 공/수 분리 → 상위 1,500여 종만 LLM으로 리디 키워드에 대응 → 사람이 검수"의 순서가 현실적이다.

### Cited Findings

**syosetu 일반 상위 키워드** — [syosetu.jsonl](/Users/conanconan/BL/data/records/syosetu.jsonl)
- ボーイズラブ 23,848 / R15 11,393 / 残酷な描写あり 8,407 / ガールズラブ 6,856 / 男主人公 6,043 / 日常 5,415 / 青春 4,860 / 現代 4,203 / シリアス 3,458 / ほのぼの 3,361 / BL 3,301 / 異世界転生 3,118 / ラブコメ 2,853 / ハッピーエンド 2,822 / 異世界転移 2,476 / 学園 2,448 / 魔法 2,339 / ギャグ 2,219 / スクールラブ 2,196 / 冒険 2,026 / 女主人公 1,852 / 恋愛 1,849 / 年の差 1,696 / 西洋 1,623 / 悲恋 1,416 / ダーク 1,409 / 身分差 1,310 / 異能力バトル 1,307 / 人外 1,251 / ファンタジー 1,190 / オリジナル戦記 1,188 / 高校生 1,077 / チート 1,009 / 和風 896 / 中世 755 / TS 738 / 魔王 720 / ハーレム 687 / 勇者 686 / 乙女ゲーム 635 / 溺愛 602 / 異類婚姻譚 583 / 近未来 578 / 悪役令嬢 519 / 幼馴染 391 / オフィスラブ 389 / ヤンデレ 333 / 執着 291 / オメガバース 245 / 美形×平凡 201.
- 일반 파일의 23,848건 가운데 6,856건(29%)에 `ガールズラブ` 키워드가 함께 붙어 있다. 큰 장르가 恋愛인 작품은 9,343건(39%)뿐이고, `女主人公` 1,852건, `ハーレム` 687건, `悪役令嬢` 519건처럼 BL 중심이 아닌 작품의 표시가 많다.
- 공모전 이름(ネトコン15 341, ＥＳＮ大賞１１ 302, ドリコム大賞５ 204 등)과 표기 변형(BL 3,301 / ＢＬ 417 / 創作BL 175, 現代 4,203 / 現代(モダン) 372, 学園 2,448 / 学校/学園 246, コメディ 458 / コメディー 240)이 섞여 있다.

**syosetu_r18 상위 키워드(성적 내용 키워드 제외)** — [syosetu_r18.jsonl](/Users/conanconan/BL/data/adult/syosetu_r18.jsonl)
- ボーイズラブ 31,786 / 残酷な描写あり 8,794 / ハッピーエンド 8,281 / 現代 5,806 / 男主人公 4,962 / 溺愛 4,130 / ファンタジー 3,914 / シリアス 3,872 / ほのぼの 3,579 / 日常 2,122 / 執着 2,120 / 西洋 2,109 / 異世界転移 2,092 / 異世界転生 2,050 / オメガバース 2,010 / 魔法 1,992 / 人外 1,800 / 年下攻め 1,643 / 年の差 1,426 / ダーク 1,198 / 美形×平凡 1,154 / 甘々 1,115 / 執着攻め 1,075 / 大学生 1,021 / 切ない 971 / 体格差 940 / すれ違い 934 / 社会人 877 / 中世 852 / 獣人 849 / 騎士 815 / ヤンデレ 771 / 幼馴染 726 / 和風 705 / 身分差 679 / 魔王 657 / 勇者 641 / サラリーマン 556 / 美形攻め 553 / 平凡受け 534 / 年上受け 492 / 美人受け 461 / 年下×年上 443 / 健気受け 398 / 不憫受け 386 / じれじれ 376 / 王子 374 / 両片思い 372 / 主従 355 / 三角関係 353 / 一途 347 / 兄弟 343 / 男前受け 304 / 攻め視点 304 / 総受け 303 / バッドエンド 301 / 勘違い 286 / スパダリ 270 / 独占欲 266 / 強気受け 260 / 貴族 260 / ツンデレ 255.
- 상위 120개 안에 성행위를 직접 가리키는 키워드가 20개 안팎 섞여 있다(이름은 옮기지 않았다).

**공·수 유형 키워드(`攻め`·`受け`로 끝나거나 `×`가 든 키워드)**
- 일반 파일: 847종, 20회 이상 15종. 美形×平凡 201 / 年下攻め 138 / 平凡受け 88 / 執着攻め 82 / 美形攻め 63 / 総受け 56 / 年上受け 51 / 年下×年上 44 / 年上×年下 37 / 健気受け 33 / 年上攻め 28 / 後輩×先輩 26 / 先輩×後輩 21.
- 성인 파일: 5,612종, 20회 이상 142종. 年下攻め 1,643 / 美形×平凡 1,154 / 執着攻め 1,075 / 美形攻め 553 / 平凡受け 534 / 年上受け 492 / 美人受け 461 / 年下×年上 443 / 健気受け 398 / 不憫受け 386 / 主人公受け 351 / 年上攻め 306 / 男前受け 304 / 総受け 303 / 年上×年下 302 / 強気受け 260 / 年下攻 252 / おっさん受け 248 / 誘い受け 234 / α×Ω 233 / 溺愛攻め 224 / 美形×美形 214 / 敬語攻め 163 / 美形受け 162 / 弟×兄 142 / 流され受け 141 / 兄×弟 136 / 人外攻め 129 / ツンデレ受け 115 / 人外×人間 109 / ワンコ攻め 102 / ノンケ受け 101 / ヘタレ攻め 98 / 後輩×先輩 92 / ヤンデレ攻め 85 / 一途攻め 76 / 先輩×後輩 67 / スパダリ攻め 59 / クズ攻め 56 / 俺様攻め 53 / 鈍感受け 53 / 腹黒攻め 52 / 天然受け 50 / 上司×部下 49.
- 표기 변형이 따로 세어진다: 年下攻め 1,643과 年下攻 252, 執着攻め 1,075와 執着攻 67, ワンコ攻め 102와 わんこ攻め 77, おっさん受け 248과 おっさん受 61·オヤジ受 57, α×Ω 233과 アルファ×オメガ 65.

**대응표를 만들 때 필요한 개별 키워드의 건수(일반/성인)** — 스크립트로 직접 조회
- 관계: 幼馴染 391/726, 再会 52/135, 初恋 151/180, 片思い 145/248, 両片思い 86/372, 三角関係 214/353, 主従 92/355, 義兄弟 32/91, 同級生 139/227, 身分差 1,310/679, 年の差 1,696/1,426.
- 장애물·전개: すれ違い 154/934, 勘違い 162/286, 記憶喪失 78/136, 復讐 117/89, 嫉妬 38/180, 婚約破棄 162/126, 政略結婚 33/90, 契約結婚 12/20, 身代わり 13/36, タイムリープ 148/71, 死に戻り 8/28.
- 세계관: オメガバース 245/2,010, 運命の番 34/142, 獣人 163/849, 吸血鬼 164/208, 魔王 720/657, 悪役令息 45/137, ケーキバース 8/36, センチネルバース 5/26, アイドル 104/153, 芸能界 40/73, ヤクザ 31/200, オフィスラブ 389/220, サラリーマン 86/556.
- 결말: ハッピーエンド 2,822/8,281, バッドエンド 409/301, メリーバッドエンド 42/85, メリバ 30/111, 死ネタ 41/81.
- 가이드버스에 해당하는 일본어 키워드는 거의 없다(ガイド 1/3, センチネルバース 5/26).

**mangadex 태그** — [mangadex.jsonl](/Users/conanconan/BL/data/records/mangadex.jsonl)
- 일반 상위: Boys' Love 7,612 / Romance 3,895 / Drama 2,823 / Comedy 2,300 / Slice of Life 1,843 / School Life 1,773 / Doujinshi 1,583 / Long Strip 1,413 / Oneshot 1,411 / Full Color 1,326 / Web Comic 1,297 / Fantasy 904 / Supernatural 833 / Historical 440 / Action 349 / Psychological 349 / Crossdressing 291 / Tragedy 279 / Mystery 275 / Sports 194 / Office Workers 193 / Sci-Fi 137 / Demons 125 / Reincarnation 123 / Vampires 88 / Martial Arts 87 / Delinquents 84 / Music 82 / Isekai 69 / Ghosts 66 / Mafia 58 / Wuxia 56 / Time Travel 49 / Police 48 / Military 34 / Zombies 23 / Post-Apocalyptic 17.
- 성인 파일에서는 Office Workers 296, Mafia 149, Crime 147이 일반 파일보다 많고 School Life는 상위에 없다.
- Doujinshi, Long Strip, Oneshot, Full Color, Web Comic, Anthology, Adaptation 등은 형식 태그다.

**anilist 태그(rank 50 이상)** — [anilist.jsonl](/Users/conanconan/BL/data/records/anilist.jsonl)
- 일반 파일의 분류별 사용 횟수: Theme-Romance 10,645 / Cast-Main Cast 5,123 / Cast-Traits 2,419 / Setting-Scene 1,983 / Theme-Other 1,740 / Technical 1,131 / Theme-Drama 663 / Theme-Fantasy 641 / Demographic 614 / Setting-Time 510 / Theme-Arts 334 / Theme-Slice of Life 321 / Setting-Universe 316 / Theme-Other-Organisations 266.
- Setting-Scene(23종): School 1,065 / Work 281 / Foreign 159 / College 125 / Urban 82 / Rural 53 / School Club 52 / Office 52 / Boarding School 29 / Coastal 19 / Bar 17 / Restaurant 9 / Prison 5.
- Setting-Universe(8종): Omegaverse 136(성인 파일 356) / Urban Fantasy 77 / Post-Apocalyptic 35 / Alternate Universe 27 / Space 17 / Afterlife 14 / Virtual World 9.
- Setting-Time(7종): Historical 336 / Time Skip 96 / Medieval 24 / Dystopian 21 / Ancient China 3.
- Cast-Traits(69종): Crossdressing 198 / Bisexual 185 / Demons 138 / Vampire 122 / Kemonomimi 104 / Teacher 97 / Amnesia 94 / Yandere 92 / Idol 90 / Delinquents 81 / Tsundere 79 / Gods 78 / Ghost 63 / Disability 61 / Detective 53 / Twins 50 / Kuudere 40 / Orphan 32 / Butler 31.
- Theme-Romance(17종): Boys' Love 9,487 / Age Gap 406 / Love Triangle 198 / Unrequited Love 133 / Cohabitation 86 / Inseki 56 / Male Harem 33.
- Theme-Drama(11종): Tragedy 243 / Coming of Age 125 / Bullying 76 / Suicide 62 / Revenge 51 / Conspiracy 40 / Rehabilitation 33 / Fake Relationship 14 / Class Struggle 12.
- Theme-Other-Organisations(10종): Police 62 / Yakuza 54(성인 66) / Military 47 / Gangs 28 / Assassins 26 / Mafia 20(성인 27) / Cult 13.
- Theme-Fantasy(18종): Magic 148 / Isekai 123 / Super Power 78 / Shapeshifting 58 / Youkai 46 / Mythology 30 / Wuxia 26 / Cultivation 24 / Body Swapping 20 / Curses 15.
- Theme-Other에서 쓸 만한 것: Reincarnation 109 / Found Family 41 / Royal Affairs 32 / Memory Manipulation 30 / Marriage 26. 성인 파일에는 Blackmail 25, Arranged Marriage 18(Cast-Traits)도 있다.
- `Boys' Love` 태그가 rank 50 이상인 작품은 일반 12,129건 가운데 9,487건이다. 나머지 2,600여 건은 BL 요소가 약한 작품이다.

### Inferences

일본어 키워드를 한국어 BL 용어로 대응시키는 처리 순서(제안)
1. 걸러내기: 일반 `syosetu`는 `ガールズラブ`가 함께 붙은 6,856건과 `女主人公`·`ハーレム`·`悪役令嬢` 작품을 빼거나 가중치를 낮춘다. 나로우에서는 `ボーイズラブ`·`ガールズラブ`·`R15`·`残酷な描写あり`를 "혹시 몰라 붙이는" 관행이 있다고 알려져 있어, 이 넷이 한꺼번에 붙은 작품은 BL 중심이 아닐 가능성이 크다(관행에 관한 부분은 이번 조사에서 출처를 확인하지 못한 추정이다). `anilist`는 `bl_tag_rank`가 50 이상인 작품만 쓴다.
2. 표기 정리(규칙 기반): 전각·반각 통일(ＢＬ→BL), 가타카나·히라가나 통일(ワンコ/わんこ), 꼬리의 `め` 유무 통일(攻/攻め, 受/受け), 괄호 설명 제거(現代(モダン)→現代), 장음 통일(コメディー→コメディ), 알파벳·기호 통일(α×Ω, アルファ×オメガ). 파이썬 표준 라이브러리의 `unicodedata.normalize("NFKC", …)`와 치환 사전 20~30줄이면 된다.
3. 제외 목록: 사이트 표시(ボーイズラブ, R15, 残酷な描写あり, R18), 공모전 이름(ネトコン\d+, 〜大賞\d*), 형식(短編, 二次創作, AI直接使用), 성적 내용 키워드.
4. 구조 분리(규칙 기반): `X攻め` → 공의 속성 X, `X受け` → 수의 속성 X, `A×B` → 공 A와 수 B의 조합(나로우 BL 표기 관행상 앞이 공). 이렇게 하면 "年下攻め 1,643 + 年下×年上 443 + 年下攻 252"가 모두 "연하공"의 근거로 합쳐진다.
5. LLM 대응: 정리 뒤 20회 이상 남는 키워드(일반 606종 + 성인 978종, 겹치는 것을 빼면 1,200~1,500종으로 추정)를 50개씩 묶어 "리디 키워드 가운데 가장 가까운 것 하나, 없으면 '새 항목' + 한국어 이름 제안 + 칸"을 JSON으로 받는다. 호출 30회 안팎이다.
6. 사람 검수: 대응 결과 표(일본어, 건수, 대응된 한국어, 칸)를 건수 순으로 훑어본다. 1,500줄은 한두 시간에 볼 수 있는 양이다(추정).

대응 초안(조사자가 아는 용어 지식에 따른 제안이며, 검수 전의 값이다)

| 일본어 키워드(성인 파일 건수) | 한국어 대응 | 칸 | 비고 |
|---|---|---|---|
| 執着攻め 1,075, 執着 2,120, 独占欲 266 | 집착공 | 공 | 리디에 있음 |
| ヤンデレ 771, ヤンデレ攻め 85 | 광공(또는 집착공) | 공 | 강도에 따라 갈림 |
| 溺愛 4,130, 溺愛攻め 224, 一途攻め 76 | 사랑꾼공, 순정공 | 공 | |
| スパダリ 270 | 다정공 + 재벌공·능력 | 공 | 리디에 한 단어 대응 없음 |
| 年下攻め 1,643 | 연하공 | 공 | |
| 年上攻め 306 | 연상공 | 공 | 리디 만화 탭에만 있음 |
| ワンコ攻め 102 + わんこ攻め 77 | 대형견공 | 공 | |
| 腹黒攻め 52 | 복흑/계략공 | 공 | |
| 俺様攻め 53 | 강공(오만) | 공 | 리디에 정확한 대응 없음 |
| クズ攻め 56 | 개아가공 | 공 | |
| 敬語攻め 163 | 존댓말공 | 공 | |
| ヘタレ攻め 98 | 호구공(또는 순진공) | 공 | 뜻이 조금 다름 |
| 美形攻め 553 | 미남공, 미인공 | 공 | |
| 平凡受け 534 | 평범수 | 수 | |
| 健気受け 398 | 헌신수 | 수 | |
| 不憫受け 386 | 굴림수, 상처수 | 수 | |
| 強気受け 260 | 강수, 까칠수 | 수 | |
| 男前受け 304 | 미남수(성격은 강수) | 수 | |
| 美人受け 461 | 미인수 | 수 | |
| 年上受け 492, おっさん受け 248 | 연상수, 중년수 | 수 | |
| 誘い受け 234 | 유혹수, 적극수 | 수 | |
| ツンデレ受け 115 | 츤데레수 | 수 | |
| 鈍感受け 53, 天然受け 50 | 허당수, 순진수 | 수 | |
| 総受け 303, 複数攻め 91 | 다공일수 | 관계 | |
| 幼馴染 726 | 소꿉친구 | 관계 | |
| 再会 135 | 재회물 | 관계 | |
| 身分差 679 | 신분차이 | 관계 | |
| 年の差 1,426 | 나이차이 | 관계 | |
| 主従 355 | 계약(주종) | 관계 | 리디 만화 탭 "계약/주종관계" |
| リバ 280 | 리버스 | 관계 | |
| オメガバース 2,010, α×Ω 233 | 오메가버스 | 세계관 | |
| 異世界転生 2,050, 転生 341 | 전생/환생 | 소재 | |
| 異世界転移 2,092 | 차원이동/영혼바뀜 | 소재 | |
| タイムリープ 71, 死に戻り 28 | 회귀물 | 소재 | 일본어 쪽은 건수가 적음 |
| 人外 1,800, 獣人 849 | 인외존재 | 소재 | |
| ヤクザ 200 | 조직/암흑가 | 소재 | |
| サラリーマン 556, 社会人 877 | 리맨물 | 소재 | |
| すれ違い 934, 勘違い 286 | 오해/착각, 삽질물 | 소재·분위기 | |
| 甘々 1,115 | 달달물 | 분위기 | |
| 切ない 971 | 애절물 | 분위기 | |

- 일본어 쪽에만 두드러지고 리디에 없는 것: 体格差(체격 차이) 940, 美形×平凡 1,154(조합 자체가 하나의 태그), 攻め視点/受け視点, メリバ(메리 배드 엔딩) 111+85. 이 넷은 선택지에 "새 항목"으로 넣을 만하다.
- 한국 쪽에만 두드러지고 일본어 자료에 거의 없는 것: 가이드버스, 헌터물, 회귀·빙의. 이 세계관의 근거 건수는 일본어 자료에서 얻을 수 없다.
- `anilist`는 분류가 이미 붙어 있으므로 일본어 처리 없이 `category` → 칸 대응표(Setting-* → 세계관, Cast-Traits → 캐릭터 속성, Theme-Romance → 관계, Theme-Drama → 장애물·전개, Theme-Other-Organisations → 세계관의 조직 배경)만 만들면 된다. 다만 종류가 적어(Setting 38종, Cast-Traits 69종) 세부 선택지보다는 큰 분류의 틀로 알맞다.

### Gaps
- 위 대응 초안은 한국어·일본어 BL 용어에 대한 조사자의 지식으로 만든 것이며, 용어 사전이나 실제 작품 대조로 검증하지 않았다.
- 나로우에서 `ボーイズラブ`·`ガールズラブ` 키워드를 예방 차원으로 붙이는 관행은 이번 조사에서 출처를 찾아 확인하지 않았다. 일반 파일의 29%에 두 키워드가 함께 붙어 있다는 집계 결과만 확인했다.
- `syosetu`의 `story`(줄거리 소개글, 평균 210~230자)에서 공·수 유형을 뽑는 시험은 하지 않았다.
- `mangadex`의 영어 줄거리 글은 분석하지 않았다.

---

## 5. `youtube_story`의 `story` 안에는 어떤 항목이 있고, 값은 얼마나 일관되게 적혀 있는가

### Takeaway
지시문이 값을 정해 준 항목(role, video_type, format, hook.type, ending, beats.type)은 15건 모두 정해진 값 안에 들어왔다. 자유롭게 쓰게 한 항목은 제각각이다. 세계관 유형은 15건에 9가지 표기, 캐릭터 유형은 35명에 31가지 표기, 트로프는 48종 가운데 42종이 한 번씩만 나왔다. 그리고 `ending`은 15건 모두 "클리프행어", `hook.type`은 "분위기" 11건·"액션" 4건뿐이어서 이 두 칸은 값이 갈리지 않는다.

### Cited Findings
아래는 [youtube_story.jsonl](/Users/conanconan/BL/data/records/youtube_story.jsonl)의 15건(2026-12-17 12:20 기준)과 추출 지시문 [12_gemini_extract.py](/Users/conanconan/BL/scripts/12_gemini_extract.py)를 읽은 결과다.

구조
- 기록 항목: `source_id, url, age_rating, channel_seed, channel_group, title, duration_sec, views, model, extracted_at, tokens{prompt, output}, story`.
- `story` 항목: `series, episode, video_type, format, narration, dialogue_audio, onscreen_text, logline, summary, world{type, rule_one_line, taboo_or_obstacle}, characters[{name, role, type, surface, want, lack, secret}], relationship{start, obstacle, turning_point, end_state}, hook{type, first_3_seconds, line}, beats[{t, type, what}], twist{at, position_pct, what, foreshadow}, tropes[], ending, last_shot, why_it_works`.
- 15건 모두 모델은 `gemini-3.8-flash`, 묶음은 `ko_series`이며 12개 채널에서 나왔다. 영상 길이는 36초~677초(대부분 4~10분)다.
- 영상 한 편의 토큰 사용량 중앙값은 입력 39,414, 출력 1,614다.
- 배치 스크립트는 무료 등급의 하루 한도를 "유튜브 영상 8시간 분량"으로 보고 7.5시간에서 멈추도록 되어 있고, 한국어·중국어 시리즈 본편 → 트레일러·클립 → 영어 채널 15분 이하 → 몰아보기 → 영어 장편 상위 100편의 순서로 처리한다 — [13_gemini_batch.py](/Users/conanconan/BL/scripts/13_gemini_batch.py)

값의 일관성(15건)
- `video_type`: 본편 12, 클립 2, 트레일러 1. 정해진 값 안.
- `format`: 실사형 AI 드라마 14, 기타 1. 정해진 값 안.
- `narration`: 있음 8, 없음 7.
- `world.type`: 9가지 표기 — 현대 5, 현대 느와르 2, 사극 2, "현대 학원물 / 아포칼립스" 1, "현대 스포츠(모터스포츠)" 1, "SF/현대 판타지" 1, "현대 오피스물/복수극" 1, "가이드버스 / 아포칼립스" 1, 로맨스 판타지 1. 시대, 장르, 규칙 세계관, 소재가 한 칸에 섞여 있고 빗금으로 두 값을 묶은 것이 4건이다.
- `characters[].role`: 공 15, 수 15, 기타 3, 조력자 2, 라이벌 1. 정해진 값 안. 영상마다 인물 2~4명(2명이 11건).
- `characters[].type`: 35명에 31가지 표기. 한 단어로 적힌 것(냉혈공 2, 미인수 2, 능글공 2, 까칠수 2, 상처공 2, 다정공 1, 상처수 1 등)과 쉼표로 여러 개를 나열한 것("오만공, 능글공, 광공", "능력수, 상처수, 미인수, 망국왕자수", "군림공, 능력공, 냉혈공, 다정공")이 섞여 있다. 리디에 없는 즉석 조어도 있다(머슴공, 도련님수, 느와르공, 복수수, 구원수, 시한부공, 황태자공, 망국왕자수, 직진공, 자존심수). 공·수가 아닌 인물에는 "냉혈가부장", "정숙녀", "다정형 멘토", "다정선배, 회사원", "피해자"처럼 형식이 다른 값이 들어갔다.
- 캐릭터의 빈 항목: `secret` 10명, `lack` 3명, `want` 1명. `surface`는 모두 채워져 있다.
- `hook.type`: 분위기 11, 액션 4. 지시문이 허용한 "질문형, 반전 선언, 인용구, 기타"는 한 번도 나오지 않았다.
- `ending`: 15건 모두 클리프행어.
- `twist.position_pct`: 13건에 값이 있고 2건은 null. 값은 47, 47, 62, 68, 69, 73, 74, 86, 89, 91, 91, 95, 95(중앙값 74). `twist.at`은 "3:53"과 "08:56"처럼 자릿수 표기가 섞여 있다.
- `beats`: 영상마다 6~10개. 유형 합계는 승 23, 전 20, 기 19, 결 15, 훅 14, 버튼 14. 정해진 값 안.
- `tropes`: 48종. enemies_to_lovers 5, hurt_comfort 5, forced_proximity 4, fated_lovers 3, opposites_attract 2, forbidden_love 2, office_romance 2, 나머지 41종은 1회. 같은 뜻의 다른 표기가 보인다: forced_proximity / proximity_trope / close_quarters, mob_romance / mafia_romance / gangster_romance / mafia_or_underworld, secret_romance / secret_affair, unresolved_sexual_tension / sexual_tension. 트로프가 아닌 값도 있다: back_hug, desperate_plea, caught_in_the_act(장면), height_difference(외형), historical_bl, zombie_apocalypse, guideverse(세계관), angst(분위기).
- `world.taboo_or_obstacle`과 `relationship.obstacle`은 한두 문장의 긴 글이다. 예: "양반과 노비(머슴) 사이의 금지된 동성애와 가문 간의 정략혼", "가문이 추진하는 강제 정략혼과 신분의 차이로 인한 질투 및 오해". 하나의 값에 장애물이 두세 개 들어 있다.
- 표본(IT'S ME, 272초): world.type "현대 느와르", 공 "냉혈공", 수 "미인수", hook.type "분위기", hook.line "It's me.", twist 3:53(86%), ending "클리프행어".

### Inferences

정리하는 방법(제안)
- 원래 값은 그대로 두고, 정리한 값을 새 항목으로 덧붙인다(예: `world.type_raw`는 그대로, `world.era`·`world.genre`·`world.verse`를 추가). 원 응답도 `data/raw/gemini/`에 남아 있으므로 언제든 다시 만들 수 있다.
- `world.type` → 축 세 개로 쪼갠다: 시대(현대, 사극·시대, 미래), 장르·무대(학원, 오피스, 느와르·조직, 스포츠, 연예계, 궁정, 판타지, SF), 규칙 세계관(없음, 오메가버스, 가이드버스, 아포칼립스, 회귀·환생). 지금의 9가지 표기는 빗금으로 자르고 사전 20줄로 대응시키면 된다.
- `characters[].type` → 쉼표로 잘라 목록으로 만들고, 각 값을 리디의 인물(공) 32개·인물(수) 37개에 대응시킨다. 대응이 없는 값은 "신분·직업"(황태자, 머슴, 도련님, 망국 왕자, 회사원)과 "상황"(시한부, 복수)으로 따로 뽑는다. 즉 유형 칸을 "성격 유형(리디 키워드)" + "신분·직업" + "상황"으로 나눈다.
- `tropes` → 기준 목록(romance-trope-taxonomy의 slug 116종 + BL 추가분)에 대응시키고, 장면·외형·세계관·분위기 값은 각각 다른 칸으로 보낸다.
- `obstacle`·`taboo_or_obstacle` → 긴 글을 "장애물 유형" 닫힌 목록으로 분류한다. 15건에서 보이는 유형은 신분 차이, 정략혼, 조직의 위협, 오해, 과거의 상처·트라우마, 경쟁 관계, 유사 가족(의붓형제), 기억 문제, 생존 위협이다. 유형 10~15개면 덮일 것으로 보인다(15건만 본 추정).
- `twist.at` → "분:초"를 초로 바꿔 `duration_sec`로 나눈 값과 `position_pct`가 맞는지 스크립트로 확인한다.
- 건수가 수백 건이 되면 정리를 사전으로만 하기 어렵다. 그때는 (가) 값들을 모아 고유 값 목록을 만들고 (나) LLM에 "이 고유 값들을 아래 기준 목록에 대응시켜라"를 한 번 호출하는 방식이 싸다. 고유 값이 수백 개여도 호출 몇 번이면 된다.
- 더 근본적인 방법은 지시문을 고치는 것이다. `world`를 축별 항목으로 나누고, `type`과 `tropes`에 허용 값 목록을 주고, "목록에 없으면 `other:` 뒤에 자유롭게 적는다"는 규칙을 넣으면 정리 작업이 크게 줄어든다. 다만 배치가 실행 중이므로 지금 바꾸면 앞뒤 기록의 형식이 달라진다. 이미 추출한 기록은 원 응답이 아니라 영상을 다시 넣어야 하므로(하루 8시간 한도 소모), 지시문 변경보다 "사후 대응" 쪽이 당장은 안전하다.

칸이 갈리지 않는 문제
- `ending`이 전부 "클리프행어"인 것은 표본이 시리즈물의 한 회차이기 때문으로 보인다. 결말 칸의 선택지는 `youtube_story`에서 나오지 않는다. 대신 "회차의 끝맺음 방식"(`last_shot`)을 유형화하는 편이 쓸모 있다. 작품 전체의 결말은 AO3 결말 태그와 `syosetu` 결말 키워드에서 가져와야 한다.
- `hook.type`이 "분위기"와 "액션" 둘뿐인 것은 지시문의 분류가 실제 영상을 잘 가르지 못한다는 뜻일 수 있다. 훅 칸의 선택지는 `hook.first_3_seconds`와 `hook.line`의 글을 다시 유형화해서 만들어야 한다(예: 인물 클로즈업, 대치 장면, 일상 장면, 첫 대사의 종류).

### Gaps
- 15건은 모두 한국어 시리즈 묶음이다. 영어 장편과 중국어 숏폼의 기록이 쌓이면 분포가 달라질 것이다. 파일이 계속 늘어나고 있으므로 위 수치는 12월 17일 12시 20분의 상태다.
- Gemini가 적은 값이 실제 영상과 맞는지(정확도)는 영상을 보지 않아 확인하지 못했다.
- `data/adult/youtube_story.jsonl`은 아직 없다(성인 `youtube_videos`가 6건뿐이다).

---

## 6. `youtube_videos`의 제목에서 제목 패턴을 분리할 수 있는가, 영어 장편의 문장형 제목은 전제 선택지로 쓸 수 있는가

### Takeaway
한국어 시리즈 채널의 제목은 `작품명 | 회차 | 부제 | 장르 표시`가 구분 기호(`|`, 《》, [], EP.)로 나뉘어 있어 정규식으로 분리할 수 있다. 영어 낭독형 장편 1,127편의 제목은 대부분 "누가 무엇을 했는데, 그런데…" 꼴의 한 문장 전제여서 전제 선택지의 원료로 쓸 수 있지만, 그대로 쓰지 말고 구성 요소(인물 신분, 사건, 전환어, 반전)로 쪼개 써야 한다.

### Cited Findings
아래는 [youtube_videos.jsonl](/Users/conanconan/BL/data/records/youtube_videos.jsonl) 2,379건을 정규식으로 분류한 결과다(스크립트 `agg3.py`, `agg4.py`).

묶음별 특성
- en_longform 1,537건: 제목 길이 중앙값 87자, 영상 길이 중앙값 2,321초(약 39분), 조회수 중앙값 3,858.
- ko_series 807건: 제목 길이 중앙값 52자, 영상 길이 중앙값 51초, 조회수 중앙값 74,741.
- zh_short 35건: 제목 길이 중앙값 46자, 영상 길이 중앙값 196초, 조회수 중앙값 74,316.
- 채널 수: 영어 장편 16개(DramaNova 219, Omegaverse Tales Studio 215, Halo Verse 176, Twisted BL Tales 161, Veynora 109, Midnight Love Stories 104, Sweet Kiss Drama 102, Yoryn Author 100 등), 한국어 시리즈 20개(lulalula BL 161, BELLSCENE 98, ODD:ONE STUDIO 75, Nocturne 67, Late Blue Night 58, CLIFF STUDIO 49 등), 중국어 1개(Lin Jiashu 35).

한국어 시리즈의 제목 패턴(807건, 정규식 분류)
- 괄호 작품명 + 회차 + `|`: 136건. 예: 「《OUT OF LINE》 아웃 오브 라인 | EP.04 BORDERLINE | BL AI Drama」.
- `|` + 해시태그: 115건. 예: 「넌 무슨 샤워를 한 시간 하냐 | Brake ONE | AI BL Drama #aibl #brakeone」(대사형 부제 + 작품명).
- 괄호 작품명 + `|`: 105건. 예: 「《CALL MY BLUFF》 미친놈이 취향이었다 | Turns Out, Crazy Is My Type | BL AI Drama」(한국어 부제 + 영어 부제).
- 회차 + `|`: 93건. 예: 「Brake ONE 브레이크 원 | EP. 07 Home | AI BL Drama」(한 단어 부제).
- `|`만: 84건. 해시태그만: 78건. 그 밖의 조합 190여 건.
- 쇼츠 하이라이트 제목은 "조회수 자랑 + 장면 설명 + 인용 대사 + [작품명] 회차 하이라이트" 꼴이다. 예: 「100만 명 숨멎게 만든 역대급 백허그 "돌아서지 마라..."😭💙 [침향] 6화 하이라이트」.
- 문장형 줄거리 제목도 있다. 예: 「[앨리스] 죽이려던 애를 지키게 됐다」, 「[EP.1] 시한부 황태자가 집착합니다」, 「도망친 개｜EP.01 비 오는 밤, 남자를 주웠다.」.

영어 장편의 제목 패턴(en_longform 1,537건, 정규식 분류)
- 구분 기호 없는 긴 문장: 554건. 예: "I Was a Ruthless Enigma Until My Omega Made Me Adopt 27 Cats and Gave Me a Baby!".
- 괄호 표시(`[BL]`, `【FULL】`, `[P1/2]`, `[EP1/2]`) + 문장: 240건 + 해시태그까지 붙은 것 232건. 예: "【FULL】He Was Paid to Seduce an Alpha… Then Fell for Him! #fyp #BL".
- 해시태그만 붙은 짧은 문장: 209건(주로 쇼츠).
- 작품명 — Episode N | 장르 설명: 95건. 예: "No One Plays Fair — Episode 10 | An Omegaverse BL (Boys' Love) Cinematic Adaptation".

`video_type`이 longform인 영어 영상 1,127편의 제목 분석
- 제목에 든 단어(영상 수 기준): alpha 521 / omega 366 / full 213 / fyp 169 / pregnant 116 / mafia 104 / abo 90 / years 86 / husband 85 / omegaverse 83 / ceo 73 / king 71 / married 57 / boss 56 / found 55 / billionaire 53 / heir 50 / rival 48 / enigma 44 / beta 44 / secret 44 / son 43 / everyone 41 / never 40 / chose 40 / baby 35 / saved 35 / brother 33 / prince 31 / cold 30 / transmigrated 27 / reborn 27 / dragon 25 / twins 21 / chubby 21 / fake 21 / vampire 20.
- 패턴이 들어간 영상 수: 줄임표·긴 줄표(…, —)로 문장을 끊는 제목 955편(85%), 전환어(until, but, then, unaware, now, instead) 693편(61%), omega·alpha·enigma 648편(57%), 1인칭(I, My로 시작) 456편(40%), mafia·ceo·billionaire·king·prince·boss·heir 381편(34%), baby·pregnant·child·son·twins 123편(11%).
- 조회수 상위 12편 가운데 6편은 DD FILM AI 채널의 "작품명 - 부제 - ENGLISH SUB FULL MOVIES" 꼴이며 제목에 여주인공 표현(Heiress, Maid, Maiden, Daughter)이 있다. 조회수 상위의 BL 문장형 제목은 "He broke his Alpha's heart after 7 years but their baby united them"(638,394), "He drowns saving a boy and wakes up as a mate to Alpha panther"(533,631), "I Pretended to Be a Weak C-Rank Omega—Until the Most Powerful Alpha Discovered My S-Rank Secret!"(397,637), "I Became the Nanny of a Haunted Mansion—Now the Billionaire Heir Is Obsessed With Me!"(359,852)이다.

### Inferences
- 제목 패턴 칸의 선택지는 한국어 시리즈에서 다음처럼 뽑을 수 있다: (가) 본편 = `《작품명》 한글 표기 | EP.NN 한 단어 부제 | 장르 표시`, (나) 본편 = `[EP.N] 문장형 줄거리 제목`, (다) 쇼츠 = `대사 한 줄 | 작품명 | 장르 표시 #해시태그`, (라) 하이라이트 = `숫자 자랑 + 장면 + "인용 대사" [작품명] N화 하이라이트`, (마) 이중 언어 부제 = `한국어 부제 | English subtitle`. 분리는 `|`·`｜`로 자른 뒤 조각마다 "작품명(같은 채널에서 반복되는 조각)", "회차(EP·화·Part + 숫자)", "장르 표시(BL, AI, Drama가 든 조각)", "해시태그", "나머지 = 부제"로 규칙 분류하면 된다. 작품명은 채널별로 가장 자주 반복되는 조각을 세면 자동으로 잡힌다.
- 영어 장편의 문장형 제목은 전제의 틀을 잘 드러낸다. 가장 흔한 틀은 "[1인칭 또는 He] + [신분: omega, alpha, mafia, CEO, king] + [사건] + [전환어 until/but/—] + [뒤집힘]"이다. 전제 칸의 선택지로 쓰려면 제목을 통째로 넣지 말고 "주인공의 처지 / 사건 / 전환어 / 뒤집힌 결과"로 쪼갠 뒤 유형화해야 한다. 이유는 세 가지다. 첫째, 남의 영상 제목을 그대로 쓰면 베끼기가 된다. 둘째, 1,127편 가운데 57%가 오메가버스여서 그대로 쓰면 세계관이 한쪽으로 쏠린다. 셋째, 일부 채널은 같은 틀의 제목을 대량으로 찍어 내므로(DramaNova 219, Omegaverse Tales Studio 215) 빈도가 곧 인기는 아니다.
- 이 장편들의 조회수 중앙값은 3,858로, 한국어 시리즈(74,741)의 20분의 1이다. 따라서 "많이 쓰인 틀"이 아니라 "조회수가 높았던 틀"을 골라야 한다. 채널마다 구독자 규모가 다르므로 조회수를 채널 중앙값으로 나눈 값(채널 안에서의 상대 성과)을 근거로 쓰는 편이 공정하다.
- `bl_hint`가 false인 영상과 DD FILM AI처럼 BL이 아닌 것으로 보이는 채널은 집계에서 빼야 한다. 조회수 상위가 그런 영상으로 채워져 있다.
- 4분 본편과 30초 트레일러라는 목표 형식에는 한국어 시리즈의 제목 방식이 맞고, 영어 장편의 문장형 제목은 "트레일러의 첫 자막"이나 "로그라인" 칸의 재료로 더 알맞다.

### Gaps
- 정규식 분류는 조사자가 급히 만든 것이라 경계가 거칠다(예: 9단어 이상이면 문장형으로 봄). 패턴별 건수는 대략의 크기로 읽어야 한다.
- 제목 틀과 조회수의 관계(어떤 틀이 채널 평균보다 잘 나왔는가)는 계산하지 않았다.
- DD FILM AI 채널이 BL 채널인지는 제목만 보고 판단했고 영상은 확인하지 않았다.
- 영상 설명(`description`)과 `tags`는 분석하지 않았다.

---

## 7. 캐릭터 카드에서 캐릭터 칸의 값을 뽑는 현실적인 방법, 규칙 기반과 LLM 기반의 비용과 정확도

### Takeaway
카드의 고정 태그에는 직업·성격이 없고 `personality` 항목은 전부 비어 있어, 값은 `description`의 자유 글에서 뽑아야 한다. 규칙 기반은 단어 빈도를 세는 데까지만 쓸 수 있고, "겉모습과 속마음의 대비" 같은 값은 LLM이 필요하다. BL 표시 카드 6,076건을 저가 모델로 처리하는 비용은 1~4달러 수준으로 추정되며, 남성 카드 9만여 건을 다 돌려도 저가 모델 배치로 10~20달러 수준이다(토큰 수는 글자 수에서 환산한 추정).

### Cited Findings

카드 자료의 상태 — [jaicards_bl.jsonl](/Users/conanconan/BL/data/records/jaicards_bl.jsonl) 외 5개 파일 직접 집계
- `personality` 항목이 채워진 카드는 jaicards 네 파일에서 0건이다. `description`은 전부 채워져 있고 길이 중앙값은 일반 BL 661자, 성인 BL 1,667자, 일반 male 513자, 성인 male 1,115자다. `scenario`는 70~83%에 있고 중앙값 79~139자다.
- jaicards의 태그는 고정 목록 37~45종이며 직업이나 성격을 나타내는 것은 Royalty, Detective, Villain, Hero, Dominant, Submissive 정도다.
- 일반 등급의 BL·male 카드 8,906건에 간단한 규칙을 적용한 결과: 본문에 `Occupation:`, `Personality:`, `Appearance:`, `Age:` 같은 항목 이름이 있는 "반쯤 구조화된" 카드는 2,451건(28%)이다.
- 같은 8,906건에서 직업·유형 단어가 본문에 나오는 카드 수: student 396 / boyfriend 303 / demon 300 / god 280 / king 261 / boss 202 / husband 201 / soldier 192 / police 167 / teacher 157 / prince 156 / bully 148 / angel 144 / rival 141 / doctor 132 / gang 131 / yandere 128 / tsundere 126 / mafia 122 / detective 113 / vampire 108 / CEO 93 / knight 86 / roommate 78 / assassin 66 / professor 63 / bodyguard 56 / childhood friend 48 / alpha 42 / butler 39 / idol 37.
- 글자 수 합계(description은 3,000자, scenario는 800자에서 자른 경우): 일반 BL 364건 50만 자, 성인 BL 5,712건 1,059만 자, 일반 male 8,542건 1,064만 자, 성인 male 83,450건 1억 3,395만 자. 자르지 않은 전체(description + scenario + first_mes)는 각각 94만, 1,949만, 1,939만, 2억 4,411만 자다.
- 카드의 `url`은 모두 데이터셋 주소 하나이며 카드별 원문 주소는 없다. README에 따르면 실존 인물 카드는 처리 단계에서 제외되었다 — [downloads/README](/Users/conanconan/BL/data/downloads/README.md)

LLM 단가(2026년 12월, 공식 요금 문서)
- Claude Haiku 5.5(입력 10만 토큰 이하): 입력 100만 토큰당 0.10달러, 출력 0.50달러. 배치 API는 입력 0.05달러, 출력 0.25달러 — [Claude 요금 문서](https://platform.claude.com/docs/en/about-claude/pricing)
- Claude Haiku 4.5: 입력 1달러, 출력 5달러. 배치 0.50달러 / 2.50달러 — [Claude 요금 문서](https://platform.claude.com/docs/en/about-claude/pricing)
- Claude Sonnet 5.5: 입력 2달러, 출력 10달러. 배치 1달러 / 5달러 — [Claude 요금 문서](https://platform.claude.com/docs/en/about-claude/pricing)
- Claude 배치 API는 입력과 출력 모두 50% 할인이며 프롬프트 캐싱 할인과 함께 적용할 수 있다. 캐시 읽기는 대부분의 모델에서 기본 입력 단가의 0.1배다 — [Claude 요금 문서](https://platform.claude.com/docs/en/about-claude/pricing)
- Claude API에는 무료 등급이나 무료 크레딧이 없고 최소 구매액은 5달러다. Claude 4.7 이후 모델은 새 토크나이저를 써서 같은 글에 토큰이 약 30% 더 나온다 — [Claude 요금 문서](https://platform.claude.com/docs/en/about-claude/pricing)
- Gemini 2.5 Flash-Lite: 무료 등급 있음. 유료는 입력 0.10달러, 출력 0.40달러. 배치 0.05달러 / 0.20달러 — [Gemini 요금 문서](https://aistudio.google.com/docs/pricing)
- Gemini 3.1 Flash-Lite: 무료 등급 있음. 유료 입력 0.25달러, 출력 1.50달러. 배치 0.125달러 / 0.75달러 — [Gemini 요금 문서](https://aistudio.google.com/docs/pricing)
- Gemini 3.5 Flash-Lite: 무료 등급 있음. 유료 입력 0.30달러, 출력 2.50달러. 배치 0.15달러 / 1.25달러 — [Gemini 요금 문서](https://aistudio.google.com/docs/pricing)
- Gemini 3.8 Flash(현재 프로젝트가 쓰는 모델): 무료 등급 있음. 유료 입력 0.75달러, 출력 3.75달러(2026년 12월 31일까지의 가격이며 2027년 1월 1일에 두 배가 된다고 적혀 있다). 배치 0.375달러 / 1.875달러 — [Gemini 요금 문서](https://aistudio.google.com/docs/pricing)
- Gemini의 무료 등급 한도(분당·일당 요청 수)는 공식 한도 문서에 글자 모델별 숫자가 나와 있지 않다. 문서는 한도가 프로젝트별이고 바뀔 수 있으며 AI Studio의 한도 화면(aistudio.google.com/rate-limit)에서 확인하라고 안내한다. 배치 API의 한도 표는 유료 1등급부터 시작한다 — [Gemini 한도 문서](https://aistudio.google.com/docs/rate-limits)

### Inferences

방법 비교
- 규칙 기반(정규식, 단어 사전): 비용 0, 몇 초면 끝난다. 할 수 있는 일은 (가) 28%의 반쯤 구조화된 카드에서 `Occupation:`·`Age:` 뒤의 값을 잘라 내기 (나) 직업·유형 단어의 등장 횟수 세기다. 한계가 뚜렷하다. "student"가 캐릭터의 직업인지 상대역({{user}})의 직업인지 가릴 수 없고, "god"·"king"·"boss"는 비유나 감탄사로도 쓰인다. 겉모습과 속마음의 대비, 결핍, 비밀 같은 값은 단어로 잡히지 않는다. 직업 칸의 "후보 단어 목록과 대략의 순위"를 얻는 용도로만 믿을 만하다(정확도를 수치로 재지는 않았다).
- LLM 기반: 카드 한 장을 넣고 `{occupation, status_or_class, personality_traits[], surface, inner, want, lack, secret, relation_to_user, setting, is_original_character}`를 JSON으로 받는다. `youtube_story.characters`와 같은 항목 이름(surface, want, lack, secret)을 쓰면 두 자료가 한 칸에서 합쳐진다. 이런 정보 추출은 저가 모델로도 충분할 가능성이 높지만, 100건을 먼저 돌려 사람이 확인해 봐야 한다(정확도는 재지 않았다).
- 권장 순서: (1) 규칙으로 걸러내기 — 원작이 있는 캐릭터를 빼고 `OC` 태그가 있는 카드만 남긴다(일반 BL 114건, 성인 BL 1,995건). 원작 캐릭터 카드는 남의 캐릭터 설정이라 선택지 원료로 맞지 않는다. (2) `chat_count`가 높은 순으로 정렬해 상위부터 처리한다. (3) LLM 추출. (4) 추출된 자유 글 값(직업, 성격 단어)을 다시 집계하고 대표 값으로 묶는다(8번 질문).

비용 추정(조사자의 계산이며 토큰 수는 환산값이다)
- 가정: 영어 글 4자를 1토큰으로 환산, 카드마다 지시문 500토큰, 출력 250토큰. 새 토크나이저 모델은 30% 더 든다.
- BL 표시 카드 전체 6,076건(일반 364 + 성인 5,712): 본문 약 280만 토큰 + 지시문 300만 토큰 = 입력 약 600만, 출력 약 150만 토큰.
  - Claude Haiku 5.5: 0.6 + 0.75 = 약 1.4달러(배치 약 0.7달러, 토크나이저 차이를 감안하면 1~2달러).
  - Gemini 2.5 Flash-Lite: 0.6 + 0.6 = 약 1.2달러(배치 약 0.6달러).
  - Gemini 3.1 Flash-Lite: 1.5 + 2.25 = 약 3.8달러.
  - Gemini 3.8 Flash: 4.5 + 5.6 = 약 10달러(1월부터는 약 20달러).
  - Claude Haiku 4.5: 6 + 7.5 = 약 13.5달러.
- OC 카드만(약 2,100건): 위 금액의 약 3분의 1.
- 남성 카드 전체 91,992건(일반 8,542 + 성인 83,450): 입력 약 8,200만, 출력 약 2,300만 토큰. Claude Haiku 5.5 약 20달러(배치 약 10달러), Gemini 2.5 Flash-Lite 약 17달러(배치 약 9달러), Gemini 3.8 Flash 약 150달러.
- 지시문을 카드 20장에 한 번만 붙이거나(묶음 처리) 프롬프트 캐싱을 쓰면 입력의 절반가량인 지시문 비용이 거의 사라진다.
- 무료 등급만으로 처리할 수 있는지는 한도 숫자를 확인하지 못해 단정할 수 없다. 프로젝트의 배치 스크립트가 유튜브 영상에 무료 등급을 쓰고 있으므로, 같은 키로 글 추출을 함께 돌리면 한도를 나눠 쓰게 될 수 있다(한도가 모델별인지 프로젝트 전체인지는 한도 화면에서 확인해야 한다).

품질 문제
- 성인 카드의 `description`에는 성적 설정이 섞여 있다. 추출 지시문에 "성적 내용은 옮기지 말고 직업, 성격, 관계, 배경만 적는다"를 넣어야 하며, 일부 모델은 성인 내용이 든 입력을 거부할 수 있다(거부율은 재지 않았다).
- 카드는 "상대역이 사용자"인 1대1 역할극용이어서 공·수의 짝이 아니라 캐릭터 한 명의 설정만 있다. 공 캐릭터 칸의 재료(Dominant 태그 카드)와 수 캐릭터 칸의 재료(Submissive 태그 카드)를 따로 뽑을 수는 있다. 일반 BL은 Dominant 130 / Submissive 56, 성인 BL은 Dominant 3,195 / Submissive 1,776이다.
- `bl_marker`가 text인 카드(BL 카드의 약 85%)는 본문에 남남 표현이 있다는 이유로 분류된 것이라 BL 카드가 아닌 것이 섞여 있을 수 있다.
- 데이터는 2024년 2월 묶음이라 최근 유행은 반영되지 않는다.

### Gaps
- LLM 추출을 실제로 돌려 보지 않았다(API 호출 금지). 저가 모델의 추출 정확도, 성인 입력에 대한 거부율, 카드 한 장의 실제 토큰 수는 모두 재지 않은 값이다.
- Gemini 무료 등급의 글자 모델 한도(분당·일당 요청 수)는 공식 문서에서 숫자를 찾지 못했다. AI Studio의 한도 화면은 로그인이 필요해 확인하지 못했다.
- Gemini 요금 페이지는 길어서 앞 10만 자만 읽었다. 임베딩 모델의 단가는 읽은 범위에 없었다.
- 규칙 기반 추출의 정확도(예: "student"가 캐릭터 본인의 직업인 비율)는 표본 검수를 하지 않아 수치가 없다.

---

## 8. 자유 태그를 정리된 선택지 목록으로 바꾸는 일반적인 방법과 이 프로젝트에 맞는 방법

### Takeaway
이 프로젝트에서 정리할 대상은 "빈도 문턱을 넘은 고유 태그"이며 자료를 다 합쳐도 수천 종이다. 이 규모에서는 임베딩 군집화보다 "기준 목록을 먼저 정하고(리디 + 트로프 분류), 규칙으로 표기를 정리한 뒤, LLM이 고유 태그를 기준 목록에 대응시키고, 사람이 표를 검수하는" 방식이 가장 싸고 결과를 통제하기 쉽다.

### Cited Findings
- AO3의 태그 정리(랭글링)는 대표 태그 하나에 같은 뜻의 태그들을 동의어로 붙이는 방식이다. 대표 태그만 자동 완성과 필터에 나타나고, 동의어에는 철자 변형과 줄임·늘임 표기가 포함된다 — [AO3 Wrangling Guidelines](https://archiveofourown.org/wrangling_guidelines/2)
- AO3는 뜻이 비슷하지만 같지는 않은 태그를 상위 태그(metatag)와 하위 태그(subtag)로 묶는다. 상위 태그로 거르면 하위 태그가 붙은 작품도 함께 나온다. 뜻이 여럿인 태그는 구분어를 붙여 나눈다 — [AO3 Wrangling Guidelines](https://archiveofourown.org/wrangling_guidelines/2)
- AO3의 정리자는 태그를 서로 잇기만 하고, 작성자가 작품에 붙인 태그 자체는 바꾸지 않는다 — [AO3 Wrangling Guidelines](https://archiveofourown.org/wrangling_guidelines/2)
- TnT-LLM(마이크로소프트, 2024년 3월 arXiv 공개)은 두 단계로 된 방법이다. 1단계에서 LLM이 자료를 읽으며 분류표를 만들고 여러 번 고쳐 쓰며, 2단계에서 LLM이 붙인 라벨로 가벼운 분류기를 학습시켜 대량 자료에 적용한다 — [arXiv 2403.12173](https://arxiv.org/abs/2403.12173v1), [Microsoft Research](https://www.microsoft.com/en-us/research/publication/tnt-llm-text-mining-at-scale-with-large-language-models/)
- BERTopic의 처리 순서는 임베딩(기본 모델은 sentence-transformers의 `all-MiniLM-L6-v2`, 다국어는 `paraphrase-multilingual-MiniLM-L12-v2`) → 차원 축소(UMAP) → 군집화(HDBSCAN) → 군집별 단어 빈도 → c-TF-IDF로 군집 대표 단어 뽑기이며, 마지막에 LLM으로 군집 이름을 다듬는 단계를 덧붙일 수 있다. HDBSCAN은 일부 문서를 어느 군집에도 넣지 않고 이상치로 남긴다 — [BERTopic 문서](https://maartengr.github.io/BERTopic/algorithm/algorithm.html)
- 로컬 집계로 본 정리 대상의 크기: AO3 표본 30만 건에서 100회 이상 쓰인 태그 1,530종(사용의 50.8%), 20회 이상 6,245종(62.3%). `syosetu` 20회 이상 606종, `syosetu_r18` 20회 이상 978종. `anilist` 356종, `mangadex` 73종, 트로프 분류 116종 + 33종 — [ao3_meta.jsonl](/Users/conanconan/BL/data/records/ao3_meta.jsonl), [syosetu.jsonl](/Users/conanconan/BL/data/records/syosetu.jsonl)

### Inferences

방법별 평가(이 프로젝트 기준)

| 방법 | 하는 일 | 이 프로젝트에서의 쓸모 | 비용 |
|---|---|---|---|
| 빈도 문턱 | 드물게 쓰인 태그를 버린다 | 가장 먼저 해야 한다. AO3는 1회짜리 태그가 86%다 | 0 |
| 표기 정리(규칙) | 대소문자, 전각·반각, 복수형, 띄어쓰기, 꼬리 글자 통일 | 필수. `年下攻め`/`年下攻`, `One Shot`/`Oneshot`, `Humor`/`Humour` | 0 |
| 꼴(패턴) 분해 | `Alternate Universe - X`, `X攻め`, `A×B`, `A to B`, `형용사 + 이름`을 정규식으로 쪼갠다 | 효과가 크다. 칸이 자동으로 정해진다 | 0 |
| 동의어 사전(손으로) | 같은 뜻의 표기를 대표 값에 붙인다 | 상위 200~300종까지는 손으로 해도 된다 | 사람 시간 |
| 기준 목록에 LLM 대응 | 고유 태그 목록을 주고 "기준 목록의 어느 항목인가, 없으면 새 항목"을 받는다 | 본 작업. 고유 태그 3,000~8,000종이면 호출 100회 안팎 | 1달러 미만(추정) |
| LLM으로 분류표 만들기(TnT-LLM식) | 기준 목록 없이 LLM이 분류표를 제안하고 고친다 | 기준 목록이 없는 칸(장애물 유형, 훅 유형, 반전 유형, 회차 끝맺음 유형)에 알맞다 | 낮음 |
| 임베딩 군집화(BERTopic식) | 벡터로 바꿔 비슷한 것끼리 자동으로 묶는다 | 짧은 태그에는 과하다. 긴 글(카드 설명, 줄거리, 영어 장편 제목)을 묶어 볼 때 쓸 만하다 | 새 패키지 설치 필요 |

- 임베딩 군집화를 1순위로 두지 않는 이유: (가) 태그는 두세 단어뿐이라 임베딩이 뜻보다 표면 단어에 끌린다. (나) 군집 수와 경계를 사람이 정하기 어렵고 이상치가 남는다. (다) 일본어·영어·한국어가 섞여 있어 다국어 모델이 필요하다. (라) `sentence-transformers`, `umap`, `hdbscan` 설치가 필요하다(이번 조사에서는 설치 금지였고, 설치 여부도 확인하지 않았다). (마) 결과가 "군집"이지 "칸"이 아니라서 어차피 사람이나 LLM이 이름과 칸을 붙여야 한다.
- 닫힌 목록이 이미 있는 칸(세계관, 공, 수, 관계, 트로프, 분위기)은 "대응" 문제이고, 닫힌 목록이 없는 칸(장애물, 반전, 훅, 회차 끝맺음, 전제의 틀)은 "분류표 만들기" 문제다. 앞의 것은 리디·트로프 분류에 대응시키고, 뒤의 것은 `youtube_story`의 긴 글 값 100~200건을 LLM에 주고 유형 10~15개를 제안받은 뒤 사람이 고쳐서 확정하는 방식이 맞다.

권장 처리 순서(제안)
1. 자료별로 태그 빈도표를 만든다(자료, 원래 태그, 건수, 대표 사례 3건의 주소와 인기 지표).
2. 제외 목록(형식·메타·사이트 표시·성적 내용·팬덤 고유)을 적용한다.
3. 표기를 정리하고 꼴을 분해한다. 정리 전 표기는 `aliases`로 남긴다.
4. 빈도 문턱을 적용한다(예: AO3 100회, syosetu 20회).
5. 기준 목록(리디 144개 + 만화 탭 고유 20여 개 + romance-trope-taxonomy 중 BL에 맞는 것)을 만들고 칸을 붙인다.
6. LLM으로 고유 태그를 기준 목록에 대응시킨다. 출력은 `{원래 태그, 대응 항목 또는 "새 항목", 칸, 확신 정도}`.
7. "새 항목" 가운데 건수가 큰 것을 사람이 보고 기준 목록에 추가한다(AO3의 대표 태그 승격과 같은 일).
8. 대응표를 파일로 저장하고(예: `data/options/tag_map.csv`), 선택지 목록은 이 표와 빈도표를 합쳐 다시 만든다. 원자료는 바꾸지 않는다(AO3 방식과 같다).

- 한 작품에 여러 태그가 붙는 자료(AO3, syosetu, anilist)는 대응표를 적용한 뒤에 동시 출현을 다시 세면 "기준 항목 × 기준 항목"의 어울림 점수표가 나온다. 조립 도구에서 "이 세계관을 고르면 잘 붙는 관계 트로프 상위 5개"를 보여 주는 데 쓸 수 있다.

### Gaps
- AO3가 자유 태그를 대표 태그로 올리는 구체적 기준(사용 횟수 문턱 등)은 추가 태그 지침 페이지가 HTTP 429로 막혀 확인하지 못했다. "서로 다른 이용자 세 명 이상이 쓰면 대표 태그로 만든다"는 규칙이 있다고 알려져 있으나 이번에 원문을 확인하지 못한 내용이다.
- 임베딩 군집화를 실제로 돌려 LLM 대응 방식과 결과를 비교하지는 않았다.
- LLM 대응의 정확도(잘못 대응되는 비율)는 재지 않았다.
- 한국어 폭소노미 정리 사례나 한국 웹소설 플랫폼의 태그 관리 방식에 관한 기술 자료는 찾아보지 않았다.

---

## 9. 리디의 BL 키워드 체계를 기준 목록으로 삼는 방식은 타당한가

### Takeaway
공·수 유형, 관계, 분위기 칸에는 타당하다. 리디 목록이 이 세 축을 한국어 이름으로, 사람이 고르기 좋은 개수(20~37개)로 이미 나눠 두었기 때문이다. 세계관과 줄거리 장치(트로프) 칸에는 부족해서 다른 자료로 넓혀야 하고, 장애물·반전·결말·훅·제목 칸은 리디에 대응하는 축이 없어 기준 목록을 새로 만들어야 한다.

### Cited Findings
- 리디 BL 소설 키워드는 6개 묶음 163개다: 장르 14, 관계 20, 인물(공) 32, 인물(수) 37, 소재 25, 분위기/기타 35. 분위기/기타 가운데 이야기와 관련된 것은 16개이고 19개는 판매·가격·평점 필터다. 이야기 관련 키워드는 144개다 — [기존 조사 노트](/Users/conanconan/BL/research_notes/BL%20스토리%20자료%20수집%20방법/genre_knowledge_sources.md), 원출처 [리디 BL 키워드 검색(소설)](https://ridibooks.com/keyword-finder/bl?set_id=15)
- 장르 14개: 가이드버스, 헌터물, 현대물, 시대물, SF/미래물, 동양풍, 서양풍, 판타지물, OO버스, 오메가버스, 추리/스릴러, 미스터리/오컬트, 학원/캠퍼스물, 궁정물 — [기존 조사 노트](/Users/conanconan/BL/research_notes/BL%20스토리%20자료%20수집%20방법/genre_knowledge_sources.md)
- 관계 20개: 소꿉친구, 친구>연인, 동거/배우자, 첫사랑, 재회물, 라이벌/열등감, 배틀연애, 애증, 하극상, 계약, 원나잇, 스폰서, 금단의관계, 사제관계, 신분차이, 나이차이, 다공일수, 서브공있음, 서브수있음, 리버스 — [기존 조사 노트](/Users/conanconan/BL/research_notes/BL%20스토리%20자료%20수집%20방법/genre_knowledge_sources.md)
- 소재 25개: 구원, 차원이동/영혼바뀜, 역키잡물, 대학생, 회귀물, 전생/환생, 초능력, 인외존재, 복수, 질투, 오해/착각, 감금, SM, 외국인, 왕족/귀족, 연예계, 조직/암흑가, 스포츠, 리맨물, 사내연애, 전문직물, 정치/사회/재벌, 할리킹, 게임물, 키잡물 — [기존 조사 노트](/Users/conanconan/BL/research_notes/BL%20스토리%20자료%20수집%20방법/genre_knowledge_sources.md)
- 분위기 12개: 코믹/개그물, 달달물, 삽질물, 일상물, 힐링물, 시리어스물, 피폐물, 사건물, 성장물, 잔잔물, 애절물, 하드코어 — [기존 조사 노트](/Users/conanconan/BL/research_notes/BL%20스토리%20자료%20수집%20방법/genre_knowledge_sources.md)
- 만화 탭에만 있는 인물 키워드: 공 쪽 난폭공, 반항공, 연상공, 평범공, 키작공, 헤테로공. 수 쪽 감자수, 공이었수, 능글수, 문란수, 반항수, 연하수, 햇살수. 소설 탭에는 "능력공", "수인물", "오피스물"이 없다 — [기존 조사 노트](/Users/conanconan/BL/research_notes/BL%20스토리%20자료%20수집%20방법/genre_knowledge_sources.md)
- 키워드마다 숫자 ID가 있고 주소로 드러난다(예: 연예계 2818, 키잡물 2828). 자동 수집 도구로는 HTTP 403이 났고 페이지에 공개 라이선스 표기는 없다 — [기존 조사 노트](/Users/conanconan/BL/research_notes/BL%20스토리%20자료%20수집%20방법/genre_knowledge_sources.md)
- 추출 지시문은 이미 `type`을 "한국 BL 용어로 짧게(예: 집착공, 다정공, 냉혈공, 상처수, 강수, 능력수)" 쓰라고 한다. 예시 여섯 개가 모두 리디 키워드다 — [12_gemini_extract.py](/Users/conanconan/BL/scripts/12_gemini_extract.py)
- `youtube_story` 15건의 캐릭터 유형 값 가운데 리디에 있는 것: 냉혈공, 미인수, 능글공, 까칠수, 상처공, 상처수, 단정수, 다정공, 강수, 능력수, 광공, 미인공, 다정수, 집착공, 냉혈수, 군림수(값은 "군림공"으로 적힘). 리디에 없는 것: 머슴공, 도련님수, 애절공, 오만공, 자존심수, 복수수, 느와르공, 구원수, 능력공, 직진공, 시한부공, 황태자공, 망국왕자수 — [youtube_story.jsonl](/Users/conanconan/BL/data/records/youtube_story.jsonl)
- `youtube_story`의 세계관 값 "현대 느와르", "현대 스포츠(모터스포츠)", "현대 오피스물/복수극"은 리디에서는 장르(현대물)와 소재(조직/암흑가, 스포츠, 리맨물, 복수)로 나뉘어 있다 — [youtube_story.jsonl](/Users/conanconan/BL/data/records/youtube_story.jsonl)

### Inferences

타당한 이유
- 사용자와 시청자의 언어다. 조립 도구의 화면에 나올 이름이 한국 독자가 실제로 쓰는 말이어야 하고, 리디 목록이 그 말을 이미 골라 두었다.
- 축이 조립 칸과 거의 일치한다. 장르 → 세계관, 인물(공) → 공 캐릭터, 인물(수) → 수 캐릭터, 관계 → 관계·트로프, 소재 → 세계관의 무대와 줄거리 재료, 분위기 → 분위기.
- 개수가 알맞다. 칸마다 14~37개는 화면에서 고르기 좋은 크기다. AO3처럼 수천 종이 아니다.
- Gemini 추출 결과가 이미 이 용어로 나오고 있어 대응 비용이 낮다.
- 키워드 ID로 리디 검색 주소를 만들 수 있어 "이 선택지의 한국 상업 작품 사례"로 바로 이어진다.

한계와 보완
- 리디의 "소재" 묶음은 성격이 다른 것이 섞여 있다. 무대(연예계, 조직/암흑가, 스포츠, 리맨물, 왕족/귀족), 줄거리 장치(회귀물, 전생/환생, 차원이동, 복수, 오해/착각, 감금, 구원), 인물 속성(대학생, 외국인, 인외존재)이다. 조립 도구에서는 소재 25개를 세계관의 무대, 줄거리 장치, 인물 속성으로 다시 나눠야 한다.
- 장르 14개만으로는 세계관 칸이 얇다. AO3의 `Alternate Universe - X`(20회 이상 233종)와 `anilist`의 Setting 태그(38종)에서 "꽃집, 카페, 타투 숍, 병원, 록 밴드, 해적, 인어, 뱀파이어, 좀비 아포칼립스, 기숙학교" 같은 구체적 무대를 하위 선택지로 붙여야 한다. 즉 리디 장르를 상위 분류로, 다른 자료의 세부 무대를 하위 항목으로 두는 2단 구조가 맞다(AO3의 상위·하위 태그 방식과 같다).
- 영어권 트로프(forced proximity, fake dating, only one bed, grumpy/sunshine, found family, slow burn, hurt/comfort)에 해당하는 리디 키워드가 없다. `youtube_story`의 `tropes`가 이 영어 이름으로 나오므로, 관계·트로프 칸은 "리디 관계 20개 + romance-trope-taxonomy의 관계 30종·장치 30종"을 합쳐 기준 목록으로 삼고 겹치는 것(친구>연인 = friends-to-lovers, 재회물 = second-chance, 신분차이 = class-divide, 나이차이 = age-gap, 계약 = contract-relationship, 소꿉친구 = childhood-friends, 금단의관계 = forbidden-love, 라이벌/열등감 = rivals-to-lovers)을 한 항목으로 묶어야 한다.
- 공·수 유형에 "신분·직업"이 섞여 있다(재벌공, 황제공, 재벌수). 영상에서는 신분이 화면에 바로 보이는 정보라 중요하므로, 성격 유형과 신분·직업을 따로 고르게 나누는 편이 낫다. `youtube_story`의 즉석 조어(머슴공, 황태자공, 망국왕자수, 도련님수)가 대부분 신분 표현이라는 점도 이를 뒷받침한다.
- 리디 목록은 소설 판매용 분류라서 영상 고유의 칸(훅, 반전 위치, 회차 끝맺음, 제목 패턴)에는 대응 축이 없다. 이 칸들은 `youtube_story`와 `youtube_videos`에서 분류표를 새로 만들어야 한다.
- 리디 목록은 성인 소설 시장을 포함한 분류여서 능욕공, 절륜공, SM, 감금, 하드코어처럼 유튜브에 올리기 어려운 항목이 있다. 선택지마다 "유튜브 사용 가능 여부" 표시를 붙여 걸러야 한다.
- 일본어·영어 자료에 많은데 리디에 없는 항목(체격 차이, 미남×평범 조합, 메리 배드 엔딩, 소울메이트 세계관, 연상공)은 "새 항목" 절차로 추가해야 한다. 기준 목록을 닫아 두지 말고, 다른 자료에서 건수가 큰 미대응 태그를 정기적으로 올리는 규칙이 필요하다.

### Gaps
- 리디 키워드별 작품 수(한국 시장에서의 빈도)는 수집되어 있지 않다. 따라서 리디 항목에는 "한국 상업 작품 건수" 근거를 붙일 수 없고, 다른 자료에서 대응된 건수만 붙는다.
- 리디 키워드 목록과 ID는 조사 노트에 글로만 있고 `data/` 아래에 파일로 저장되어 있지 않다. 기준 목록으로 쓰려면 먼저 CSV로 옮겨야 한다.
- 리디 목록을 기준으로 삼는 것의 이용약관상 문제(키워드 이름의 사용)는 확인하지 않았다. 기존 노트에도 약관은 확인하지 못했다고 적혀 있다.
- 다른 한국 플랫폼(카카오페이지, 봄툰, 포스타입 등)의 키워드 체계와 비교하지 않았다.

---

## 10. 선택지마다 "근거"를 붙이는 방법

### Takeaway
근거는 자료마다 붙일 수 있는 종류가 다르다. 건수는 모든 자료에서 나오지만, 인기 지표는 `syosetu`, `anilist`, 유튜브, `reddit_arctic`, 캐릭터 카드에만 있고 `ao3_meta`, `mangadex`, `wikipedia`에는 없다. 그래서 근거를 하나의 점수로 합치지 말고 "자료별 건수 + 대표 사례 3건(주소와 지표) + 함께 잘 나오는 선택지"의 묶음으로 보여 주는 편이 정직하다.

### Cited Findings

자료별로 붙일 수 있는 근거(모두 로컬 파일의 항목을 직접 확인)

| 자료 | 건수 | 대표 사례 주소 | 인기 지표 | 비고 |
|---|---|---|---|---|
| `syosetu` / `syosetu_r18` | 키워드가 붙은 작품 수 | `url`(작품별) | `global_point`, `fav_novel_cnt`, `all_hyoka_cnt`, `impression_cnt`, `review_cnt` | 점수 분포가 매우 치우침(일반 중앙값 8, 최댓값 252,208) |
| `anilist` | 태그가 붙은 작품 수(rank 문턱 적용) | `url`(작품별) | `popularity`, `average_score`, `favourites`, 태그별 `rank` | BL 전용이 아닌 작품이 섞임 |
| `mangadex` | 태그가 붙은 작품 수 | `url`(작품별) | 없음 | |
| `ao3_meta` | 태그가 붙은 작품 수 | `url`(작품별) | 없음(`words`, `chapters`, `published`만 있음) | 팬덤 수를 함께 세면 "얼마나 널리 쓰이는가"를 알 수 있음 |
| `wikipedia` | LLM 추출 뒤에만 셀 수 있음 | `url`, `revision_id` | 없음 | 문서가 있다는 것 자체가 인지도의 표시 |
| `reddit_arctic` | 제목·본문에 표현이 든 글 수 | `url`(글별) | `score`, `num_comments` | 수요(읽고 싶다는 요청)의 근거 |
| `youtube_videos` / `youtube_story` | 값이 붙은 영상 수 | `url`(영상별) | `views`, `likes`, `comments` | 목표 형식과 가장 가까운 근거 |
| 캐릭터 카드 | LLM 추출 뒤에만 셀 수 있음 | 데이터셋 주소 + `source_id`(카드별 주소 없음) | `chat_count`, `message_count`, chub은 `star_count` | 2024년 2월 묶음 |
| 트로프 분류 | `work_count` | `catalog_url`, `example_works[].url` | 없음 | 출판사 한 곳의 권수 |

- 모든 기록에 `url`, `collected_at`, `age_rating`이 있다고 README에 적혀 있고, 표본에서도 확인했다 — [README](/Users/conanconan/BL/data/README.md)
- 유튜브 기록에는 조회수를 가져온 시각 `stats_fetched_at`이 따로 있다 — [youtube_videos.jsonl](/Users/conanconan/BL/data/records/youtube_videos.jsonl)
- 묶음별 조회수 중앙값이 20배 차이 난다(한국어 시리즈 74,741, 영어 장편 3,858) — [youtube_videos.jsonl](/Users/conanconan/BL/data/records/youtube_videos.jsonl)
- AO3 표본에서 향상도 상위 쌍에는 특정 팬덤 전용 태그가 많았다(예: Voltron 인물 속성 쌍) — [ao3_meta.jsonl](/Users/conanconan/BL/data/records/ao3_meta.jsonl)
- 라이선스 표시: `ao3_meta`의 `dataset` 항목에 "CC BY-NC 4.0", `webnovelbench`에 "CC BY-NC-SA 4.0", `wikipedia`에 "CC BY-SA 4.0"과 `attribution`, 트로프 분류 두 종은 CC BY 4.0이라고 적혀 있다 — [ao3_meta.jsonl](/Users/conanconan/BL/data/records/ao3_meta.jsonl), [wikipedia.jsonl](/Users/conanconan/BL/data/records/wikipedia.jsonl), [romance-trope-taxonomy README](/Users/conanconan/BL/data/downloads/romance-trope-taxonomy/README.md)

### Inferences

선택지 한 건의 기록 형식(제안)

```
{
  "id": "top.obsessive",            // 기준 항목 ID
  "slot": "공 캐릭터",
  "label_ko": "집착공",
  "aliases": ["執着攻め", "執着攻", "執着", "独占欲", "Possessive <인물>", "possessive-hero", "obsessive-love"],
  "ridi_keyword": "집착공",          // 리디에 있으면 이름(ID는 목록을 파일로 만든 뒤 채움)
  "youtube_ok": true,
  "evidence": {
    "syosetu_r18": {"works": 3195, "median_point": …, "top": [{"title": …, "url": …, "global_point": …} ×3]},
    "ao3_meta":    {"works": 1027, "fandoms": …, "sample": "앞 30만 건"},
    "youtube_story": {"videos": 1, "top": [{"title": …, "url": …, "views": …}]},
    "reddit_arctic": {"posts": 123, "top": [{"title": …, "url": …, "score": …}]}
  },
  "goes_with": [{"id": "world.omegaverse", "lift": …, "n": …, "source": "syosetu_r18"}],
  "collected_through": "2026-12-17"
}
```
(위 숫자 가운데 3195 = 執着 2,120 + 執着攻め 1,075, 1027 = AO3의 Possessive, 123 = reddit 제목의 possessive는 이번 집계에서 나온 값이며, 같은 작품이 두 키워드를 함께 가진 경우를 빼지 않은 단순 합이다. 나머지 "…"는 채우지 않은 자리다.)

근거를 만들 때의 규칙(제안)
- 건수는 자료별로 따로 적는다. 자료마다 전체 크기가 달라(AO3 280만, syosetu 2만) 합치면 AO3가 다 덮는다. 화면에 한 줄로 보여 줄 때는 "그 자료 안에서의 비율"이나 "그 자료 안에서의 순위"로 바꿔 보여 준다.
- 대표 사례는 "그 선택지가 붙은 작품 가운데 인기 지표 상위 3건"으로 고른다. 인기 지표가 없는 자료(AO3)는 사례를 무작위로 고르거나 사례를 붙이지 않는다.
- 유튜브 근거는 조회수를 그대로 쓰지 말고 채널 중앙값 대비 배수로 바꾼다. 채널 규모 차이가 크기 때문이다.
- AO3 건수에는 "서로 다른 팬덤 수"를 함께 적는다. 한 팬덤에 몰린 태그는 창작용 선택지로서의 근거가 약하다.
- 동의어를 합친 건수는 작품 단위로 중복을 뺀 값이어야 한다(한 작품에 `執着`과 `執着攻め`가 함께 붙는 경우가 많을 것이다).
- 근거마다 등급(일반·성인)을 따로 적는다. 성인 자료에서만 건수가 큰 선택지는 유튜브용으로 쓸 때 주의 표시가 필요하다.
- 수요 근거(reddit 요청 글)와 공급 근거(작품 수)를 구분한다. "요청은 많은데 작품이 적은" 조합이 기획 기회일 수 있다.
- 근거가 `youtube_story`뿐인 선택지에는 "Gemini 추출값, 영상 N건"이라고 밝힌다. 추출값의 정확도를 확인하지 못했기 때문이다.
- 시점을 적는다. AO3 표본은 2017년에 치우쳐 있고, 카드는 2024년 2월 묶음이며, 유튜브 조회수는 `stats_fetched_at` 시점의 값이다.
- 조립 도구 화면에서는 선택지 옆에 근거를 짧게(예: "일본 웹소설 3,195편 · 영상 1편") 보여 주고, 누르면 대표 사례 3건의 링크가 열리는 2단 표시가 알맞다. 대표 사례 링크는 사용자가 원작을 직접 확인하는 통로가 된다.

라이선스와 표시
- AO3 메타데이터와 webnovelbench는 비영리 조건(NC)이 붙은 데이터셋으로 기록되어 있다. 건수 같은 집계값을 내부 도구의 근거로 쓰는 것과, 데이터 자체를 상업 영상 제작에 쓰는 것은 구분해서 판단해야 한다(법적 판단은 이 조사의 범위 밖이다).
- wikipedia와 트로프 분류는 출처 표시 조건이 있으므로 선택지 기록에 `attribution`을 남겨 두는 편이 안전하다.

### Gaps
- 위 기록 형식은 제안이며 실제로 선택지 파일을 만들어 보지는 않았다.
- 동의어를 합친 뒤 작품 단위로 중복을 뺀 건수는 계산하지 않았다(예시의 3,195는 단순 합이다).
- 태그가 붙은 작품의 인기 지표 중앙값(예: `執着攻め` 작품의 `global_point` 중앙값)은 계산하지 않았다. `syosetu`와 `anilist`에서는 바로 계산할 수 있다.
- 인기 지표와 선택지의 관계(어떤 선택지가 붙은 작품이 더 인기 있는가)는 분석하지 않았다. 작품의 길이·연재 기간 같은 교란 요인이 커서 단순 비교는 조심해야 한다.
- 비영리 조건 데이터셋의 집계값을 수익형 유튜브 채널의 기획에 쓰는 것이 조건에 맞는지는 확인하지 않았다.
