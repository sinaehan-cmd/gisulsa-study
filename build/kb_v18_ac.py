# 12/11 저녁 저장 — 오늘 공부(DS ⑤ API·웹 서비스: SOAP · REST API · SOAP vs REST · OAS · API Gateway · JWT · APIM · 개방형 API · TAM)
#   + 12/10 22시 이후 MD 새 판(MEC 최종 압축 · 엣지 vs 클라우드 · 변형 비교)
#   근거: 2026-12-11_디지털서비스_클라우드네이티브·SOAP·REST API.md(02_정리MD) · 교재_20261211 · 12/10 MD 새 판 · 두음 탭 106~107행
#   클라우드 네이티브 성숙도는 낮에 카드(kb_cn_maturity) 들어감 → 그대로 둠
#   추가: OAS · API Gateway · JWT · APIM · APIM vs API Gateway · 개방형 API · 기술수용모델(TAM) · 엣지 vs 클라우드
#   보강: SOAP · REST · SOAP vs REST · MEC · 엣지 컴퓨팅
#   미확정 두음(포게저서 · 오·매자·플앱가 · 저·품·운 · 위지자·전관적)은 넣지 않음
# 매일 보강: 보강할 v18 개념 카드 0장 · warn 옛 기록 0장 → 대상 없음
import copy
from kb_v18_b import TOPICS_B
from kb_v18_d import TOPICS_D
from kb_v18_aa import TOPICS_AA_NEW

def _get(lst, cid):
    return copy.deepcopy(next(t for t in lst if t['id'] == cid))

_API = ['w141_api','w141_soap','w141_rest','w141_cmp_api']

