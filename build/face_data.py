# 12/25: 👁 초간단 보기 앞면 — 📖 정의 · 🎵 두음 · 🔑 핵심 키워드 5개 안팎 (학생 요청)
#  FACE: 카드 id → 답안에 그대로 쓸 키워드 (| 로 나눔). 카드 안에 이미 있는 말만 골라 적는다(없는 말이면 build가 알려 주고 그 단어는 뺀다).
#        비교 카드는 'A쪽 ↔ B쪽'. 두음에 이미 풀이가 있으면 두음과 겹치지 않는 단어를 고른다.
#  FLOW: 카드 id → 순서표(build/src/순서표.csv) 토픽 이름. 이 카드는 🔑 대신 🧭 순서(걸 단어)가 나온다. 순서표가 바뀌면 자동으로 따라간다.
#  둘 다 없는 카드(저녁 저장이 새로 넣은 카드 포함)는 kw 앞쪽에서 자동으로 5개를 고른다. 직접 고르려면 여기 한 줄 추가.
FLOW = {
    'kb_physical': '피지컬 AI 동작 흐름',
    'kb_modrag': 'Modular RAG 구성',
    'kb_aiact': 'AI 기본법 사업자 의무',
    'kb_cmp_isms_simple': 'ISMS 인증 3단계 (2026 개편)',
    'kb_ctem': 'CTEM 5단계',
    'kb_pseudo_tech': '가명처리 기법',
    'kb_sla_cloud': '클라우드 SLA 항목',
    'kb_reqmgmt': '요구사항 관리 절차',
    'kb_sqa': 'SW 품질보증(SQA) 절차',
    'kb_atam': 'ATAM 평가 절차',
    'kb_zdd': '무중단 배포 방식',
    'kb_wbs': 'WBS 작성 절차',
    'kb_riskmgmt': '프로젝트 위험관리 절차',
    'kb_anova': '분산분석(ANOVA) 절차',
    'kb_hyptest': '가설검정 절차',
    'kb_regression': '회귀분석 절차',
    'kb_fl': '연합학습',
    'kb_isms_operate': 'ISMS-P 수립·운영 과정',
    'kb_isms_cert': 'ISMS-P 인증 절차',
    'sec_pqc': 'PQC(양자내성암호)',
    'sec_ransom': '랜섬웨어',
    'sec_forensic': '디지털 포렌식',
    'kb_n2sf': 'N2SF',
    'kb_aidq': 'AI 학습데이터 품질관리',
    'w141db_isolation': '트랜잭션·격리수준',
    'kb_sbom': 'SBOM·공급망 보안',
    'kb_sampling': '표본추출',
    'kb_zerotrust': '제로트러스트 6대 핵심요소',
    'kb_owasp_asi26': 'OWASP 에이전트 Top 10',
    'kb_nhi': 'NHI(비인간 신원) 수명주기',
    'kb_pet': 'PET 4분류',
    'kb_aipriv_risk': 'AI 프라이버시 리스크 관리 모델',
    'kb_owasp_llm26': 'OWASP LLM Top 10 (2026)',
    'kb_mcpsec': 'MCP 보안',
    'kb_sla_public': '공공 SLA·정보시스템 등급제',
    'ax': 'AX 추진 단계',
    'kb_highimpact_ai': '고영향 AI 사업자 책무',
    'kb_aieth2026': 'AI 윤리원칙 7대 원칙 (2026)',
    'kb_agentic': '에이전틱 AI 구성',
    'kb_mas': '다중 에이전트(MAS) 역할',
    'kb_sdg': '합성데이터 생성 절차',
    'kb_pseudo_steps': '가명정보 처리 절차',
    'kb_ai_audit': 'AI 감리 구축 5단계',
    'kb_serverless': '서버리스 동작 흐름',
    'kb_advrag': 'Advanced RAG 검색 개선',
    'kb_ivf': 'IVF 동작 원리',
    'kb_hnsw': 'HNSW 동작 원리',
    'kb_test7': '소프트웨어 테스트 7대 원리',
    'kb_scm': '형상관리 절차',
    'kb_techdebt': '기술 부채 관리',
    'kb_netact26': '정보통신망법 개정 (2026)',
    'isp': 'ISP 수립 절차',
    'ismp': 'ISMP 수립 절차',
    'kb_bcp': 'BCP 수립 절차',
    'kb_clouddr': '클라우드 재해복구 전략',
}

