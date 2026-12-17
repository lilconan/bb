// 내 선택지: 사용자가 채팅으로 준 자료에서 옮긴 선택지를 여기에 둔다. 수집 자료(options.js)와 섞지 않기 위한 파일이다.
// 뷰어에서는 "내 것" 칩이 붙는다. 뷰어 화면에서 직접 입력한 선택지는 여기가 아니라 각자의 '작업' 폴더에 저장된다.
//
// 형식: 칸 id 마다 선택지 목록을 적는다.
//   { label: "이름", desc: "한 줄 설명(없어도 됨)", from: "어디에서 온 것인지 메모(없어도 됨)", era: ["modern"](없어도 됨), rare: true(없어도 됨) }
//   era: 이 선택지가 어울리는 시대 틀의 목록(신분·직업, 무대, 특수 설정, 붙여 놓는 장치에 쓴다). 적지 않으면 모든 틀에 어울리는 것으로 본다.
//   시대·장르 틀(era 칸)에 새 틀을 넣을 때는 like 를 적는다: 궁합을 계산할 때 따를 기존 틀 하나.
//     like: "modern" | "campus" | "noir" | "joseon" | "west" | "sf" | "apoc"  (적지 않으면 modern 을 따른다)
// 칸 id: era, stage, special, top_nature, top_attitude, top_role, bot_nature, bot_attitude, bot_role,
//        start, adhesion, obstacle, frame, tone, inner, arc_owner, twist, motif, rival, ally, blocker
window.MY = {
};
