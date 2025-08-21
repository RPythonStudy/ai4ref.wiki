# AI4REF 프로젝트 개요

## 목적
생성형 인공지능, R/Python 및 PostgreSQL 등 오픈소스 도구를 활용하여, 의학연구 논문작성 전 과정의 생산성 향상 및 자동화

## 방향성
- 자동화 + 필요시 수작업(Hybrid) 구조로 정확성과 생산성 동시 추구
- 단계별 기능은 개별 실행도, 연계 실행도 가능하도록 설계 (모듈화, 유연한 파이프라인)

## 전체 프로세스 및 단계별 개발 방향

### Collector
- 개발현황
    - 사용자 검색문구로 PubMed에서 서지정보 API 자동 수집
    - PDF 무료 다운로드
    - Zotero 서지관리 시스템에 자동 저장
- 개발방향
    - CrossRef, Europe PMC, arXiv, Semantic Scholar 확대예정
    - 사용자지정 검색문구 + generative AI 추천 검색문구 하이브리드 접근

### Preprocessor
- 개발현황: 미개발
- 개발방향
    - OpenAlex, Semantic Scholar, Europe PMC등 저널/논문/저자의 평가에 대한 정보와 연계
    - 수집된 논문의 품질평가로 다음단계에 진행여부 검토가능

### Summarizer
- 개발현황: 미개발
- 개발방향
    - AI 기반 논문 요약(구조적 요약: Abstract, Methods 등)

### Analyzer
- 개발현황: 미개발
- 개발방향
    - 메타분석
    - 질적평가(Risk of Bias 등) 및 데이터 시각화
    - 분석 결과 해설문 생성

### Reviewer/Editor
- 개발현황: 미개발
- 개발방향
    - AI 결과물의 사용자 피드백 및 수작업 검수
    - fact-check, 중복/오류/오해 수정
    - (필요시) AI ↔ 사용자 상호작용 반복 (human-in-the-loop)

### Exporter
- 개발현황: 미개발
- 개발방향
    - 결과물의 다양한 포맷(Word, LaTeX, Markdown, .qmd 등) 자동 변환
    - 참고문헌 자동 포맷팅 및 논문 초안 자동 생성