TOPICS_AC_NEW = [
dict(id='kb_oas', new=True, imp='상', related=['w141_rest','kb_openapi','kb_apim'],
  subject='디지털서비스', fmt=3, title='OAS (OpenAPI Specification)', en='123회 정보관리 1교시 7번',
  defn='HTTP API 인터페이스를 언어 독립적으로 기술하는 표준 명세',
  kw='HTTP API · 언어 독립 · 표준 명세 · 기본정보(이름·버전·설명) · 서버(접속 주소) · 경로(URI·HTTP 메서드) · 요청(입력값·본문) · 응답(반환 데이터·상태 코드) · 보안(인증 방식) · 재사용(공통 스키마) · 문서 생성 · 호출 코드 생성 · 명세 기반 테스트 · Swagger UI',
  pair='OAS = 명세 표준 / Swagger UI = 명세 표시 도구 · Open API = 외부 공개 범위 / REST API = 설계 방식 · 기능이 아니라 명세 형식을 표준화',
  kb=[('흐름','명세 작성 → 문서·호출 코드 생성 → 명세 기반 테스트','사람과 프로그램이 함께 읽는 API 설명서'),
      ('기본정보 · 서버','이름·버전·설명 · 접속 주소',''),
      ('경로','URI · HTTP 메서드',''),
      ('요청 · 응답','입력값·본문 · 반환 데이터·상태 코드',''),
      ('보안·재사용','인증 방식 · 공통 스키마','')]),

dict(id='kb_apigw', new=True, imp='상', related=['w141_api','kb_apim','kb_cmp_apim_gw','kb_openapi','kb_jwt'],
  subject='디지털서비스', fmt=3, title='API Gateway', en='123회 정보관리 3교시',
  defn='API 요청에 대한 인증·인가, 트래픽 제어 및 라우팅을 수행하는 단일 진입점',
  kw='단일 진입점 · 인증·인가 · 호출량 제한 · 라우팅 · 메시지·프로토콜 변환 · 부하분산 · 모니터링(호출량·응답시간·오류) · 정책 적용 · L7 LB · TLS 복호화 · 서비스 메시 · 이중화 · 병목',
  pair='L7 LB = 부하분산·가용성 / Gateway = API 접근통제·트래픽 관리 (둘 다 HTTP 경로 라우팅 가능) · MSA = 업무 분리 / Gateway = 선택적 통합 관문 · 내부 통신은 서비스 메시·네트워크 정책으로 별도 통제',
  kb=[('흐름','클라이언트 → Gateway(정책 적용) → 업무 서비스 → 응답',''),
      ('인증·인가','신원·권한 확인',''),
      ('호출량 제한','과도한 호출 방지',''),
      ('라우팅','대상 서비스 전달',''),
      ('메시지·프로토콜 변환','요청·응답 형식 변환','지원 시'),
      ('부하분산','인스턴스 간 분산',''),
      ('모니터링','호출량 · 응답시간 · 오류',''),
      ('고려','이중화 · 병목','')]),

dict(id='kb_jwt', new=True, imp='상', related=['kb_apigw','w141_api'],
  subject='디지털서비스', fmt=3, title='JWT (JSON Web Token)', en='125회 정보관리 3교시',
  defn='당사자 간 클레임을 JSON으로 전달하는 표준 토큰 형식 (서명형은 무결성 검증 가능)',
  kw='클레임 · JSON · 표준 토큰 형식 · Header(유형·알고리즘) · Payload(발급자·사용자·대상·만료) · Signature(서명·위변조 검증) · 무상태 인증 · 자체 포함성 · 확장성 · 허용 알고리즘 · 신뢰 키 · 짧은 유효기간 · 키 교체 · 탈취·재사용 위험 · OAuth 2.0',
  pair='서명 = 무결성 / 암호화 = 기밀성 (서명형 JWT 내용은 읽을 수 있음) · JWT = 토큰 형식 / OAuth 2.0 = 권한 부여 체계',
  kb=[('흐름','인증·발급 → 요청에 토큰 첨부 → 서명·클레임 검증 → 자원 권한 확인','위변조 검증 가능한 디지털 출입증'),
      ('Header','유형 · 알고리즘',''),
      ('Payload','클레임','발급자 · 사용자 · 대상 · 만료'),
      ('Signature','서명 · 위변조 검증','서명형 JWT'),
      ('검증 ①','알고리즘','허용 알고리즘 · 신뢰 키'),
      ('검증 ②','문맥','발급자 · 대상 · 만료 · 용도'),
      ('운영','짧은 유효기간 · 키 교체 · 토큰 노출 방지','탈취·재사용 위험 대응')]),

dict(id='kb_apim', new=True, related=['kb_apigw','kb_cmp_apim_gw','kb_openapi','kb_oas'],
  subject='디지털서비스', fmt=3, title='APIM (API Management)', en='API 관리',
  defn='API의 설계부터 폐기까지 전 생명주기를 통합 관리하는 체계',
  kw='전 생명주기 · 설계 → 개발 → 배포 → 운영 → 폐기 · 개발자 포털 · 저장소(명세·버전) · API Gateway · 관제(통계·정책) · 등록·게시 · 버전 · 정책 · 이용 현황 · 과금 · 분석',
  pair='APIM = 전체 관리체계 (정책 수립·배포) / API Gateway = 요청 처리 관문 (정책 실행)',
  kb=[('생명주기','설계 → 개발 → 배포 → 운영 → 폐기',''),
      ('개발자 포털','검색 · 문서 · 이용 신청 · 키 발급 신청',''),
      ('저장소','명세 · 버전',''),
      ('Gateway','요청 처리',''),
      ('관제','통계 · 정책','')]),

dict(id='kb_cmp_apim_gw', new=True, related=['kb_apim','kb_apigw'],
  subject='디지털서비스', fmt=3, title='APIM vs API Gateway', en='비교',
  defn='APIM은 API 전 생명주기 관리체계, API Gateway는 호출 시 접근통제를 수행하는 요청 처리 관문',
  kw='목적 · 범위 · 시점 · 기능 · 운영 · 연계 · 전 생명주기 · 접근통제 · 정책 수립 · 정책 실행',
  pair='APIM 안에 Gateway가 들어감 (Gateway = APIM의 실행 부품)',
  cmp=['APIM','API Gateway'],
  kb=[('목적','전 생명주기 관리','API 접근통제'),
      ('범위','전체 관리체계','요청 처리 관문'),
      ('시점','설계~폐기','호출 시'),
      ('기능','등록·게시·버전·정책','인증·인가·라우팅'),
      ('운영','이용 현황·과금·분석','트래픽 제어·모니터링'),
      ('연계','정책 수립·배포','정책 실행')]),

dict(id='kb_openapi', new=True, related=['w141_api','kb_apigw','kb_apim','kb_oas','w141_cmp_api','kb_jwt'],
  subject='디지털서비스', fmt=3, title='개방형 API (Open API)', en='122회 정보관리 2교시 3번 · 134회 정보관리 4교시',
  defn='외부 개발자가 데이터 및 서비스 기능을 이용할 수 있도록 공개된 응용 프로그램 인터페이스',
  kw='외부 개발자 · 데이터·서비스 기능 · 공개 · 개발자 포털 · API Key·토큰 · API Gateway · 인증 서비스 · 저장소(OAS 명세·버전) · 업무 API · 운영 관제 · 개방성 · 상호운용성 · 재사용성 · 생산성(비용 절감) · 확장성 · 생태계 활성화',
  pair='개방형 ≠ 무료·무인증 · APIM = 전체 관리체계 / OAS = 표준 명세 / SOAP·REST = 통신 규약·설계 스타일 / JWT = 토큰 형식',
  kb=[('흐름','개발자 포털(명세 확인·이용 신청) → API Key/토큰 발급 → Gateway 정책 검증 → 업무 API → 응답',''),
      ('필요성 6','개방성 · 상호운용성 · 재사용성','생산성(비용 절감) · 확장성 · 생태계 활성화'),
      ('개발자 포털 · Gateway','검색·문서·이용 신청 · 인증·인가·호출량 제한·라우팅',''),
      ('인증 서비스 · 저장소','신원 확인·토큰 발급 · OAS 명세·버전','Key 검증은 Gateway 또는 인증 서비스 연계'),
      ('업무 API·데이터 · 운영 관제','서비스 제공·자원별 권한 검사 · 호출량·오류·이용 현황',''),
      ('122회 2교시 3번','정의·필요성 / 구성도 / SOAP·REST 비교 / SOAP 4요소','소문항 목차')]),

dict(id='kb_tam', new=True, imp='상', related=[],
  subject='디지털서비스', fmt=3, title='기술수용모델 (TAM)', en='Technology Acceptance Model · 133회 정보관리 1교시 6번',
  defn='지각된 유용성과 사용 용이성이 기술 수용 의도 및 실제 사용에 미치는 영향을 설명하는 모형',
  kw='지각된 유용성(성과 향상) · 지각된 사용 용이성(적은 노력) · 외부 요인(교육·UI·지원) · 사용 태도 · 사용 의도 · 실제 사용',
  pair='유용성 = 성과 / 용이성 = 노력 · 사용 의도 ≠ 실제 사용 · 모형 버전에 따라 태도 등 경로 차이 · TAM-SAM-SOM(시장 규모)과 다른 토픽',
  kb=[('흐름','외부 요인 → 용이성·유용성 → 사용 태도 → 사용 의도 → 실제 사용','용이성은 유용성에도 영향 · 유용성은 사용 의도에 직접 영향 가능'),
      ('외부 요인','교육 · UI · 지원',''),
      ('지각된 사용 용이성','적은 노력',''),
      ('지각된 유용성','성과 향상',''),
      ('사용 태도 · 사용 의도','긍정·부정 평가 · 이용 의향',''),
      ('실제 사용','실제 이용','')]),

dict(id='kb_cmp_edge_cloud', new=True, imp='상', related=['kb_edge','kb_mec'],
  subject='디지털서비스', fmt=3, title='엣지 컴퓨팅 vs 클라우드 컴퓨팅', en='139회 정보관리 1교시 6번',
  defn='데이터 발생지 인근의 분산 처리(엣지)와 중앙 데이터센터의 집중 처리(클라우드)의 비교 — 상호보완 관계',
  kw='위치 · 지연 · 자원 · 통신 · 관리 · 적용 · 상호보완 · 저지연 · 대규모·탄력적 · 선별·요약 전송 · 분산 노드 관리 · 통합 자원 관리',
  pair='경쟁이 아니라 상호보완 (엣지 = 실시간 판단·제어 / 클라우드 = 대규모 분석·학습)',
  cmp=['Edge','Cloud'],
  kb=[('위치','데이터 발생지 인근','중앙 데이터센터'),
      ('지연','저지연','네트워크 지연 의존'),
      ('자원','제한적','대규모·탄력적'),
      ('통신','선별·요약 데이터 전송','중앙 데이터 수집'),
      ('관리','분산 노드 관리','통합 자원 관리'),
      ('적용','실시간 판단·제어','대규모 분석·학습')]),
]

