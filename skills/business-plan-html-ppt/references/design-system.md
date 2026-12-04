# 디자인 시스템 · 공개 스킬 반영 기준

템플릿(`landscape.html`, `portrait.html`)은 아래 외부 자료의 **개념**만 반영한다. 코드·문구는 복사하지 않는다(html-ppt는 MIT, guizang-ppt-skill은 AGPL-3.0). 원본은 `.agents/skills/`에 있다.

## 반영 대응표

| 출처 | 가져온 개념 | 템플릿에서의 위치 |
| --- | --- | --- |
| `.agents/skills/html-ppt` | 테마 = CSS 변수 한 벌, `T` 키 순환, 레이아웃 1종 = 페이지 유형 1종, 입장 효과 클래스, `<aside class="notes">` 발표 메모, `O` 개요 | `html[data-theme]`, `.reveal`, `.notes`, `#ovl` |
| `.agents/skills/guizang-ppt-skill` | 스타일 선택 질문, 서사 호(Hook→Context→Core→Shift→Ask), 챕터 막(`divider`), 데이터 대형 강조(`.stat`), 스위스 스타일의 고대비 단색, 슬라이드 목록 점프 | `.divider`, `.stat`, `swiss` 테마, 개요 보기 |
| make-slide (Corporate) | 네이비 + 주황 기업형 기본값 | `corporate` 테마 |
| getdeck startup-pitch | 클라인 블루 단색 강조, 큰 숫자·여백 위주, 종이색 배경 | `swiss`, `editorial` 테마 |
| ECC frontend-slides | 뷰포트 안에 한 장(스크롤 금지), `prefers-reduced-motion` 지원, 외부 의존 없음, 슬라이드가 넘치면 분할 | 전체 규칙 아래 |

## 테마 4종

| 값 | 용도 | 색 |
| --- | --- | --- |
| `corporate` (기본) | 정부·내부 보고, 일반 사업계획 | 남색 `#12285a` + 주황 `#e8590c` |
| `swiss` | 데이터·기술·IR | 흰색 + 클라인 블루 `#1f2be0` |
| `editorial` | 정책·브랜드 스토리 | 종이 `#f0ebde` + 잉크 + 적갈색 `#b53d2a` |
| `dark` | 어두운 발표장 | `#0f1117` + 청록 `#2dd4bf` |

`<html data-theme="…">`로 고정하거나 `T` 키로 바꾼다. 선택은 `localStorage`에 저장된다. 인쇄 시에도 현재 테마가 적용된다.

## 가로형 슬라이드 유형 (landscape.html)

표지 · 목차 · 요약 4칸 · 챕터 막 · 문제 KPI · 핵심 수치 한 장 · 솔루션(흐름+3기능) · 시장 규모(TAM/SAM/SOM) · 사업 모델 · 경쟁 비교표 · 서비스별 개선 대응표 · 로드맵 · 재무 막대 · 팀 · 리스크(영향도 배지) · 요청사항(금액+사용처).
필요 없는 유형은 지운다. 목적별 가감은 [outline.md](outline.md)를 따른다.

## 규칙

1. 한 장에 주장 하나. 제목은 결론 문장으로 쓴다.
2. 수치는 기준연도·출처를 붙이고, 없으면 `[확인 필요]`로 둔다. 템플릿의 `0`, `00%`는 모두 자리표시자다.
3. 슬라이드가 넘치면 글자를 줄이지 말고 장을 나눈다. 스크롤을 두지 않는다.
4. 발표 메모는 `<aside class="notes">`에 150~300자로 쓰고 `N` 키로 확인한다. 인쇄에는 나오지 않는다.
5. 서사 호: 문제(Hook) → 배경 → 해결·시장·모델(Core) → 차별화(Shift) → 요청(Ask).
6. 모션은 `.reveal`만 쓰고, `prefers-reduced-motion`에서는 끈다.
7. 새 색을 추가할 때는 `:root`와 테마 4종의 변수만 바꾸고 컴포넌트에 색을 직접 쓰지 않는다.

## 조작키 (가로형)

`← →` 이동 · `T` 테마 · `O` 개요(슬라이드 목록) · `N` 발표 메모 · `F` 전체화면 · `P` 인쇄 · `Home/End`
