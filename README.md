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