# ── 보강 ──
_so = _get(TOPICS_B, 'w141_soap')
_so['imp'] = '상'
_so['en'] = '135회 컴시응 1교시 (SOAP과 REST)'
_so['related'] = list(dict.fromkeys((_so.get('related') or []) + ['w141_cmp_api','w141_rest','kb_openapi']))
_so['kw'] += ' · Fault(Body 내부 오류 정보) · 표준·상호운용성 · XML 오버헤드'
_so['pair'] += ' · WSDL = 인터페이스 명세 / UDDI = 서비스 등록·검색 (필수 아님) / SOAP = 메시지 교환'
_so['kb'] = _so['kb'] + [
    ('메시지 4요소','Envelope · Header · Body · Fault','전체 구조 · 부가정보(선택) · 실제 데이터(필수) · 오류 정보(Body 내부)'),
    ('통신 흐름','요청자 → XML 메시지 → 제공자 → 응답/Fault','')]

_re = _get(TOPICS_B, 'w141_rest')
_re['imp'] = '상'
_re['title'] = 'REST API'
_re['en'] = '133회 정보관리 1교시 · 135회 컴시응 1교시'
_re['defn'] = 'REST 아키텍처 원칙에 따라 자원을 식별하고 균일 인터페이스로 자원의 표현을 교환하는 API'
_re['related'] = list(dict.fromkeys((_re.get('related') or []) + ['w141_cmp_api','w141_soap','kb_oas','kb_openapi']))
_re['mnem'] = '구성 자·행·표 (자원 URI · 행위 HTTP 메서드 · 표현 JSON·XML) · 제약 클·무·캐 · 균·계·코 (클라이언트-서버 · 무상태성 · 캐시 가능성 / 균일 인터페이스 · 계층화 · 코드 온 디맨드)'
_re['kw'] += ' · PATCH(부분 수정) · PUT(전체 대체) · 상태 코드 · 멱등성 · HATEOAS · 수평 확장'
_re['pair'] += ' · URL은 URI의 한 종류 · REST ≠ JSON · 무상태 ≠ 업무 데이터 미저장'
_re['kb'] = _re['kb'] + [
    ('흐름','클라이언트 → URI + HTTP 메서드 + 헤더 → 자원 처리 → 상태 코드 + 표현',''),
    ('CRUD','POST 생성 · GET 조회 · PUT 전체 대체 · DELETE 삭제','PATCH 부분 수정'),
    ('무상태성','요청별 독립 처리','세션 의존 감소 · 수평 확장'),
    ('계층화 · 코드 온 디맨드','프록시·게이트웨이 등 중간 계층 · 실행 코드 전달(선택)',''),
    ('멱등성 · HATEOAS','반복 요청의 의도된 효과 동일 · 응답 링크로 후속 행위 안내','')]