_T = """
esg: 비재무적 지표|기업가치평가|RE100|탄소배출 절감|의사결정 공개
itroi: 재무적 환산|사전 타당성|중간 효율성|사후 효과성|ROI = (총편익 − 총비용) / 총비용 × 100%
bsc: 재무·비재무 관점|KPI|전략지도(Strategy Map)|지표 간 균형|IT-BSC
isp: 중장기|현황분석(As-Is)|목표모델(To-Be)|통합이행계획|우선순위·일정·투자비·기대효과
ax: 전사적 적용|재창조|PoC|MLOps|KPI
sla: SLI|SLO|SoW|Penalty|OLA|전자정부법 56조의3
bcm: BIA·RA|BCP|DRS|RTO|RPO|ISO 22301(BCMS)
ismp: 특정 정보시스템 구축|상세 요건 정의|기능점수 도출 수준|RFP|발주전략
itgov: ISP|ITSM|ERP|BCP|IT-BSC
bia: MTPD(MTD)|RTO|RPO|MBCO|복구 우선순위
c1787551582233: 국제표준 가이드|프로세스 그룹 5|주제 그룹 10|교차 관계
c1787559541114: 계층적 분해|산출물 중심|WBS Dictionary|100% Rule|80시간 내외
c1787630652752: 인터뷰|문서분석|친화도|명목집단기법(NGT)|프로토타입
c1787715347166: CoQ|적합비용 = 예방 + 평가|부적합비용 = 내부실패 + 외부실패|Snow Ball Effect
c1787726288822: 확률분포|토네이도 다이어그램|EMV(기대금전가치)|발생확률 × 손익
c1787810039684: 이해관계자|SRS|기준선|CCB|RTM|V&V
c1787879368880: 독립 개발|부분 확장|API Gateway|Polyglot|DDD
c1788317660742: 개발·운영 협업|CI|CD|테스트 자동화|프로비저닝
c1788410833207: 명세 기반|동등분할|경계값|결정테이블|상태전이
c1788416475173: 구조 기반|구문|결정|조건|MC/DC|다중
c1788416619373: 명세 기반 ↔ 구조 기반|사용자 관점 ↔ 개발자 관점|동등분할·경계값 ↔ 제어구조·루프 시험
w141_multicloud: Lock-in 회피|Cloud Agnostic|IaC|DNS/GSLB|CMP|Egress Cost
w141_iso27017: ISO 27002 기반|제공자·이용자 양쪽|추가 지침|멀티테넌트 격리|종료 시 데이터 삭제
w141_servicemodel: IaaS|PaaS|SaaS|책임 공유 모델|FaaS
w141_deploymodel: Public|Private|Community|Hybrid|소버린 클라우드
w141_soap: XML 기반|Envelope > Header > Body|WS-Security|WSDL|UDDI
w141_rest: URI|HTTP Method|JSON|무상태|멱등성|HATEOAS
w141_cmp_api: 프로토콜 ↔ 아키텍처 스타일|XML 전용 ↔ JSON|WSDL ↔ Swagger|WS-Security ↔ HTTPS
w141_digitaltwin: 실시간 동기화|디지털 스레드|CPS|IoT 센서|모델 충실도
w141_metaverse: 현실과 공진화|아바타|UGC|디지털자산|경제 시스템 내재
w141_k8s: API Server|etcd|Scheduler|Kubelet|Pod|자기치유|선언적 상태 관리
w141_cmp_dockerk8s: 가상화 기술 ↔ 오케스트레이션 플랫폼|단일 호스트 ↔ 클러스터|컨테이너 ↔ Pod|수동 확장 ↔ Auto Scaling
sw_audit: 독립된 제3자|감리보고서|시정조치|총사업비 5억 원 이상|현장감리
sw_pmo: 발주자 지원|전 기간 상주|위험|이슈|변경관리|성과관리
sw_cmp_auditpmo: 제3자(중립) ↔ 발주자 측|특정 시점 ↔ 전 기간|비상주 ↔ 상주|독립적 점검·평가 ↔ 사업관리 지원
sw_3r: Reverse Engineering|Re-engineering|Reuse|설계 복구|레거시 현대화
sw_refactor: 외부 동작 불변|내부 구조 개선|Code Smell|Extract Method|회귀테스트
sw_bottomup: WBS 기반|LOC|개발단계별 인월수|기능점수(FP)|PERT 기대값
sw_topdown: 전체 먼저 추정 → 배분|초기 단계 적합|전문가 감정|델파이|유사 프로젝트 비교(Analogy)
sw_cmp_estimate: 세부 → 전체 합산 ↔ 전체 → 세부 배분|LOC·FP ↔ 전문가 감정·델파이|WBS 확정 후 ↔ 사업 초기
sw_coupling: 자료|스탬프|제어|외부|공통|내용|낮을수록 좋음
sw_lowcode: 시각적 개발|최소 코딩|드래그앤드롭|커넥터|원클릭 배포
sw_nocode: 코딩 불필요|GUI 설정|시민 개발자|트리거·액션|플랫폼 종속
sec_hash: 역상 저항성|제2역상 저항성|충돌 저항성|눈사태 효과|SHA-256|Salt
sec_qkd: 복제불가 정리|측정에 의한 교란|BB84|QBER|양자채널|프라이버시 증폭
sec_cmp_qkdpqc: 물리 ↔ 수학|키 분배 ↔ 알고리즘 대체|전용 장비 ↔ SW 업데이트|서명 불가 ↔ 전자서명
sec_waf: L7 분석|HTTP 요청·응답|SQL Injection|XSS|마스킹|OWASP Top 10
sec_cmp_idsips: 탐지·경보 ↔ 탐지·차단|Out-of-path ↔ In-line|미러링 ↔ 패킷 드롭|수동 ↔ 능동
sec_cmp_idauth: 누구 ↔ 정말인가|공개 정보 ↔ 비공개 정보|ID·사번 ↔ 비밀번호·생체|유일성 ↔ 부인방지
sec_cmp_isms: 80개 ↔ 101개|정보자산 ↔ 개인정보 전 생애주기|정보통신망법 제47조 ↔ 개인정보보호법 제32조의2
sec_isms_target: ISP|IDC|매출 100억|일평균 이용자 100만|상급종합병원|재학생 1만 학교
sec_ismsp_criteria: 101개|관리체계 수립 및 운영 16|보호대책 요구사항 64|개인정보 처리 단계별 요구사항 21
sec_vpn: 터널링|암호화|IPsec|SSL/TLS|IKE|ZTNA·SASE
sec_cmp_ipsecssl: L3 ↔ L4~L7|전용 클라이언트 ↔ 웹브라우저|Site-to-Site ↔ Remote Access|네트워크 단위 ↔ 사용자·앱 단위
sec_access: 최소 권한|직무 분리|ABAC|ACL|참조 모니터|BLP
net_osi: 캡슐화|계층 독립성|세그먼트|패킷|프레임|비트
net_dlerr: 패리티|체크섬|CRC|해밍코드|Go-Back-N|HARQ
net_cmp_fecarq: 수신측 정정 ↔ 재전송 요청|역채널 불필요 ↔ 필요|지연 낮고 일정 ↔ 재전송 시 증가|위성·방송 ↔ TCP
net_arq: Stop-and-Wait|Go-Back-N|Selective-Repeat|ACK/NAK|2^m−1|2^(m−1)
net_tcperr: 16bit 체크섬|순서번호(SEQ)|누적 ACK|RTO 타이머|중복 ACK 3개|SACK
net_tcpflow: 수신 버퍼 보호|RWND|Window Probe|Nagle|Clark
net_tcpcong: CWND|AIMD|ssthresh|중복 ACK 3개|min(RWND, CWND)
net_cmp_flowcong: 수신측 버퍼 ↔ 네트워크 전체|RWND ↔ CWND|슬라이딩 윈도우 ↔ Slow Start
net_6g: 테라헤르츠(THz)|네이티브 AI|최대 1Tbps|0.1ms 지연|위성·UAM 통합
net_sdn: 제어 평면·데이터 평면 분리|중앙집중 제어|SDN 컨트롤러|OpenFlow|NETCONF
net_openflow: Flow Table|Secure Channel|Match Field|Counters|Actions|Packet-In|Flow-Mod
w141db_tx: All or Nothing|Commit|Rollback|병행제어|회복
w141db_txstate: Active|Partially Committed|Committed|Failed|Aborted
w141db_cc: 직렬성|2PL|낙관적 검증|타임스탬프|MVCC|갱신손실
w141db_2pl: 확장단계|축소단계|직렬가능성 보장|교착상태|Strict 2PL|Rigorous 2PL
w141db_recovery: REDO|UNDO|즉시갱신|지연갱신|체크포인트|그림자 페이징|WAL
w141db_norm: 이상현상|무손실 분해|부분함수종속|이행함수종속|결정자=후보키|다치종속
w141db_denorm: 조회 성능 향상|테이블 병합|수직·수평 분할|중복·계산·이력 컬럼|중복 관계|정합성 저하
w141db_cmp_norm: 무결성 ↔ 성능|분해 ↔ 통합·중복|Join 증가 ↔ Join 감소|논리 설계 ↔ 물리 설계
w141db_nosql: BASE|수평 확장|스키마 유연성|Redis|HBase|MongoDB|Neo4j
w141db_cap: 일관성(C)|가용성(A)|분할내성(P)|CP|AP|PACELC
w141db_nosqlmodel: Query-Driven|Denormalization|Aggregation|Application Side Join|Index Table
w141db_cmp_rdb_nosql: ACID ↔ BASE|고정 스키마 ↔ Schema-less|Scale-up ↔ Scale-out|Join 지원 ↔ Join 제한
w141db_dgov: Data Owner|Data Steward|DQM|메타데이터|리니지|생명주기
w141db_masterdata: 전사 핵심 기준정보|동일성|고정성|수명주기|식별자·속성·관계
w141db_mdm: SSOT|골든 레코드|식별·매칭·병합|Survivorship Rule|마스터 저장소(Hub)|배포·동기화
w141db_cmp_gov_mdm: 정한다 ↔ 실행한다|전사 모든 데이터 ↔ 마스터 데이터|원칙·표준·정책 ↔ 정제·매칭·골든 레코드
w141db_cmp_master_tx: 주인공 ↔ 사건 ↔ 분류 코드|고객·제품 ↔ 주문내역·결제 ↔ 국가코드·통화코드
w141db_cmp_mdm_meta: 값 ↔ 구조·설명|마스터 데이터만 ↔ 전사 모든 데이터|실행 체계 ↔ 거버넌스 주요 기능
w141db_unstr: 수치화(임베딩)|패턴 추출|텍스트 마이닝|웹 마이닝|소셜 네트워크 분석|NLP
w141db_textmining: 형태소 분석|불용어 제거|TF-IDF|임베딩|감성 분석|토픽 모델링
w141db_dataviz: 마크|시각 채널|정보형|설득형|게슈탈트|차트정크
net2_protocol: 캡슐화|단편화|다중화|흐름제어|오류제어|동기화
net2_dv: 벨만-포드|RIP|Hop Count|Split Horizon|Route Poisoning|Hold Down
net2_handshake: ISN|ESTABLISHED|CLOSE_WAIT|LAST_ACK|TIME_WAIT|2MSL
net2_slidewin: ACK 없이 연속 전송|min(CWND, RWND)|닫힘|열림|Silly Window Syndrome
net2_5gpriv: 이음5G|4.7GHz|28GHz|UPF|MEC|USIM 복제
net2_oran: HW/SW 분리|개방형 인터페이스|near-RT RIC|non-RT RIC|다중 벤더
net2_cmp_ositcpip: 7계층 ↔ 4계층|de jure ↔ de facto|참조 모델 ↔ 프로토콜 규약|ISO ↔ ARPANET
ca_fram: 강유전체|비휘발성|고속 쓰기|저전력|파괴적 읽기
ca_neuro: 뉴런·시냅스 모방|스파이크|이벤트 기반|메모리-연산 통합|폰노이만 병목
ca_parallel: Flynn 분류|MIMD|UMA|NUMA|COMA|NORMA
ca_fts: 고장허용|장애 은폐|다수결 Voter|Hot-swap|체크포인트·롤백|99.999% 이상
ca_ha: Active-Standby|Active-Active|Heartbeat|Failover|쿼럼|펜싱(STONITH)
kb_test7: 파레토 80:20|수정 비용|TC 주기적 개선|위험 기반 우선순위|요구사항 충족
kb_sla_cloud: 책임 공유|가용성|백업복구|데이터 위치|서비스 크레딧|출구전략
kb_sla_fin: 핵심 자산|암호화|감독기관 접근권|재해복구|반환파기
kb_pbd: 설계 단계부터|사전 예방|기본 설정|7원칙|8전략
kb_supply: 외부 공급자|커밋 서명|출처 증명(SLSA)|코드 서명|SBOM 첨부|런타임 모니터링
kb_ftext: PEFT|LoRA|QLoRA|DPO|RAFT|보상모델
kb_llmops_res: OOM|KV Cache|양자화|배칭|추측 디코딩|TTFT|DoW
kb_ragft: 검색 후 입력 결합 ↔ 가중치 조정|인덱스 갱신 ↔ 재학습|출처 제시 ↔ 출처 없음|운영 비용 ↔ 학습 비용
kb_modrag: 모듈화|라우터|메모리|Fusion|조건 분기|Self-RAG
kb_agenticrag: 질의 분해|도구 호출|자기 평가(Reflection)|반복 검색|종료 조건|권한 최소화
kb_riskmgmt: 불확실성|확률·영향도|금전·일정 수치|회피·전가·완화·수용|신규·잔여 위험
kb_riskresp: 회피|전가|완화|수용|제3자 이전|예비비
kb_techdebt: 원금·이자|코드스멜|리팩토링|정적 분석|의도적/비의도적|상환
sec_cmp_waf_ids_ips: 응용계층 ↔ 탐지·경보 ↔ 실시간 차단|SQL 인젝션·XSS ↔ 미러링 ↔ 인라인|오용탐지|이상탐지
kb_bpr: 근본적 재설계|획기적 향상|급진적|AS-IS 분석|TO-BE 재설계
kb_cmp_isp_ismp: 전사 정보화 전략·목표모델 ↔ 특정 구축 대상|통합이행계획 ↔ 상세 요구사항·RFP|정확성 ISP < ISMP
kb_ispguide: 산출물 검토 기준|사업 타당성|실현 가능성|규모 적정성|투자 효율성|제6판
kb_cmp_pest_3c_swot: 외부 거시 ↔ 시장·경쟁·자사 ↔ 내·외부 종합|거시환경 분석 → 시장·기업 분석 → 전략 도출
kb_valuechain: 포터|주활동 5|지원활동 4|마진|비용우위|차별화
kb_cmp_isp_bpr: 정보화 현황 ↔ 업무 프로세스|계획까지 ↔ 구현·평가까지|점진 ↔ 급진|상호 보완
kb_cmp_itgov_itsm: 왜·무엇을 위해 통제 ↔ 어떻게 운영·개선|COBIT ↔ ITIL|의사결정·책임 ↔ 서비스 품질
kb_itinvest: ROI|NPV>0|IRR > 요구수익률|PP|TCO|시간가치 반영
kb_pm_framework: PMI 지식체계 ↔ ISO 표준|10대 지식영역|5대 프로세스 그룹|삼중제약
kb_wbs: 100% 규칙|WP|CA|Planning Package|WBS 사전|범위기준선
kb_itinvest_proc: 프로세스 6단계|프레임워크 4영역|분석기법|실물옵션|비용편익|다중분석
kb_bcp: BIA·RA|MTD|RTO|RPO|모의훈련|비상대응조직
kb_cmp_bcm_bcp: 전사적 관리 ↔ 실행계획|PDCA ↔ 계분전설훈유|관리 기준 ↔ 대응절차|포함 관계
kb_he_dp_sdg: 암호문 연산 ↔ 잡음 ↔ 인공 데이터|처리 중 ↔ 결과 공개 시 ↔ 원본 공유·대체 시|ε
kb_sla_public: 전자정부법 제56조의3|가용률 99.92%|장애조치 2시간|위약금 20%|A1~A4
kb_pseudo_steps: 목적 설정|위험성 검토|가명처리|적정성 검토|안전한 관리|결합전문기관
kb_supplychain: 물자·정보·자금 흐름|채찍효과(Bullwhip)|VMI|리드타임|안전재고|정보 공유
kb_cloudagnostic: Lock-in|이식성|Docker|Kubernetes|IaC|표준 API|CMP
kb_ops: DevOps(CI/CD·IaC)|DevSecOps(Shift Left)|MLOps(드리프트)|LLMOps(프롬프트)|AIOps|FinOps
kb_safezone: 개인정보위 ↔ 과기정통부|운영 가이드 ↔ 데이터산업법|가명·민감정보 ↔ 미개방 데이터|반출 없이 분석
kb_srs: 합의된 요구사항|기능·비기능|제약조건|기준선|ISO/IEC/IEEE 29148
kb_reqmgmt: 기준선(Baseline)|영향분석|CCB|RTM|SRS|V&V
kb_req_elicit: 인터뷰|JAD|브레인스토밍|현장 관찰|프로토타이핑|유스케이스
kb_ai_req: 드리프트|데이터 품질·대표성·편향|환각 검증|XAI|RTM|재학습
kb_drift_cmp: 입력 분포 변화 ↔ 입력-정답 관계 변화|데이터 분포 비교 ↔ 실제 모델 성능 평가|재학습
kb_scm: 형상항목(CI)|기준선(Baseline)|CCB|FCA|PCA|상태보고
kb_baseline: 공식 검토·승인|변경통제|요구사항 명세서|상세설계|운영 릴리즈
kb_cmp_baseline_ver: 공식 승인 ↔ 산출물 수정 이력|변경통제 기준 ↔ 변경 이력 식별|승인 필수 ↔ 승인 필수 아님
kb_iso25010: 주특성|부특성|2023판 9특성|상호작용 능력|유연성|안전성
kb_sqa: 확신 제공|SQAP|제품보증|프로세스보증|FTR|품질감사
kb_qm: QP 품질계획|QA 품질보증|QC 품질통제|QI 품질개선|품질비용(COQ)
kb_good_sw: 유지보수성|신뢰성 및 보안성|효율성|수용성|사용 적합성
kb_sec_quality: 기밀성|무결성|부인방지|책임추적성|인증성|저항성
kb_sdlc_artifacts: SRS|아키텍처 설계서|상세설계|시험결과서|FTR|CCB
kb_cmp_ftr_ccb: 산출물 결함 ↔ 변경 요청|기준선 고정 직전 ↔ 기준선 이후|동료 검토 ↔ 심사·승인
kb_rtm: 양방향 추적성|순방향|역방향|요구사항 ID|변경 영향분석|Gold Plating
kb_zdd: Rolling|Blue-Green|Canary|헬스체크|롤백|Connection Draining
kb_cicd: 커밋|빌드|자동 테스트|아티팩트|스테이징|품질 게이트
kb_sw_arch: 아키텍처 드라이버|스타일 선택|4+1 뷰|품질 시나리오|ATAM|CBAM
kb_atam: 품질 시나리오|품질속성|민감점|상충점(Trade-off)|위험
kb_cmp_atam_cbam: 품질속성 상충·위험 ↔ 비용·효용|민감점·상충점 ↔ 투자 우선순위
kb_cmp_test_code_cov: 시험된 범위 ↔ 코드 실행 범위|요구사항·기능 ↔ 구문·분기
kb_daas: 가상 데스크톱|접속 브로커|골든 이미지|비영구형|영구형|OPEX
kb_cmp_vdi_daas: 기업 직접 구축 ↔ 서비스 이용|CAPEX ↔ OPEX|통제권 높음 ↔ 공급자 의존
kb_cmp_multi_hybrid: 복수 CSP ↔ 서로 다른 클라우드 환경|이용 전략 ↔ 배포 모델|사업자 선택 ↔ Public + Private
kb_cmp_hpa_vpa_ca: Pod 개수 ↔ Pod 자원 요청량 ↔ Node 개수|Metrics Server|Pending Pod
kb_serverless: 이벤트|FaaS|BaaS|Cold Start|상태 외부화|벤더 종속|사용량 과금
kb_autoscaling: 지표|임계값|수평(Scale out/in)|수직(Scale up/down)|쿨다운|HPA
kb_cloudnative: MSA|컨테이너|DevOps|CI/CD|선언형 API|관측성
kb_cn_security: 공급망|RBAC|NetworkPolicy|비밀 저장소|감사 로그|최소권한
kb_agentic: 자율|LLM|ReAct|MCP|A2A|최소 권한
kb_mas: 역할 분담|Orchestrator|Worker|Evaluator|Shared Memory|SPOF
kb_iac: 선언형|멱등성|Terraform|State|드리프트|불변 인프라
kb_mllm: 모달별 인코더|임베딩|Alignment|Projection|Cross Attention|Decoder
kb_cmp_single_multi_agent: 하나의 자율 판단 주체 ↔ 복수 자율 판단 주체|교차검증|분산·병렬|합의·조정
kb_cmp_storage3: 블록 주소 ↔ 경로 ↔ 고유 Key|iSCSI ↔ NFS ↔ HTTP REST API|DB·OS ↔ 공유 디렉터리 ↔ 백업
kb_purdue: PLC|SCADA|MES|산업 DMZ|ERP|망 분리
kb_aidc: HBM|NVLink|InfiniBand|RDMA|액체 냉각|PUE
kb_allreduce: 기울기 동기화|데이터 병렬화|모델 병렬화|NCCL|통신 병목
kb_aisupercomp: 가속기|RDMA|병렬 파일시스템|Slurm|All-reduce|체크포인트
kb_qml: 양자 인코딩|파라미터화 회로|VQC|측정·기댓값|고전 최적화기|양자 커널
kb_cn_maturity: Level 0~5|PaaS|비핵심 MSA|핵심 MSA|AIOps|차이 분석
kb_mec: MEC 호스트|MEC Platform|MEC Orchestrator|로컬 UPF|Local Breakout
kb_edge: 응답 지연 감소|엣지 노드|게이트웨이|필터링|데이터 일관성|Edge AI
kb_oas: 언어 독립|서버|경로|요청|응답|보안|Swagger UI
kb_apigw: 단일 진입점|인증·인가|호출량 제한|라우팅|부하분산|모니터링
kb_jwt: Header|Payload|Signature|클레임|무상태 인증|짧은 유효기간
kb_cmp_apim_gw: 전 생명주기 ↔ 접근통제|정책 수립 ↔ 정책 실행
kb_tam: 외부 요인|지각된 유용성|지각된 사용 용이성|사용 태도|사용 의도|실제 사용
kb_cmp_edge_cloud: 분산 처리 ↔ 집중 처리|저지연 ↔ 대규모·탄력적|분산 노드 관리 ↔ 통합 자원 관리
kb_cmp_ensemble3: 독립·병렬 ↔ 순차 오류 보완 ↔ 메타 모델|분산 ↔ 편향 ↔ 결합 방법|복원추출 ↔ 오분류 가중치 ↔ OOF
kb_cmp_pr_roc: 재현율-정밀도 ↔ 위양성률-재현율|PR-AUC ↔ ROC-AUC|불균형 데이터|임계값
kb_worldmodel: 관측 인코딩|상태 표현|동역학|상태 전이|행동 조건|Sim2Real
kb_aieth2020: 옛 기준(2020)|답안에는 2026년판
kb_aigov: 원칙·조직·프로세스|전 생애주기|ISO/IEC 42001|CAIO|AI 윤리위원회|영향평가
kb_ensemble: 배깅|부스팅|스태킹|복원추출|분산|편향
kb_overfitting: 일반화 성능 저하|높은 분산|조기 종료|데이터 수집·증강|교차검증|정규화 강화
kb_underfitting: 높은 편향|모델 표현력 부족|복잡도 증가|학습 횟수 증가|특징 공학|정규화 완화
kb_cmp_overfit_underfit: 일반화가 떨어지고 ↔ 학습·시험 성능이 모두 낮은|분산 ↔ 편향|단순화 ↔ 복잡도 증가|배깅 ↔ 부스팅
kb_regularization: 손실함수 + λ × 벌점|L1(Lasso)|L2(Ridge)|희소성|가중치 축소
kb_rag: 청킹|임베딩|벡터 DB|Top-k|코사인 유사도|환각 감소
kb_advrag: 질의 확장|HyDE|BM25|재순위화(Re-ranking)|문맥 압축
kb_ragadv: 품질 개선 ↔ 기능 조합 ↔ 자율 판단|재순위화 ↔ 라우터 ↔ 플래너|순차 파이프라인 ↔ 모듈 조합 ↔ 동적 의사결정
kb_physical: 센서 퓨전|VLA|World Model|PID|액추에이터|Sim-to-Real
kb_aiact: 투명성 31조|안전성 32조|고영향 확인 33조|사업자 책무 34조|영향평가 35조|2026.1.22
kb_moe: Router|Top-k|Sparse Activation|Expert FFN|가중합|Load Balancing Loss
kb_cmp_physical_genai: 물리적 행동 ↔ 콘텐츠 생성|센서 ↔ 텍스트·이미지|VLA·PID ↔ LLM·Diffusion|E-Stop ↔ 환각
kb_iso42001: AIMS|PDCA|리더십|성과평가|영향평가|부속서 A 통제
kb_cmp_42001_23894_rmf: 경영시스템 요구사항 ↔ 위험관리 지침 ↔ 위험관리 프레임워크|인증 가능 ↔ 지침 ↔ 자율|PDCA|GMMM
kb_llmsec: Injection|Poisoning|Extraction|Inversion|Evasion|가드레일|최소 권한
kb_owasp_llm: Prompt Injection|Supply Chain|Data and Model Poisoning|Excessive Agency|System Prompt Leakage|Unbounded Consumption
kb_promptinj: 직접형|간접형|신뢰 경계|지시·데이터 분리|가드레일|HITL
kb_mcpsec: Host|Client|Server|Tool Poisoning|Rug Pull|토큰 탈취|OAuth
kb_owasp_llm26: 프롬프트 인젝션|민감정보 노출|과도한 자율 권한|공급망|데이터 및 모델 오염|무제한 소비
kb_highimpact_ai: 생명·신체 안전·기본권|법정 영역 10개|사전 검토(33조)|사전 고지(31조)|기본권 영향평가
kb_cmp_desc_infer: 요약·표현 ↔ 추정·검정|수집 데이터 ↔ 표본 → 모집단|평균·분산 ↔ 가설검정
kb_estimation: E(θ̂)=θ|n−1|점추정|구간추정|신뢰수준 95%
kb_hyptest: 귀무가설|대립가설|유의수준|검정통계량|p-value|제1종 오류
kb_ttest: t분포|평균 차이|유의수준|p-value|통계적 유의성
kb_regression: 독립변수|종속변수|회귀계수|잔차|OLS|릿지
kb_cmp_mlr_logistic: 연속형 ↔ 이분형|선형결합 ↔ 시그모이드|수치 ↔ 확률|OLS ↔ MLE
kb_multicol: 강한 선형관계|표준오차 증가|VIF|상관행렬|PCA|라쏘
kb_cmp_multicol_hetero: 독립변수 간 선형관계 ↔ 오차의 조건부 분산|VIF ↔ 잔차 산점도|릿지·PCA ↔ 강건 표준오차
kb_corr: 연관성 ↔ 원인|피어슨|스피어만|교란변수|상관계수 −1~+1
kb_selfattn: Q|K|V|Scaled Dot Product|Softmax|가중합|Multi-Head
kb_cmp_perim_zt: 내부망 신뢰 ↔ 지속 검증|망·구역 권한 ↔ 최소권한|정적 ACL ↔ 동적 정책|방화벽·VPN ↔ SDP
kb_cmp_netsep_n2sf: 업무망·인터넷망 ↔ C/S/O|물리·논리 분리 ↔ 위험 기반 차등 통제|외부 서비스 제약 ↔ AI·클라우드 활용
kb_cmp_rbac_abac: 역할 ↔ 속성|사용자→역할→권한 ↔ 주체·객체·행위·환경|역할 폭증 ↔ 정책 복잡|정적 ↔ 동적
kb_transformer: Self-Attention|병렬처리|BERT|GPT|T5|Cross-Attention
kb_zerotrust: 침해 가정|지속적 검증|최소 권한|SDP|마이크로 세그멘테이션|NIST SP 800-207
kb_cmp_llm_agentic: 입출력 ↔ 목표·도구·행동·협업|인젝션 ↔ 권한 남용|입력·출력 검증 ↔ 격리·승인
kb_ai_autodef: 고속화|자율화|방어 시차|ASM|AI SOC|SOAR|디지털 포렌식
kb_ai_pentest: 허가된 테스트 범위|계획과 평가 반복|동적 판단|레드팀|중단 조건
kb_cmp_pentest: 사전 정의된 규칙 ↔ 전문가 판단 ↔ 동적 판단|검사 도구 ↔ 전문가 ↔ AI 에이전트
kb_pseudo_tech: 마스킹|토큰화|해시|총계처리|k-익명성|l-다양성|t-근접성
kb_zkp: 증명자(Prover)|검증자(Verifier)|커밋|챌린지|zk-SNARK|zk-STARK
kb_pet: DP|동형암호(HE)|MPC|TEE|연합학습(FL)|합성데이터(SDG)|ZKP
kb_nhi: 서비스 계정|AI 에이전트|인벤토리|소유자 지정|Vault|단기 토큰|자동 회전
kb_sdg: GAN|VAE|Diffusion|충실도|유용성|안전성|TSTR
kb_he_type: 잡음(Noise)|부트스트래핑|스쿼싱|Paillier|CKKS|암호문 팽창
kb_mpc: 비밀 분산(Shamir)|가블드 서킷(Yao)|망각 전송(OT)|PSI|비버 트리플
kb_pia: 제33조|공공기관|지정 영향평가기관|사전 준비|평가 수행|개선 이행·점검
kb_cmp_siem_soar: 탐지·경보 ↔ 대응 자동화|상관분석 ↔ 오케스트레이션|로그 ↔ 플레이북
kb_ctem: 범위 설정|발견|우선순위|검증|동원
kb_asm: 외부 노출 자산|자산 발견|지속적 식별|노출 관리|위험 관리
kb_leak_case: 권한관리 부실|이상행위 미탐지|형식적 인증|최소권한|MFA|SIEM
kb_ft: 사전학습 모델|가중치 최적화|Full FT|LoRA|QLoRA|RLHF|망각
kb_owasp_asi26: 위임받은 권한|자율적 목표 달성|도구 실행|협업
kb_cmp_isms_simple: 소규모 ↔ 고위험 사업자|비용·인력 부담 완화 ↔ 인증 실효성 강화|기준 완화 ↔ 기술심사 강화
kb_cmp_modfab: 기존 메시지 무단 수정 ↔ 송신자 가장·가짜 메시지 생성|무결성 ↔ 인증성|인증된 해시/MAC·서명 ↔ MAC·전자서명
kb_hndl: 암호화된 데이터 선수집|미래 해독|장기 기밀 데이터|쇼어 알고리즘|PQC|암호 민첩성
kb_aer: 노출 식별|위험 우선순위|승인된 교정|효과 검증·피드백
kb_ai_purple: 레드팀 + 블루팀 협업|위험 시나리오|통제 평가|결과 공유|개선 반복
kb_cmp_ecc_rsa: 타원곡선 이산대수 문제 ↔ 큰 정수 소인수분해|짧은 키 ↔ 긴 키|쇼어 알고리즘|PQC 전환
kb_safemeasure: 제29조|내부 관리계획|접근통제|암호화|접속기록 보관·점검|악성프로그램 방지|물리적 보호
kb_fd: X→Y|완전 함수 종속|부분 함수 종속|이행 함수 종속
kb_integrity: 개체 무결성|참조 무결성|도메인 무결성|RESTRICT|CASCADE|SET NULL
kb_dmodel: 개념적 → 논리적 → 물리적|엔티티|속성|관계|정규화|반정규화
kb_entity: 유일 식별자|복수 인스턴스|유형·개념·사건|기본·중심·행위
kb_cmp_identrel: 자식 PK에 포함 ↔ 일반 FK|실선 ↔ 점선|주문→주문상세 ↔ 부서→사원
kb_crud: 업무 × 엔티티|Create|Read|Update|Delete|C 누락|미사용 엔티티
kb_mvcc: 다중 버전|스냅샷 조회|읽기/쓰기 경합 감소|SCN|UNDO|쓰기 충돌 가능
kb_tso: TS(T)|RTS(X)|WTS(X)|철회·재시작|교착 없음|기아 가능
kb_occ: Read → Validation → Write|임시 작업 공간|낮은 충돌|철회·재시작|재처리 비용
kb_index: 검색키|접근 경로|B+Tree|Hash|클러스터드|논클러스터드
kb_cmp_btree_hash: 균형 트리 ↔ 해시 버킷|비교 탐색 ↔ 계산 접근|O(log N) ↔ 평균 O(1)|범위 검색 ↔ 동등 검색
kb_cmp_cluster: 실제 데이터 ↔ 참조 정보|키 순서 ↔ 별도 저장|1개 ↔ 여러 개|정렬·범위 ↔ 다양한 조건
kb_exthash: 전역 깊이(GD)|지역 깊이(LD)|버킷 분할|디렉터리 2배 확장|LD=GD
kb_dbtune: 설계·구조|SQL·실행계획|시스템·환경|응답시간|처리량
kb_optimizer: 실행계획 선택|RBO(규칙·우선순위)|CBO(통계·비용)|통계 최신화|실행계획 검증
kb_hint: 접근 경로(INDEX·FULL)|조인 순서(LEADING)|조인 방식(USE_NL·USE_HASH)|실행계획 검증
kb_ddb: 분할 방향|분할 방법|투명성 5|샤드 키|핫스팟|재배치
kb_cmp_hvpart: 행 ↔ 열|Selection ↔ Projection|UNION ↔ 키 기반 JOIN|데이터 편중 ↔ 조인 비용
kb_sharding: Range|List|Hash|Directory|샤드 키|핫스팟
kb_cmp_part_shard: 단일 DB 내부 ↔ 여러 DB 서버|조회 범위 축소 ↔ 부하 분산|DB 내부 처리 ↔ 교차 샤드 조인
kb_ddb_transp: 위치|분할|중복(복제)|장애|병행
kb_base: Basically Available|Soft State|Eventual Consistency
kb_kg: 개체·관계·속성|RDF 트리플|개체 추출 → 관계 추출 → 개체 정합|SPARQL|Cypher
kb_cmp_onto_kg: 의미·규칙 설계도 ↔ 사실 연결망|OWL ↔ RDF 트리플|추론 ↔ 검색·추천
kb_graphrag: 지식그래프 검색|개체·관계·경로|문맥(근거) 제공|LLM 답변 생성
kb_xgboost: 경사 부스팅|목적함수 = 손실함수 + 정규화 항|트리 간 순차, 트리 내부 병렬|과적합 완화|기본 분기 방향
kb_pq: 부분 벡터 분할|코드북|대표 벡터|ID 저장|거리 조회표(LUT)|양자화 오차
kb_datalake: 원본 그대로 저장|정형·비정형|Schema-on-Read|카탈로그|리니지|데이터 스웜프
kb_cmp_lake_dw: 원본 그대로 저장 ↔ 정제 후 저장|Schema-on-Read ↔ Schema-on-Write|정형·비정형 ↔ 정형 중심
kb_cmp_rbo_cbo: 사전 규칙 ↔ 추정 비용|통계 미사용 ↔ 건수·분포·선택도|규칙 우선순위 ↔ 후보 계획 비용 비교|단순·예측 가능 ↔ 환경별 최적화
kb_datavalue: 데이터산업법 14조|지정 평가기관(KISTI 등)|DCF|매출액 추정|기여도|경제적 수명|할인율|현장실사
kb_dataasset: 품질|보안|거버넌스|인프라|분석 역량
kb_hybridsearch: 역색인|BM25|ANN|RRF|Cross-Encoder
kb_hashing: 해시 함수|버킷|디렉터리|오버플로 체인|버킷 분할
kb_cmp_hashing: 고정 ↔ 비트 확장에 따라 증가|오버플로 체인 ↔ 꽉 찬 버킷만 분할|해시값으로 바로 ↔ 디렉터리 거쳐서
kb_cmp_vdb_kg: 벡터 거리·유사도 ↔ 관계 경로·질의|유사한 문서·내용 ↔ 연결된 사실·추론
"""
# 옛 기준 카드 → 지금 기준 카드. 앞면에 외울 것 대신 안내와 버튼만 나옴(1/1)
OLD = {'kb_aieth2020': ['옛 기준(2020) · 답안에는 2026년판', 'kb_aieth2026', '2026년판 카드 보기']}
FACE = {}
for _l in _T.strip().split('\n'):
    _i, _k = _l.split(': ', 1)
    if _i in FACE:
        raise SystemExit('face_data 중복 id ' + _i)
    FACE[_i] = [x.strip() for x in _k.split('|') if x.strip()]
