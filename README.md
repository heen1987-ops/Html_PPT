# Html_PPT

사업기획용 HTML PPT(가로형 / 세로형) 작성 스킬 모음.

## 구성
```
skills/business-plan-html-ppt/
├─ SKILL.md                  # 스킬 정의 (워크플로우·작성 규칙)
├─ templates/
│  ├─ landscape.html         # 가로형 16:9 (1920x1080), 키보드 이동·전체화면·인쇄
│  └─ portrait.html          # 세로형 A4 비율 (1080x1528), 스크롤·PDF 인쇄
└─ references/outline.md     # 사업기획서 표준 목차(12장) 및 목적별 가감
```

## 사용법
- Claude Code: `skills/business-plan-html-ppt` 폴더를 `~/.claude/skills/` (또는 프로젝트의 `.claude/skills/`)에 복사.
- Claude.ai: 폴더를 zip으로 압축해 Settings > Skills에서 업로드.
- 이후 "사업기획 PPT 가로형으로 만들어줘" / "세로형 기획서 HTML로" 처럼 요청.

템플릿은 외부 의존성 없는 단일 HTML이며 브라우저에서 바로 열린다. 가로형은 ←/→ 이동, `F` 전체화면, `P` 인쇄(PDF 저장).

## HTML 프레젠테이션 스킬 2종

| 스킬 | 용도 | 라이선스 |
| --- | --- | --- |
| [html-ppt](https://github.com/lewislulu/html-ppt-skill/tree/fd1629067909ff55b36b905476de4e5f26062a1f) | 테마·레이아웃·발표자 모드를 갖춘 HTML 덱 | MIT |
| [guizang-ppt-skill](https://github.com/op7418/guizang-ppt-skill/tree/93d21bf4a73a851907a6eb00acbf30618236667a) | 에디토리얼·스위스 그리드 기반 HTML 덱 | AGPL-3.0 |

두 스킬은 원본 커밋이 고정된 Git 서브모듈이며, 각각의 `SKILL.md`, 템플릿, 자산과 라이선스가 함께 내려옵니다.

```sh
git clone --recurse-submodules https://github.com/heen1987-ops/Html_PPT.git
```

이미 복제한 저장소에서는 `git submodule update --init --recursive`를 실행하세요. Codex에서 복제한 폴더를 프로젝트로 열면 두 스킬의 위치는 `.agents/skills/`입니다.
