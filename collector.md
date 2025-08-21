# 논문자동수집시스템

## 수집사이트의 설정
API를 통해 무료로 의학논문과 인공지능 관련 논문을 수집할 수 있는 곳들을 대상으로 합니다.   
- PubMed
- CrossRef
- Europe PMC
- arXiv
- Semantic Scholar

지금은 Pubmed만 구현되어 있습니다.

## 수집전략
이 프로젝트는 매일 해당검색어로 스크리닝을 먼저 하고, 중복되지 않은 신규 서지정보가 검색되면 모든 정보를 다운로드 받고자 합니다.
- 중복의 기준은 PMID, DOI, author-year-title 조합입니다.


## PUbMewd 특이사항
- 로그인하여 발급받은 API 키를 이용하면 초당 10건의 조회가 가능합니다. 이를 알고리즘에 적용합니다.

### 논문 수집 워크플로우
1. load_collections
   - `search_collections.json` 파일에서 collection별 검색어(term) 로드
   - `collections` 테이블에 저장
   - 기본 저장 정책: overwrite (기존 데이터 덮어쓰기 + 변경 추적)
2. pubmed_esearch
   - `collections` term으로 회신받은 pmid를 `collection_pmid`에 저장
3. pmid_filter
   - `collection_pmid`에서 중복되지 않은 pmid를 `unique_pmid`에 저장
   - `unique_pmid`와 `papers` 테이블과 중복되지 않는 pmid 추출하여 `filtered_pmid`로 저장
4. pubmed_efetch
   - `filtered_pmid`로 전체서지정보 회신받아 `papers` 테이블에 저장
   - 전체서지정보와 papers 테이블 비교하여 중복을 제외하고 저장
   - 이때, pmid는 이미 중복을 검토했으므로 DOI, Title+Author+Year 중복 체크
5. pdf_downloader
   - papers 테이블에 저장된 정보를 이용하여 오픈 PDF 다운로드
   - 계층적 배치 처리: PMC → Unpaywall → arXiv → Europe PMC 순서
   - 비동기 처리로 대량 논문 고속 다운로드 지원
6. zotero_webapi
   - papers와 collection_pmid 조합으로 paper_collection 테이블 생성
   - 단일 아이템 + 다중 컬렉션 링크 방식으로 Zotero 업로드
   - PDF 첨부파일 자동 업로드 지원

### Collection 저장 정책
- Default: overwrite - 기존 데이터 덮어쓰기 + `updated_at` 갱신

### PDF 다운로드 전략

#### 대규모 처리 최적화 (수천개 논문 기준)
- 계층적 배치 처리: 소스별 일괄 처리로 API 효율성 극대화
- 비동기 처리: asyncio + aiohttp 기반 동시 다운로드
- 적응형 레이트 리미팅: 실시간 성공률 기반 배치 크기 조정
- 회로 차단기 패턴: 실패한 소스 자동 우회

### 다운로드 소스 우선순위
1. PMC Open Access (최우선)
   - PMCID 활용한 직접 다운로드
   - 성공률: 60-80%, 처리 대상: 전체 논문의 75%
   - URL: `https://www.ncbi.nlm.nih.gov/pmc/articles/{pmcid}/pdf/`

2. Unpaywall API (2차)
   - DOI 기반 오픈액세스 논문 탐지
   - 성공률: 50-70%, PMC 실패 논문 대상
   - API: `https://api.unpaywall.org/v2/{doi}`

3. arXiv 논문 (3차)
   - arXiv DOI 패턴 논문 처리 (`10.48550/arXiv.*`)
   - PDF URL: `https://arxiv.org/pdf/{arxiv_id}.pdf`

4. Europe PMC/기타 (보완)
   - 추가 소스를 통한 나머지 논문 처리


### Zotero 통합 전략

#### 다중 컬렉션 지원 방식
- 업계 표준: 단일 아이템 + 다중 컬렉션 링크
- 하나의 논문 = 하나의 Zotero 아이템
- 여러 컬렉션에 동일 아이템 링크
- PDF 첨부파일 단일 저장