_ca = _get(TOPICS_D, 'w141_cmp_api')
_ca['imp'] = '상'
_ca['related'] = list(dict.fromkeys((_ca.get('related') or []) + ['w141_soap','w141_rest','kb_openapi']))
_ca['kb'] = _ca['kb'] + [
    ('중심','SOAP 메시지','REST 자원'),
    ('오류','SOAP Fault','REST HTTP 상태 코드'),
    ('캐시','SOAP 캐시 자체 규정 없음','REST HTTP 캐시 활용'),
    ('적용','SOAP B2B·기업 연계','REST 웹·앱·MSA')]

_mec = _get(TOPICS_AA_NEW, 'kb_mec')
_mec['kw'] += ' · MEO · MEPM · VIM · MEP · Local Breakout · 서비스 이동성 · 네트워크 슬라이싱'
_mec['kb'] = _mec['kb'] + [
    ('시스템 관리','MEO','전체 Host 선택·서비스 배치'),
    ('호스트 관리','MEPM · VIM','앱 생명주기·플랫폼 관리 · 가상화 자원 할당·회수'),
    ('Host 내부','MEP · MEC App · 가상화 인프라','서비스 API·등록·발견·트래픽 규칙 · 실제 서비스 연산 · 연산·저장·네트워크'),
    ('5G 적용','저지연(로컬 UPF·Local Breakout) · 품질(서비스 이동성·네트워크 슬라이싱)','운영(가상화·오케스트레이션) · 관리 경로와 사용자 데이터 경로 분리')]

_ed = _get(TOPICS_AA_NEW, 'kb_edge')
_ed['related'] = list(dict.fromkeys((_ed.get('related') or []) + ['kb_cmp_edge_cloud']))
_ed['pair'] += ' · Edge vs Fog = 발생지 인근 처리 / 단말과 클라우드 사이 중간 계층 분산 처리 (개념 중첩 가능)'
_ed['kb'] = _ed['kb'] + [
    ('변형 비교 ① Edge vs MEC','근거리 분산 컴퓨팅 구조','통신망 연계 표준 플랫폼'),
    ('변형 비교 ② Edge AI vs On-device AI','발생지 인근 AI','단말 자체 AI (넓은 의미의 Edge AI에 포함 가능)'),
    ('공통 비교 관점','위치 · 지연 · 자원 · 통신 · 관리 · 적용','')]

TOPICS_AC_UPD = [_so, _re, _ca, _mec, _ed]
TOPICS_AC_FIX = []
UPD_IDS = {t['id'] for t in TOPICS_AC_UPD + TOPICS_AC_FIX}
RELATED_ADD = {}
