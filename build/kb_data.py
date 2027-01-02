# 키워드판(11/16) → v19 패치 데이터
# id: 기존 카드 id (있으면 패치) / 새 카드는 new=True
# kw: 정의 핵심어, mnem: 두음(기존 카드에 두음이 있으면 기존 것 유지), warn: ❌ 틀린 것, kb: [(행 이름, 키워드)]

TOPICS = [
# ---------------- 보안 ----------------
dict(id='sec_cmp_symasym', subject='보안', title='대칭키 vs 비대칭키',
  kw='대칭 = 같은 키 1개 / 비대칭 = 공개키·개인키 2개',
  warn='"대칭키 RSA" 이틀 연속 · AES를 ACE · 이산함수(→이산대수) — 대칭=같다=1개 / 비대칭=다르다=2개 · 11/16 밤 AES·RSA·ECC 맞힘, DSS를 대칭이라고 답함 (DSS = 전자서명 표준 → 비대칭)',
  kb=[('대칭','같은 키 1개 · 빠름 · 키 분배 문제 · n(n−1)/2 · AES·SEED·ARIA'),
      ('비대칭','공개키·개인키 2개 · 느림 · 키 교환·전자서명 · 2n'),
      ('수학 난제','RSA = 소인수분해 / ECC = 타원곡선 이산대수 / DH·ElGamal = 이산대수'),
      ('섞어 쓰기','데이터는 대칭, 키는 비대칭 = 전자봉투 → TLS'),
      ('위협','쇼어 알고리즘 → 비대칭 깨짐 → PQC')]),
dict(id='kb_he_dp_sdg', new=True, subject='보안', title='동형암호 vs 차분 프라이버시 vs 합성데이터', en='138회 비교',
  defn='PET 핵심 3기술의 원리·보호 시점·한계 비교',
  kw='암호문 연산 / 개인 영향 제한 / 인공 데이터',
  warn='DP ε 방향 처음 반대 (11/15 → 11/16 맞힘)',
  kb=[('원리','암호문 상태 연산 / 잡음으로 개인 영향 제한 / 원본 통계로 인공 데이터'),
      ('보호 시점','처리 중 / 결과 공개 시 / 원본 공유·대체 시'),
      ('한계','연산 오버헤드 / 보호-정확도 상충 / 과적합 → 원본 암기·재식별'),
      ('사례','ElectionGuard / Apple / NHS England · (FL = Google Gboard)'),
      ('DP ε','ε 작을수록 → 보호↑ → 정확도↓')]),
dict(id='kb_pet_abbr', new=True, subject='보안', title='MPC · FL · ZKP · TEE 구분', en='헷갈리는 약자',
  defn='PET 하위 기술 약자별 한 줄 구분',
  kw='공동 계산 / 로컬 학습 / 참임만 증명 / 처리 중 보호',
  mnem='ZKP 완·건·영 (완전성·건전성·영지식성)',
  warn='MPC↔MCP 반복 · TEE를 TED · 완전성을 영지식성이라고 답함 (11/15)',
  kb=[('MPC','비밀 입력으로 공동 계산 ≠ MCP(AI 도구 연결)'),
      ('FL','각 기관에서 로컬 학습 → 모델 업데이트만 집계'),
      ('ZKP','비밀 없이 참임만 증명 · 완전성·건전성·영지식성'),
      ('TEE','하드웨어 격리 · 처리 중 데이터 보호 ≠ TDE(저장 암호화)')]),
# ---------------- 경영 ----------------
dict(id='kb_itsm', new=True, subject='IT경영', title='ITSM', en='IT Service Management · 모의 1주차',
  defn='IT 서비스의 품질 향상과 비즈니스 가치 창출을 위해 IT를 고객 중심의 서비스 관점에서 계획·설계·운영·지속 개선하는 관리체계',
  kw='품질 향상·비즈니스 가치 · 고객 중심 서비스 관점 · 계획·설계·운영·지속 개선 · 관리체계',
  mnem='프레임워크 ITIL(모범사례) · ISO 20000(인증) · COBIT(거버넌스)',
  kb=[('등장 배경','IT = 비용센터 → 서비스 제공 조직 / 아웃소싱·클라우드 확대 → 품질 정량 관리'),
      ('특징','고객 중심 · 프로세스 중심 · 정량적 측정 · 지속적 개선'),
      ('프레임워크','ITIL(어떻게) · ISO/IEC 20000(인증 요구사항) · COBIT(거버넌스)')]),
dict(id='kb_itil', new=True, subject='IT경영', title='ITIL', en='IT Infrastructure Library · 모의 1주차 (ITIL 프로세스)',
  defn='효율적인 IT 서비스 관리를 위해 영국 정부(OGC)가 개발한 IT 서비스 관리 모범사례(Best Practice) 프레임워크',
  kw='영국 정부(OGC) · IT 서비스 관리 · 모범사례 프레임워크',
  mnem='v3 전·설·전·운·개 (전략·설계·전환·운영·개선)',
  kb=[('① 전략','서비스 포트폴리오 · IT 재무 · 수요관리'),
      ('② 설계','서비스수준관리(SLM) · 카탈로그 · 가용성 · 용량 · 연속성 · 정보보안 · 공급자'),
      ('③ 전환','변경관리(CAB) · 릴리즈·배포 · 자산·구성관리(CMDB) · 지식관리'),
      ('④ 운영','이벤트 · 장애 · 문제 · 서비스 요청 · 접근 / 서비스 데스크'),
      ('⑤ 개선','CSI 7단계 개선 (측정→분석→개선)'),
      ('한 줄','장애 = 빨리 / 문제 = 왜 / 변경 = 고침'),
      ('ITIL 4 (가점)','SVS · 4차원 · 가치사슬 6활동 · 34 프랙티스')]),
dict(id='kb_iso20000', new=True, subject='IT경영', title='ISO/IEC 20000', en='133회 (설계·구축·전환) · 학원 중',
  defn='조직이 IT 서비스를 일관되게 제공·개선하도록 서비스 관리 시스템(SMS)의 요구사항을 규정한 ITSM 국제 인증 표준',
  kw='서비스 관리 시스템(SMS) · 요구사항 · ITSM 국제 인증 표준',
  mnem='8.5 = 변경관리 · 서비스 설계 및 전환 · 릴리즈 및 배포 (허락받고 → 만들어 넘기고 → 내보낸다)',
  warn='ISO 20000 = 조직 인증 / ITIL 자격증 = 개인',
  kb=[('ITIL vs ISO 20000','ITIL = 어떻게 하면 좋은지 가이드 / ISO 20000 = 인증받으려면 지킬 요구사항'),
      ('구조(PDCA)','계획 4~7장(조직 상황·리더십·기획·지원) → 실행 8장 운영 → 점검 9장 성과 평가 → 개선 10장'),
      ('8.2 포트폴리오','서비스 계획 · 카탈로그 · 자산·구성관리'),
      ('8.3 관계·합의','고객 관계 · 서비스수준관리 · 공급자'),
      ('8.4 공급·수요','예산·회계 · 수요 · 용량'),
      ('8.5 설계·구축·전환 ★','변경관리 · 서비스 설계 및 전환 · 릴리즈 및 배포'),
      ('8.6 해결·이행','장애 · 서비스 요청 · 문제'),
      ('8.7 서비스 보증','가용성 · 연속성 · 정보보안')]),
dict(id='design', subject='IT경영', title='디자인씽킹',
  mnem='공·정·아·프·테 (공감·정의·아이디어·프로토타입·테스트)'),
# ---------------- SW ----------------
dict(id='kb_test7', new=True, imp='최상', subject='SW공학', fmt=3, title='테스트 7대 원리', en='134관 3교시 가 · 학원 최상 시험 기법 줄기',
  defn='효과적인 소프트웨어 테스트 수행을 위해 지켜야 할 일반적인 원리',
  kw='결함 존재 증명 · 완벽한 테스트 불가 · 위험 기반 우선순위 · 조기 테스트 · 수정 비용 · 결함 집중 · 파레토 80:20 · 살충제 패러독스 · TC 주기적 개선 · 정황 의존성 · 오류-부재의 궤변 · 요구사항 충족',
  mnem='결·완·조·집·살·정·오 = 결함 존재 증명 · 완벽한 테스트 불가 · 조기 테스트 · 결함 집중 · 살충제 패러독스 · 정황 의존성 · 오류-부재의 궤변',
  pair='결함 존재 증명 = 결함 없음은 증명 못 함 / 오류-부재의 궤변 = 결함 없어도 요구사항 못 맞추면 무의미 (존재는 증명 · 부재는 궤변)',
  kb=[('결','결함 존재 증명','결함이 있음은 보여도 없음은 증명 못 함'),
      ('완','완벽한 테스트 불가','모든 입력·경로 조합 불가 → 위험 기반 우선순위'),
      ('조','조기 테스트','요구사항 단계부터 (늦을수록 수정 비용↑)'),
      ('집','결함 집중','소수 모듈에 결함 대부분 (파레토 80:20)'),
      ('살','살충제 패러독스','같은 TC 반복 → 새 결함 못 찾음 → TC 주기적 개선'),
      ('정','정황 의존성','분야·상황에 따라 테스트 방법이 다름'),
      ('오','오류-부재의 궤변','결함 없어도 요구사항 못 맞추면 무의미')]),
dict(id='c1788410833207', subject='SW공학', title='블랙박스테스트',
  kw='명세 기반 · 입출력으로 기능 검증',
  kb=[('교재 두음','불·동·경·의·상 (원인결과·동등분할·경계값·의사결정테이블·상태전이)')]),
dict(id='c1788416475173', subject='SW공학', title='화이트박스테스트',
  kw='구조 기반 · 내부 논리·실행경로 검증',
  kb=[('교재 두음','화·제·루 (화이트박스·제어구조 테스트·루프 테스트)'),
      ('커버리지','결·구·조 다·변·조 (결정·구문·조건·다중조건·MC/DC·조건/결정)'),
      ('3분류','명세 기반 · 구조 기반 · 경험 기반')]),
dict(id='kb_scm', new=True, imp='최상', subject='SW공학', fmt=3, title='형상관리', en='SCM (Software Configuration Management) · 140관 4교시 · 134·125관 1교시',
  defn='소프트웨어 변경을 체계적으로 식별·통제·감사·기록하여 무결성과 추적성을 유지하는 관리 활동',
  kw='SW 개발·유지보수 전 과정 · 산출물(형상 항목) 변경 · 식별 · 통제 · 추적 · 무결성 · 일관성 · 형상 항목(CI) · CCB 승인 · 기준선(Baseline) · 공식 승인 · 변경 통제의 기준점 · 기능·할당·제품 기준선 · 기능·물리 감사 · 상태 보고(Status Accounting) · 버전 관리 도구',
  mnem='계·식·통·감·기 (계획·식별·통제·감사·기록)',
  pair='SCM = 변경 통제 (계식통감기) / ITIL v3 = 서비스 운영 생명주기 (전설전운개) · 감사 ≠ 평가 · 형상관리 SCM ≠ 공급망관리 SCM (같은 약자 → 답안엔 한글로)',
  kb=[('계획','형상관리 계획','정책·조직(CCB)·절차 수립'),
      ('식별','형상 항목(CI)','관리할 항목 정하고 이름·버전 부여'),
      ('통제','변경 요청 → CCB 승인 → 반영','변경 통제'),
      ('감사','기능 감사 · 물리 감사','기준선대로 됐는지 검증'),
      ('기록','상태 보고 (Status Accounting)','변경 이력·상태 보고'),
      ('기준선','Baseline','정식 검토·승인되어 변경 통제의 기준점이 되는 형상 항목 집합'),
      ('기준선 확정','검토·승인 시점','기능·할당·제품 기준선은 단계별로 확정'),
      ('변경 흐름','현 기준선 → 식별 → 통제(CCB 승인) → [작업·테스트] → 감사 → 승인으로 새 기준선 → 기록','작업은 통제와 감사 사이 · 긴급 변경은 긴급 CCB 후 사후 승인'),
      ('도구','Git · SVN (버전 관리) · Jenkins (CI) [새로]','이름만')]),
# ---------------- 디지털서비스 ----------------
# ---------------- CA/OS ----------------
dict(id='os_vm', subject='CA/OS', title='가상메모리',
  kw='가상↔물리 매핑 · 보조기억장치 활용 · 논리적 확장·보호',
  kb=[('누가 뭘','CPU(요청) · MMU(변환) · TLB(최근 변환) · 페이지 테이블(장부) · CR3 · OS(폴트 처리)'),
      ('관리 4정책','할당(얼마나) · 배치(어디) · 인출(언제) · 교체(누구를)'),
      ('핵심','같은 가상 주소 1000도 OK → 페이지 테이블이 다르니까')]),
dict(id='os_pfault', subject='CA/OS', title='페이지 부재',
  kw='참조 페이지가 RAM에 없음 · 동기적 예외',
  warn='페이지 테이블 갱신 빠뜨림 (11/15)',
  kb=[('흐름','접근 → 없음 → 폴트(예외) → 빈 프레임/교체 → 페이지 인(DMA) → 페이지 테이블 갱신 → 재실행'),
      ('구분','인터럽트 아님 = 예외 · 명령어를 다시 실행')]),
dict(id='kb_pagerepl', new=True, subject='CA/OS', title='페이지 교체 알고리즘', en='Page Replacement',
  defn='페이지 부재 시 빈 프레임이 없을 때 내보낼 페이지를 고르는 알고리즘',
  kw='내보낼 페이지 고르기 · 기준별 분류',
  mnem='미래 OPT · 순서 FIFO · 최근 LRU · 횟수 LFU · 참조비트 NUR·Clock',
  warn='FCFS는 CPU 스케줄링 (페이지 교체 아님)',
  kb=[('함정','FIFO → 벨레이디 모순 / OPT → 구현 불가, 비교 기준')]),
dict(id='kb_paging_seg', new=True, subject='CA/OS', title='페이징 vs 세그먼테이션', en='셀테 2번 나 · 단편화 · 페이지드 세그먼테이션',
  defn='메모리를 고정 크기(페이지) 또는 논리적 의미 단위(세그먼트)로 나누어 관리하는 두 기법의 비교',
  kw='고정 크기 vs 논리적 의미 · 내부 vs 외부 단편화',
  mnem='고내가외 (고정=내부 단편화 / 가변=외부 단편화)',
  kb=[('분할','고정 크기 / 논리적 의미(코드·데이터·스택)'),('주소','페이지 번호+오프셋 / 세그먼트 번호+오프셋'),
      ('매핑','페이지 테이블 / 세그먼트 테이블(기준·길이)'),('단편화','내부 / 외부 → 압축·통합·페이징으로 완화'),
      ('섞기','페이지드 세그먼테이션 = 세그먼트로 규칙, 페이지로 자리')]),
dict(id='kb_pt3', new=True, subject='CA/OS', title='페이지 테이블 종류', en='계층적 · 역 · 해시',
  defn='가상 주소 공간이 커서 페이지 테이블이 너무 클 때 쓰는 관리 구조',
  kw='테이블이 너무 클 때 · 메모리 절약 · 검색 비용',
  mnem='계·역·해',
  kb=[('계층적','목차처럼 나눔 · 필요한 하위 테이블만 · 다단계 조회'),
      ('역','물리 프레임 기준 · 크기 작음 · 검색 부담'),
      ('해시','해시로 찾음 · 충돌 처리')]),
dict(id='ca_cache', subject='CA/OS', title='캐시 메모리',
  kw='속도 차이 줄이기 · 구역성 · 고속 버퍼',
  warn='시트(X) 세트=집합 · 스왑(X) · MESI M→S 세부 주의',
  kb=[('직접','TLW · 고정 라인 · 빠름 → 충돌 미스'),('완전연관','TW · 어디나 · 전체 비교(CAM) · 비쌈'),
      ('집합연관','TSW · 섞음'),('쓰기','Write-Through / Write-Back(더티 비트)')]),
dict(id='ca_hbm', subject='CA/OS', title='HBM',
  kb=[('핵심','대역폭 병목 해결 (지연 X) — 캐시 = 거리 줄임 / HBM = 길 넓힘'),
      ('구성','적층 DRAM · 베이스 다이 · TSV · 마이크로범프 · 인터포저'),
      ('숫자','DDR 64bit vs HBM 1024bit (HBM4 2048)')]),
dict(id='ca_interrupt', subject='CA/OS', title='인터럽트',
  kw='외부 요청·예외 · CPU 실행 흐름 전환 · 처리 후 복귀',
  warn='우선순위 3방식 종이에 쓰기 11/11부터 밀림 → 11/16 밤 식별 3방식 폴링·데이지 체인·벡터 3/3 말로 해결 (종이는 아직)',
  kb=[('처리 7단계','요청 → 명령어 완료 → 상태 저장 → 원인 판별 → ISR 이동·실행 → 복구 → 재개'),
      ('분류','외부 · 내부 예외(페이지 폴트) · SW(시스템 콜) · 마스커블 / NMI'),
      ('식별','폴링(물어봄) · 데이지 체인(순서대로) · 벡터(번호로)'),
      ('비유','알바=CPU · 사장님=OS · 번호표=벡터 · 응대 매뉴얼=ISR')]),
dict(id='ca_dma', subject='CA/OS', title='DMA',
  kb=[('I/O 3방식','Programmed · Interrupt-driven · DMA'),('흐름','CPU 설정 → DMA 직접 전송 → 완료 통지'),
      ('모드','사이클 스틸링 · 버스트 · 투명')]),
# ---------------- 네트워크 ----------------
dict(id='net2_slicing', subject='네트워크', title='네트워크 슬라이싱',
  kw='하나의 물리망 · SDN·NFV · 논리 분리 · 독립 가상망',
  warn='구성요소 6개 다시 묻기 11/11부터 남음',
  kb=[('3유형','eMBB(초고속) · URLLC(초저지연) · mMTC(초연결)'),
      ('구성요소 6','RAN · S-NSSAI · AMF · NSSF · SMF · UPF — 붙고→이름표→확인→배정→길 깔기→나르기'),
      ('지원 기술','SDN · NFV · VLAN·VXLAN · QoS(5QI) · MEC · MANO'),
      ('특징','격리 · 맞춤 · E2E (+탄력성)')]),
dict(id='kb_sws', new=True, subject='네트워크', title='어리석은 윈도우 신드롬', en='Silly Window Syndrome',
  defn='작은 윈도우 통지로 소량 데이터만 전송되어, 데이터보다 헤더 오버헤드가 커지는 비효율 현상',
  kw='작은 윈도우 통지 · 소량 전송 · 헤더 > 데이터 · 비효율',
  mnem='송신 네이글 / 수신 클라크·지연 ACK — 찔끔찔끔 말고 모아서',
  warn='원인 틀림 · 네이글을 "ACK 모으기"라고 함 → 네이글은 데이터를 모음 (11/16)',
  kb=[('원인','수신 = 조금씩 읽음 → 작은 윈도우 / 송신 = 조금씩 만듦'),
      ('송신 해결','네이글: 데이터를 모았다가 ACK 오면 전송'),
      ('수신 해결','클라크: 충분히 빌 때까지 윈도우 0 · 지연 ACK')]),
dict(id='net_tcpcong', subject='네트워크', title='TCP 혼잡제어',
  kb=[('흐름','Slow Start(지수) → ssthresh → 혼잡 회피(선형)'),
      ('빠른','중복 ACK 3개 → Fast Retransmit / Fast Recovery = 절반부터'),
      ('버전','Tahoe 손실→1 · Reno 손실→½ · NewReno 다중 손실')]),
# ---------- SLA 쪼개기 (11/16 추가: 기출 방향별) ----------
dict(id='kb_sla_public', new=True, subject='IT경영', title='공공 SLA', en='139회 2교시 · 모의 1교시 ★최상',
  defn='행정·공공기관 정보시스템의 등급에 따라 서비스 수준과 위약금을 정한 정보시스템 서비스수준협약',
  kw='행정·공공기관 · 정보시스템 등급제 · 서비스수준협약 표준안 · 법제화',
  mnem='법 56조의3 · 99.92 · 2시간 · 20% / 새 등급 국·사·파·대 70·10·10·10 → A1~A4',
  warn='"필수지표 22개"(X) → 22개는 선택 지표, 필수는 가용률·장애조치 시간 · 인센티브 없음(감면만 있음)',
  kb=[('법','전자정부법 제56조의3(등급) · 시행령 제70조의3(등급 관리) · 제56조의5(장애 시 행안부 통보)'),
      ('배경','반복 전산망 장애 → 국민 신뢰 제고 → 전자정부법 개정으로 등급제 법제화'),
      ('일정','2026 시범 → 2027 의무 (1·2등급 의무, 3·4등급 권고)'),
      ('등급(처음)','업무영향 40 · 사용자 수 50 · 파급 10 → 90↑ 1등급 / 85↑ 2 / 80↑ 3 / 미만 4'),
      ('등급(새 2026)','국민 영향 70 · 사용자 수 10 · 파급 10 · 대체 가능성 10 → A1~A4, 등급심의위원회'),
      ('필수 지표','가용률 1등급 99.92% · 2등급 99.90% / 장애조치 최대 허용 1등급 2시간 · 2등급 3시간'),
      ('선택 지표','22개 (장애 건수 · 평균 장애시간 · 변경 절차 준수율 등)'),
      ('위약금','월 계약금 최대 20% · 장애조치 초과는 지체시간(분) 제재금 · 연간 평가로 감면'),
      ('신규 시스템','구축 후 1년 한 등급 낮은 기준 가능'),
      ('쟁점','지체상금 중복 · 인센티브 없음 → 도입 제안 · 예산·인력 현실화 · CSP 책임 구분')]),
dict(id='kb_sla_cloud', new=True, subject='IT경영', title='클라우드 SLA', en='130 · 134회 (학원 최상 "클라우드 SLA")',
  defn='클라우드 서비스 제공자(CSP)와 이용자 간 책임 공유를 전제로 서비스 수준과 보상을 정한 협약',
  kw='CSP↔고객 · 책임 공유 · 어디까지 CSP 책임인지 명시',
  mnem='가·백·보·위·크·출 (가용성·백업복구·보안개인정보·데이터 위치·서비스 크레딧·출구전략) [새로]',
  kb=[('가용성','99.9 ~ 99.99%'),('백업·복구','데이터 백업 · 복구'),('보안·개인정보','암호화 · 접근통제'),
      ('데이터 위치','어느 나라·리전에 저장되는지'),('서비스 크레딧','미달 시 요금 감액'),
      ('출구 전략','계약 종료 시 데이터 반환·파기'),('공공 SaaS','이용 가이드라인 안에 SLA 포함')]),
dict(id='kb_sla_fin', new=True, subject='IT경영', title='금융 클라우드 SLA', en='130회',
  defn='금융 데이터가 핵심 자산·민감정보라는 점을 반영해 일반 클라우드 SLA보다 보안·감독·연속성 요건을 강화한 협약',
  kw='금융 데이터 = 핵심 자산 + 민감정보 · 보안·감독·연속성 강화',
  mnem='암·감·재·통·종 (암호화·감독기관 접근권·재해복구·장애 통보·종료 시 반환파기) [새로]',
  kb=[('암호화','데이터 보호·암호화'),('감독','감독기관의 검사·접근 권한'),('재해복구','RTO·RPO 명시'),
      ('장애 통보','즉시 통보 의무'),('종료','계약 종료 시 데이터 반환·파기'),
      ('일반과 차이','클라우드 SLA + 보안·감독·연속성 강화')]),
dict(id='kb_slm', new=True, subject='IT경영', title='SLM · SLA vs OLA vs UC', en='118 · 123회',
  defn='고객과 합의한 서비스 수준을 정의·협상·측정·보고·개선하는 서비스수준관리',
  kw='정의·협상·측정·보고·개선 · SLA를 관리',
  mnem='SLM 구성: 카·R·A·O·U·보·S (카탈로그·SLR·SLA·OLA·UC·보고서·SIP)',
  kb=[('SLA','제공자 ↔ 고객 (손님과 약속)'),('OLA','제공자 내부 팀끼리 (주방 ↔ 홀)'),
      ('UC','제공자 ↔ 외부 공급업체 (식자재 납품)'),('관계','OLA·UC가 SLA를 뒷받침 → 목표는 SLA보다 빡빡하게'),
      ('SLR','고객이 요구하는 수준 (SLA 출발점)'),('SIP','미달 시 공식 개선 계획')]),
dict(id='kb_sla_metric', new=True, subject='IT경영', title='SLA 영역별 지표 · 측정', en='137회 나',
  defn='서비스 영역별로 SLA 평가지표와 측정 방법을 정한 것',
  kw='영역별 지표 · 측정 도구',
  mnem='측정 도구 SMS · APM · NMS · ITSM 티켓',
  warn='가용률 공식 반대로 답한 적 있음',
  kb=[('하드웨어','가용률 · CPU/메모리 사용률 · MTBF · MTTR → SMS'),
      ('소프트웨어','응답시간 · TPS · 오류율 · 배치 완료율 → APM·로그'),
      ('네트워크','가용률 · 지연 · 패킷 손실률 · 대역폭 → NMS'),
      ('운영','장애 응답시간 · 기한 내 처리율 · 만족도 → ITSM 티켓·설문'),
      ('가용률','(총시간 − 중단시간) ÷ 총시간 × 100 · 99.9% ≈ 월 43분 · 99.99% ≈ 연 52분'),
      ('MTBF·MTTR','고장 사이(길수록 좋음) · 복구 시간(짧을수록 좋음)')]),
dict(id='kb_sla_pi', new=True, subject='IT경영', title='SLA 보상 · 개선 (Penalty·Incentive·SIP)', en='123회',
  defn='SLA 미달·초과에 따른 보상과 재발 방지·개선 체계',
  kw='점수화 → 등급 → 감액/가산 · 개선 계획',
  mnem='측정 → 점수화 → 등급 → Penalty/Incentive',
  kb=[('Penalty','기준 미달 감액 · 서비스 크레딧 · 위약금'),('Incentive','초과 달성 가산 (페널티만 쓰면 방어적)'),
      ('SIP','미달 시 원인분석 기반 공식 개선 계획 (목표·조치·일정·책임자)'),
      ('Annual Review','연 1회 지표·목표 재검토'),('쟁점','장애 등급 판정 다툼 → 등급 기준·면책 조항 미리 명시')]),

# ---------- 보안 최상·상 (교재_보안, 11/16) ----------
dict(id='kb_n2sf', new=True, subject='보안', title='N2SF (국가 망 보안체계)', en='137회 3교시 · 140컴 ★최상',
  defn='국가·공공기관 업무정보와 정보시스템을 기밀(C)·민감(S)·공개(O)로 분류하고 등급별 보안통제를 차등 적용하는 국가 망 보안 프레임워크',
  kw='획일적 망분리 → 정보 중요도별 차등 · C/S/O 등급 · 등급별 보안통제',
  mnem='C·S·O / 절차 준·등·위·보·적 (준비·등급분류·위협식별·보안대책·적절성 평가)',
  kb=[('C 기밀','물리적 망분리 유지 가능'),('S 민감','논리적 분리(SDP·가상화), 외부 이동 통제'),('O 공개','외부 클라우드·생성형 AI 연계 가능'),
      ('정보 이동','높은 → 낮은 등급 = 위협 지점 (BLP No Write Down과 같은 생각)'),
      ('보안통제 6','권한 · 인증 · 분리·격리 · 통제 · 데이터 · 정보자산'),
      ('고려사항','기술(모델링·보안) / 관리(프로세스·거버넌스) · 다 S·C로 올리면 망분리 회귀')]),
dict(id='kb_pseudo_steps', new=True, subject='보안', title='가명정보 처리 단계', en='140컴 ★최상',
  defn='개인정보위 가명정보 처리 가이드라인에 따른 가명정보 처리 5단계 절차',
  kw='목적 설정 → 위험성 검토 → 가명처리 → 적정성 검토 → 안전한 관리',
  mnem='목·위·가·적·안',
  warn='②위험성 검토(처리 전)와 ④적정성 검토(처리 후) 섞지 않기',
  kb=[('① 사전준비','목적(통계·연구·공익적 기록보존), 대상, 안전조치'),('② 위험성 검토','데이터 식별 위험 + 처리 환경 위험'),
      ('③ 가명처리','항목별 방법·수준 결정'),('④ 적정성 검토','위원 3명 이상, 부적정이면 재처리'),
      ('⑤ 안전한 관리','재식별 금지·모니터링, 기록, 파기'),('결합','결합전문기관에서만 (결합키 = KISA)'),
      ('가명 vs 익명','재식별 가능·법 적용 / 불가·법 제외')]),
dict(id='kb_pseudo_tech', new=True, subject='보안', title='가명처리 기법', en='139 · 128 · 131컴',
  defn='개인 식별 가능성을 낮추기 위해 식별자를 삭제·대체·일반화·암호화·무작위화하는 기법',
  kw='삭제 · 통계 · 일반화 · 암호화 · 무작위화',
  mnem='삭·통·일·암·무 / 대상 직·간·속·특',
  kb=[('삭제','삭제·부분 삭제·마스킹 (홍*동)'),('통계','총계·부분 총계'),('일반화','라운딩·상하단 코딩·범주화 (35세→30대)'),
      ('암호화','양방향·해시+솔트·형태보존(FPE)'),('무작위화','잡음 추가·치환·토큰화'),
      ('재식별 평가','k-익명성 → l-다양성 → t-근접성'),
      ('대상 4','직접식별자 · 간접식별자 · 속성정보 · 특이정보')]),
dict(id='kb_mpc', new=True, subject='보안', title='MPC (다자간 계산)', en='133회 4교시',
  defn='여러 참여자가 각자의 입력을 공개하지 않고 공동으로 함수 결과를 계산하는 암호 기술',
  kw='비밀 입력 · 공동 계산 · 결과만 공유',
  mnem='종류 비·가·망·동 (비밀 분산·가블드 서킷·망각 전송·동형암호)',
  warn='MPC ≠ MCP',
  kb=[('비밀 분산','조각으로 나눠 가짐, 일정 수 모여야 복원 (Shamir)'),('가블드 서킷','회로 암호화 (Yao, 백만장자)'),
      ('망각 전송','보낸 쪽·받은 쪽 서로 모름'),('MPC 인증','개인키 분할·임계 서명 (MPC 지갑)'),
      ('특징 3','비밀 유지 · 결과 정확성 · 탄력성')]),
dict(id='kb_zkp', new=True, subject='보안', title='영지식증명 (ZKP)', en='132회',
  defn='비밀 값을 공개하지 않고 그 명제가 참임만을 검증자에게 증명하는 기술',
  kw='비밀 공개 없이 · 참임만 증명 · 증명자·검증자',
  mnem='완·건·영 (완전성·건전성·영지식성)',
  warn='완전성을 영지식성이라고 답함 (11/15)',
  kb=[('완전성','참이면 통과'),('건전성','거짓이면 통과 못 함'),('영지식성','참이라는 것 외엔 안 알려 줌'),
      ('예','동굴 문 — n번 반복하면 속일 확률 1/2ⁿ'),('유형','대화형 / 비대화형(zk-SNARK·zk-STARK)')]),
dict(id='kb_pbd', new=True, subject='보안', title='PbD (Privacy by Design)', en='133회 2교시',
  defn='시스템 설계 단계부터 프라이버시 보호를 기본으로 내재화하는 개념 (앤 카부키안)',
  kw='설계 단계부터 · 사전 예방 · 기본 설정',
  mnem='7원칙 학원 3묶음 Design·Coverage·Usability / 8전략 최·숨·분·총 / 정·통·집·입',
  kb=[('Design','사전 예방 · 기본 설정 · 설계 내재'),('Coverage','포지티브섬 · 전 생애주기'),
      ('Usability','가시성·투명성 · 사용자 존중'),('8전략 데이터','최소화 · 숨기기 · 분리 · 총계화'),
      ('8전략 프로세스','정보제공 · 통제 · 집행 · 입증'),('vs 법 3조','설계 주체 책임 ↔ 처리자 책임')]),
dict(id='kb_safezone', new=True, subject='보안', title='개인정보 안심구역 vs 데이터안심구역', en='135 · 136회',
  defn='가명정보 등을 통제된 안전한 환경에서 분석하도록 지정한 구역 두 제도의 비교',
  kw='통제된 환경 · 반출 없이 분석',
  warn='개인정보 안심구역 근거 = 운영 가이드 (법 아님)',
  kb=[('근거','운영 가이드 ↔ 데이터산업법'),('운영','개인정보위 ↔ 과기정통부'),('대상','가명·민감정보 ↔ 미개방 데이터'),
      ('이용자','신청 연구자·기업 ↔ 누구나'),('환경','폐쇄망·망분리·MFA ↔ 클라우드 포함'),('시작',"'23.11 ↔ '22.9")]),
dict(id='kb_leak_case', new=True, imp='상', subject='보안', title='개인정보 유출사고 분석 (ISMS-P · PET 관점)', en='138컴 3교시',
  defn='유출 사고 사례를 ISMS-P 문제점, PET 관점 한계, 보완 대응으로 분석하는 문제 유형',
  kw='ISMS-P 문제점 → PET 한계 → 대응',
  kb=[('ISMS-P 구조','자율 인증 · 범위 임의 설정 · 사후심사 부실 · 인증 취소 미비'),
      ('ISMS-P 수행','서면 위주 · 샘플링·스냅샷 · 신기술 지체'),('ISMS-P 숫자','101 = 16 + 64 + 21 (ISMS 80)'),
      ('PET 한계','원본 직접 사용 · 최소 이용 미준수 · 데이터 단위 통제 부재 · 내부자 탐지 곤란'),
      ('대응','PET 비식별 · 최소권한 · 환경 분리 · UEBA·DLP → 자율·서면 → 의무·실증')]),
dict(id='kb_sbom', new=True, subject='보안', title='SBOM', en='131 · 134 · 134컴 ★최상',
  defn='소프트웨어 컴포넌트를 식별할 수 있는 메타데이터와 저작권·라이선스 등 SW 콘텐츠 정보를 포함하는 공식 SW 자재 명세서',
  kw='SW 성분표 · 컴포넌트·버전·라이선스·의존 관계 · 기계 판독',
  mnem='포맷 SPDX(라이선스)·CycloneDX(보안)·SWID / 필드 공·컴·버·고·의·작·타',
  warn='SBOM은 취약점을 찾는 도구가 아니라 목록 → 취약점 DB와 연계해야 함',
  kb=[('배경','SolarWinds · Log4Shell · XZ Utils / 미 행정명령 14028 · NTIA(2021.7)'),
      ('NTIA 3영역','데이터 필드 · 자동화 지원 · 관행·프로세스'),
      ('필수 필드','공급자명 · 컴포넌트명 · 버전 · 고유식별자 · 의존 관계 · 작성자 · 타임스탬프 (+해시)'),
      ('오픈소스 취약점','관리적(현황 부재·타이포스쿼팅·패치 지연) / 기술적(제로데이·악성코드·호환성)'),
      ('관리 방안','생성(SCA) → 검증 → 공유 → 취약점 DB 연계 → VEX → 거버넌스(OSPO)')]),
dict(id='kb_supply', new=True, subject='보안', title='SW 공급망 보안 · 제로트러스트 아키텍처', en='136회 4교시',
  defn='HW·SW·서비스 등 외부 공급자의 제품·서비스가 도입되는 과정의 보안 위협을 식별·관리하는 보안 활동',
  kw='외부 공급자 · 도입 과정 · 위협 식별·관리',
  mnem='C-SCRM 레벨 전사·프로세스·운영 / 구간 소·빌·아·배·서·운',
  kb=[('소스 코드','MFA · 최소 권한 · 커밋 서명'),('빌드','격리 · 출처 증명(SLSA)'),('아티팩트','코드 서명 · SBOM 첨부'),
      ('배포','PDP/PEP가 검사 통과한 것만'),('서드파티','JIT · 세션 단위'),('운영','런타임 모니터링 · 자동 차단'),
      ('참여자','개발사 · 공급사 · 운영사'),('핵심 문장','어느 단계도 기본 신뢰하지 않고 단계마다 신원·무결성 검증')]),
# ---------- AI 최상 (11/16 GPT 교재·보충 MD + 밤 셀테) ----------
dict(id='sec_ransom', subject='보안', title='랜섬웨어',
  kw='데이터 암호화 · 복구 대가로 금전 요구 · 가용성 훼손 · "악성코드"(해킹기법 아님)',
  warn='정의 끝말 "해킹기법" → "악성코드" · 대응 3개(EDR·제로트러스트·WAF)만 말하고 백업(3-2-1 오프라인) 빠짐 (11/16)',
  kb=[('유포','피싱메일 · 취약점 · RDP 무차별 대입'),('암호화','대칭키로 파일 암호화 · 공개키로 키 보호 (하이브리드 악용)'),
      ('이중 갈취','데이터 유출 후 공개 협박 → 기밀성까지 (가점) · 백업이 있어도 협박'),('RaaS','서비스형 랜섬웨어 · 공격 진입장벽 하락'),
      ('대응 4단계','예방(패치·교육) → 탐지(EDR) → 확산 방지(제로트러스트 횡적 이동 차단·WAF) → 복구(3-2-1·오프라인 백업)')]),
dict(id='w141db_isolation', subject='데이터베이스', title='트랜잭션 격리수준',
  kw='동시 실행 트랜잭션 간 간섭 허용 정도 · 일관성 ↔ 동시성 Trade-off · ANSI/ISO SQL 표준',
  warn='11/15 Non-Repeatable Read를 Dirty Read로 답함 · 11/16 아침 3/4(Repeatable Read 빠짐) → 밤 4/4 (철자 Committed · Serializable)',
  kb=[('Read Uncommitted','Commit 안 된 것도 읽음 → 셋 다 발생'),('Read Committed','Commit된 것만 → Dirty Read 막음'),
      ('Repeatable Read','두 번 읽어도 같은 값 → Non-Repeatable Read 막음'),('Serializable','완전 직렬 → Phantom Read까지 막음'),
      ('이상현상 3','Dirty(부정판독) · Non-Repeatable(비반복판독) · Phantom(가상판독)'),('방향','레벨↑ → 일관성↑ 동시성↓')]),
dict(id='kb_ftext', new=True, subject='AI', title='파인튜닝 확장 (PEFT · RLHF · RAFT)', en='139관 2교시 · 132컴 · 137컴 sLLM', fmt=3,
  defn='사전학습 모델을 특정 과업·도메인에 맞추는 파인튜닝의 효율화(PEFT)·정렬(RLHF·DPO)·검색 결합(RAFT) 기법',
  kw='Full FT · PEFT · LoRA · QLoRA · Instruction Tuning · RLHF(SFT → 보상모델 → PPO) · DPO · RAFT · 지식 증류 · 양자화 · 가지치기',
  mnem='RLHF 3단계 = SFT → RM → PPO',
  pair='LoRA ↔ 경량화 = 효율적 적응(모델 크기 그대로) vs 모델 압축(증류·양자화·가지치기) / RLHF ↔ DPO = 보상모델·강화학습 있음 vs 없음',
  kb=[('Full FT','전체 파라미터 업데이트','성능은 좋지만 GPU·비용이 큼'),
      ('PEFT','일부 파라미터·어댑터만 학습','적은 자원으로 맞춤'),
      ('LoRA','저랭크 행렬','가중치 변화를 작은 행렬 두 개로 근사'),
      ('QLoRA','양자화 기반 모델 + LoRA','메모리를 더 줄임'),
      ('Instruction Tuning','지시-응답 사례','지시를 잘 따르게 학습'),
      ('RLHF','SFT → 보상모델(RM) → PPO','사람 선호로 보상모델을 만들고 강화학습'),
      ('DPO','선호쌍 직접 최적화','보상모델·PPO 없이 더 단순'),
      ('RAFT','정답 문서 + 방해 문서로 FT','RAG에서 쓸 근거를 골라 답하게 훈련'),
      ('sLLM 경량화','지식 증류 · 양자화 · 가지치기','모델 자체를 작게'),
      ('FT 한계','데이터 품질 · 비용 · 재학습 · 과적합 · 망각 · 데이터 누출','지식이 바뀌면 다시 학습해야 함')]),
dict(id='kb_aieth2020', new=True, imp='최상', subject='AI', title='인공지능 윤리기준 (2020)', en='과기정통부 · 129관 1교시 · 136관 4교시 ★최상', fmt=3,
  # 1/1 시내 요청: 옛 기준이 자꾸 외워져서 앞면에서 두음·키워드를 뺌(학원: 옛날 것 쓰면 안 됨). 내용은 펼침에만
  defn='옛 기준(2020)이라 답안에는 2026년판(3대 가치 · 7대 원칙)을 써요. 이 카드는 기출 읽기용이에요',
  kw='옛 기준(2020) · 답안에는 2026년판',
  mnem='',
  pair='2020 ↔ 2026 = 3원칙·10요건 vs 3가치·7원칙 · 기술의 합목적성 → 인류의 지속가능성',
  kb=[('2020년 정의','최고 가치인 인간성(Humanity)을 위한 3대 기본원칙과 10대 핵심요건','과기정통부 · 개발~활용 전 과정'),
      ('3대 기본원칙','인간의 존엄성 · 사회의 공공선 · 기술의 합목적성','사람 · 사회 · 기술 순서'),
      ('10대 요건 앞 5','인권 보장 · 프라이버시 보호 · 다양성 존중 · 침해 금지 · 공공성',''),
      ('10대 요건 뒤 5','연대성 · 데이터 관리 · 책임성 · 안전성 · 투명성',''),
      ('연대성','다양한 집단의 관계 연대 · 미래 세대 배려',''),
      ('생성형 역기능','환각 · 딥페이크 · 저작권 · 개인정보 유출 · 편향 · 악용 · 격차·일자리',''),
      ('역기능 대응','편향 → 공정성 평가 / 프라이버시 → PET / 불투명 → XAI / 환각 → RAG / 책임 → 거버넌스·감사 로그','문제와 대응을 짝으로')]),
dict(id='kb_aieth2026', new=True, subject='AI', title='대한민국 인공지능 윤리원칙 (2026)', en='3대 가치 · 7대 원칙', fmt=3,
  defn='AI 개발·활용 과정에서 인간의 존엄성과 권리를 보호하고 사회적 신뢰를 확보하기 위한 3대 가치와 7대 원칙의 자율적 실천 원칙 (2026)',
  kw='2026 · 자율적 실천 원칙 · 3대 가치 · 7대 원칙 · 인간 존엄·권리 보호 · 사회적 신뢰',
  mnem='존공지 = 인간의 존엄성 · 사회의 공공선 · 인류의 지속가능성 / 인프공책안신투 = 인간중심성 · 프라이버시 보호 · 공정성·포용성 · 책임성 · 안전성 · 신뢰성 · 투명성',
  pair='2026 ↔ 2020 = 3가치·7원칙 vs 3원칙·10요건 / 공정성 ≠ 공공성',
  kb=[('인간중심성','사람의 판단·선택·자율성','AI가 사람을 대신 결정하지 않게'),
      ('프라이버시 보호','개인정보 · 사생활',''),
      ('공정성·포용성','편향·차별 방지 · 다양한 사람 포용','"공" = 공정성 (공공성 아님)'),
      ('책임성','결과 책임 · 책임 주체 명확화',''),
      ('안전성','위해·사고·위험 최소화',''),
      ('신뢰성','일관되고 믿을 수 있는 작동',''),
      ('투명성','사용 사실 · 결과 · 한계 공개','')]),
dict(id='kb_aigov', new=True, imp='최상', subject='AI', title='AI윤리 및 AI 거버넌스', en='131관 2교시 ★최상 · 137관 1교시', fmt=3,
  defn='AI 거버넌스: AI 전 생애주기의 윤리·법규·위험·성과를 관리하기 위한 원칙·조직·프로세스 기반 관리체계',
  kw='윤리 = 무엇을 지키나(가치·원칙) / 거버넌스 = 어떻게 지키게 관리하나 · 원칙·조직·프로세스 · 전 생애주기 · 책임 소재 · ISO/IEC 42001 · AI 기본법 · EU AI Act',
  mnem='기윤사 = 기술 → 윤리 → 사회·법 (계층형 모형, Gasser & Almeida)',
  pair='AI 윤리 ↔ AI 거버넌스 = 가치·규범 vs 관리·통제 체계 / IT ↔ 데이터 ↔ AI 거버넌스 = COBIT · DAMA-DMBOK · ISO/IEC 42001',
  kb=[('구성요소','원칙·정책 · 조직·책임 · 프로세스 · 기술적 통제 · 감사·증빙','위원회·R&R, 기획~폐기 승인, XAI·편향 탐지, 로그'),
      ('3계층','기술 · 윤리 · 사회·법','아래 장치 → 가운데 약속 → 위 강제'),
      ('윤리 vs 거버넌스: 질문','무엇이 바람직한가 ↔ 누가 어떻게 책임지는가',''),
      ('윤리 vs 거버넌스: 주체','개발자·서비스 제공자 ↔ 경영진·위원회',''),
      ('표준','ISO/IEC 42001','AI 경영시스템(AIMS)'),
      ('한국 AI 기본법','2026.1 시행 · 고영향 AI','용도 기준, 금지 등급 없음'),
      ('EU AI Act','금지 · 고위험 · 제한 · 최소','위험 기반 4단계'),
      ('대응 4단(학원)','식별 → 조직 → 프로세스 → 증빙','')]),
]

# 11/17 최상·상 v18 카드 57장 정식 변환
from kb_v18_a import TOPICS_A
from kb_v18_b import TOPICS_B
from kb_v18_c import TOPICS_C
TOPICS += TOPICS_A + TOPICS_B + TOPICS_C
from kb_v18_d import TOPICS_D, TOPICS_D_NEW
TOPICS += TOPICS_D + TOPICS_D_NEW
from kb_v18_e import TOPICS_E, TOPICS_E2
TOPICS += TOPICS_E + TOPICS_E2
from kb_ai_split import TOPICS_AI
TOPICS += TOPICS_AI
# 11/18 저녁 저장 — 매일 보강 10장
from kb_v18_f import TOPICS_F
TOPICS += TOPICS_F
# 11/19 저녁 저장 — 오늘 공부 새 카드 + 매일 보강 10장
from kb_v18_g import TOPICS_G_NEW, TOPICS_G
TOPICS += TOPICS_G_NEW + TOPICS_G
# 11/20 저녁 저장 — 오늘 공부 카드(3칸 정식 13 + 새로 5) + 매일 보강 10장
from kb_v18_h import TOPICS_H_NEW, TOPICS_H
TOPICS += TOPICS_H_NEW + TOPICS_H
# 11/21 저녁 저장 — 매일 보강 10장 (학원 배지 없는 v18 카드, v18 원본 기준)
from kb_v18_i import TOPICS_I
TOPICS += TOPICS_I
# 11/22 저녁 저장 — 오늘 공부(ISP·ISMP·경영환경분석·가치사슬) + 매일 보강 10장
from kb_v18_j import TOPICS_J_NEW, TOPICS_J
TOPICS += TOPICS_J_NEW + TOPICS_J
from kb_v18_k import TOPICS_K_NEW, TOPICS_K, RELATED_ADD as _REL_K
TOPICS += TOPICS_K_NEW + TOPICS_K
for _t in TOPICS:
    if _t['id'] in _REL_K:
        _t['related'] = list(dict.fromkeys(list(_t.get('related') or []) + _REL_K[_t['id']]))
# 11/24 저녁 저장 — 오늘 공부(아웃소싱·거버넌스 vs ITSM·투자분석) + 11/23 점검 지적분(PM 체계·WBS·Scope Creep·BCP·DRS) + 매일 보강 10장
from kb_v18_l import TOPICS_L_NEW, TOPICS_L, RELATED_ADD as _REL_L
TOPICS += TOPICS_L_NEW + TOPICS_L
for _t in TOPICS:
    if _t['id'] in _REL_L:
        _t['related'] = list(dict.fromkeys(list(_t.get('related') or []) + _REL_L[_t['id']]))
# 11/25 저녁 저장 — 오늘 공부(BSC·IT-ROI 보강 · IT 투자분석 · IT투자평가) + 매일 보강 10장
from kb_v18_m import TOPICS_M_NEW, TOPICS_M_UPD, TOPICS_M_FIX, TOPICS_M, UPD_IDS as _UPD_M, RELATED_ADD as _REL_M
TOPICS = [t for t in TOPICS if t['id'] not in _UPD_M] + TOPICS_M_UPD + TOPICS_M_FIX + TOPICS_M_NEW + TOPICS_M
for _t in TOPICS:
    if _t['id'] in _REL_M:
        _t['related'] = list(dict.fromkeys(list(_t.get('related') or []) + _REL_M[_t['id']]))
# 11/26 저녁 저장 — 오늘 공부 기록 없음 · 매일 보강 10장
from kb_v18_n import TOPICS_N, TOPICS_N_FIX, UPD_IDS as _UPD_N, RELATED_ADD as _REL_N
TOPICS = [t for t in TOPICS if t['id'] not in _UPD_N] + TOPICS_N_FIX + TOPICS_N
for _t in TOPICS:
    if _t['id'] in _REL_N:
        _t['related'] = list(dict.fromkeys(list(_t.get('related') or []) + _REL_N[_t['id']]))
# 11/27 저녁 저장 — 오늘 공부(애자일·스크럼 → 스크럼 보강) · 매일 보강 10장
from kb_v18_o import TOPICS_O, TOPICS_O_FIX, UPD_IDS as _UPD_O, RELATED_ADD as _REL_O
TOPICS = [t for t in TOPICS if t['id'] not in _UPD_O] + TOPICS_O_FIX + TOPICS_O
for _t in TOPICS:
    if _t['id'] in _REL_O:
        _t['related'] = list(dict.fromkeys(list(_t.get('related') or []) + _REL_O[_t['id']]))
# 11/28 저녁 저장 — 오늘 공부(BCM·BCP·BIA·DRS 통합 복습 → 4장 보강 + 비교 카드 4장) · 매일 보강(남은 v18 개념 카드 1장)
from kb_v18_p import TOPICS_P_FIX, TOPICS_P_NEW, TOPICS_P, UPD_IDS as _UPD_P, RELATED_ADD as _REL_P
TOPICS = [t for t in TOPICS if t['id'] not in _UPD_P] + TOPICS_P_FIX + TOPICS_P_NEW + TOPICS_P
for _t in TOPICS:
    if _t['id'] in _REL_P:
        _t['related'] = list(dict.fromkeys(list(_t.get('related') or []) + _REL_P[_t['id']]))
# 11/30 저녁 저장 — 오늘 공부(SCM·AI 재고·납기 지연·CCM·대가산정·ISMP 수립비·Cloud Agnostic·IaC·CMP·클라우드 DR·FinOps·Ops 통합·STP + 멀티클라우드 보강) · 매일 보강(warn 옛 기록 정리 10장)
from kb_v18_q import TOPICS_Q_NEW, TOPICS_Q_UPD, TOPICS_Q_FIX, UPD_IDS as _UPD_Q, RELATED_ADD as _REL_Q
TOPICS = [t for t in TOPICS if t['id'] not in _UPD_Q] + TOPICS_Q_UPD + TOPICS_Q_FIX + TOPICS_Q_NEW
for _t in TOPICS:
    if _t['id'] in _REL_Q:
        _t['related'] = list(dict.fromkeys(list(_t.get('related') or []) + _REL_Q[_t['id']]))
# 12/01 저녁 저장 — 오늘 공부(SW 요구공학: SRS·RTM·정/역방향 추적성·요구사항 관리·도출기법·ISO 25010·성능 요구사항·AI 요구사항 관리·드리프트 + 요구공학 보강) · 매일 보강(warn 옛 기록 정리 남은 6장)
from kb_v18_r import TOPICS_R_NEW, TOPICS_R_UPD, TOPICS_R_FIX, UPD_IDS as _UPD_R, RELATED_ADD as _REL_R
TOPICS = [t for t in TOPICS if t['id'] not in _UPD_R] + TOPICS_R_UPD + TOPICS_R_FIX + TOPICS_R_NEW
for _t in TOPICS:
    if _t['id'] in _REL_R:
        _t['related'] = list(dict.fromkeys(list(_t.get('related') or []) + _REL_R[_t['id']]))
# 12/02 저녁 저장 — 오늘 공부(SW 형상관리: 기준선·FTR·FCA vs PCA·기준선 vs 버전·FTR vs 형상감사 + 형상관리 보강) · 매일 보강(대상 없음)
from kb_v18_s import TOPICS_S_NEW, TOPICS_S_UPD, TOPICS_S_FIX, UPD_IDS as _UPD_S, RELATED_ADD as _REL_S
TOPICS = [t for t in TOPICS if t['id'] not in _UPD_S] + TOPICS_S_UPD + TOPICS_S_FIX + TOPICS_S_NEW
for _t in TOPICS:
    if _t['id'] in _REL_S:
        _t['related'] = list(dict.fromkeys(list(_t.get('related') or []) + _REL_S[_t['id']]))
# 12/03 저녁 저장 — 오늘 공부(SW 품질보증 묶음: SQA·QM·QA vs QC·V&V·프로세스 vs 제품 품질·인스펙션·인스펙션 vs 워크스루·좋은 SW 4특징·보안 품질·품질 측정지표 + SW 생명주기 단계별 산출물·기준선·FTR vs CCB + ISO 25010·품질비용·FTR 보강) · 매일 보강(대상 없음)
from kb_v18_t import TOPICS_T_NEW, TOPICS_T_UPD, TOPICS_T_FIX, UPD_IDS as _UPD_T, RELATED_ADD as _REL_T
TOPICS = [t for t in TOPICS if t['id'] not in _UPD_T] + TOPICS_T_UPD + TOPICS_T_FIX + TOPICS_T_NEW
for _t in TOPICS:
    if _t['id'] in _REL_T:
        _t['related'] = list(dict.fromkeys(list(_t.get('related') or []) + _REL_T[_t['id']]))
# 12/05 저녁 저장 — 12/04 공부분(무중단 배포 · Rolling vs Blue-Green vs Canary · 프록시 vs LB · 카나리 vs A/B vs 스모크 · CI/CD · CI vs Delivery vs Deployment + RTM 보강) · 매일 보강(대상 없음)
from kb_v18_u import TOPICS_U_NEW, TOPICS_U_UPD, TOPICS_U_FIX, UPD_IDS as _UPD_U, RELATED_ADD as _REL_U
TOPICS = [t for t in TOPICS if t['id'] not in _UPD_U] + TOPICS_U_UPD + TOPICS_U_FIX + TOPICS_U_NEW
for _t in TOPICS:
    if _t['id'] in _REL_U:
        _t['related'] = list(dict.fromkeys(list(_t.get('related') or []) + _REL_U[_t['id']]))
# 12/06 저녁 저장 — 12/05 공부분(SW 아키텍처 분석 · 4+1 뷰 · ATAM · 뷰 vs 스타일 · ATAM vs CBAM · 테스트 vs 코드 커버리지) · 매일 보강(대상 없음)
from kb_v18_v import TOPICS_V_NEW, TOPICS_V_UPD, TOPICS_V_FIX, UPD_IDS as _UPD_V, RELATED_ADD as _REL_V
TOPICS = [t for t in TOPICS if t['id'] not in _UPD_V] + TOPICS_V_UPD + TOPICS_V_FIX + TOPICS_V_NEW
for _t in TOPICS:
    if _t['id'] in _REL_V:
        _t['related'] = list(dict.fromkeys(list(_t.get('related') or []) + _REL_V[_t['id']]))
# 12/07 저녁 저장 — 오늘 공부(DS ① 클라우드 기초·가상화: DaaS · VDI vs DaaS · 하이퍼바이저 · VM vs 컨테이너 · 스토리지 가상화 · PaaS vs FaaS · 멀티 vs 하이브리드 · HPA vs VPA vs CA + Service/Deployment Model · 쿠버네티스 · 멀티클라우드 보강) · 매일 보강(대상 없음)
from kb_v18_w import TOPICS_W_NEW, TOPICS_W_UPD, TOPICS_W_FIX, UPD_IDS as _UPD_W, RELATED_ADD as _REL_W
TOPICS = [t for t in TOPICS if t['id'] not in _UPD_W] + TOPICS_W_UPD + TOPICS_W_FIX + TOPICS_W_NEW
for _t in TOPICS:
    if _t['id'] in _REL_W:
        _t['related'] = list(dict.fromkeys(list(_t.get('related') or []) + _REL_W[_t['id']]))
# 12/08 저녁 저장 — 오늘 공부(DS ②: 오토 스케일링 · 클라우드 네이티브 · 네이티브 보안 · 지속가능한 민첩성 · 이전 vs 네이티브 + 서버리스·쿠버네티스 보강) · 매일 보강(대상 없음)
from kb_v18_x import TOPICS_X_NEW, TOPICS_X_UPD, TOPICS_X_FIX, UPD_IDS as _UPD_X, RELATED_ADD as _REL_X
TOPICS = [t for t in TOPICS if t['id'] not in _UPD_X] + TOPICS_X_UPD + TOPICS_X_FIX + TOPICS_X_NEW
for _t in TOPICS:
    if _t['id'] in _REL_X:
        _t['related'] = list(dict.fromkeys(list(_t.get('related') or []) + _REL_X[_t['id']]))
# 12/08 밤 학생 요청 — DS 블록체인 미리 넣기(저장 방식 비교 · CBDC · NFT · 스마트 컨트랙트 · DeFi · 스테이블코인 · 토큰증권 + 블록체인·합의·퍼블릭 vs 프라이빗 두음 보강)
from kb_v18_y import TOPICS_Y_NEW, TOPICS_Y_UPD, TOPICS_Y_FIX, UPD_IDS as _UPD_Y, RELATED_ADD as _REL_Y
TOPICS = [t for t in TOPICS if t['id'] not in _UPD_Y] + TOPICS_Y_UPD + TOPICS_Y_FIX + TOPICS_Y_NEW
for _t in TOPICS:
    if _t['id'] in _REL_Y:
        _t['related'] = list(dict.fromkeys(list(_t.get('related') or []) + _REL_Y[_t['id']]))
# 12/09 저녁 저장 — 오늘 공부(DS ③ AI: 에이전틱 AI · MAS · 피지컬 AI · 멀티모달 LLM · 온톨로지) + 12/8 22시 이후 MD(IaC · 클라우드 스토리지 · ISO 27017:2026) · 매일 보강(대상 없음)
from kb_v18_z import TOPICS_Z_NEW, TOPICS_Z_UPD, TOPICS_Z_FIX, UPD_IDS as _UPD_Z, RELATED_ADD as _REL_Z
_OLD_REL_Z = {t['id']: list(t.get('related') or []) for t in TOPICS if t['id'] in _UPD_Z}
for _t in TOPICS_Z_UPD + TOPICS_Z_FIX:
    _t['related'] = list(dict.fromkeys(_OLD_REL_Z.get(_t['id'], []) + list(_t.get('related') or [])))
TOPICS = [t for t in TOPICS if t['id'] not in _UPD_Z] + TOPICS_Z_UPD + TOPICS_Z_FIX + TOPICS_Z_NEW
for _t in TOPICS:
    if _t['id'] in _REL_Z:
        _t['related'] = list(dict.fromkeys(list(_t.get('related') or []) + _REL_Z[_t['id']]))
# 12/10 저녁 저장 — 오늘 공부(DS ④ AI 인프라·엣지: AIDC·All-reduce · AI 슈퍼컴퓨팅 · QML · 엣지 · MEC) · 매일 보강(대상 없음)
from kb_v18_aa import TOPICS_AA_NEW, TOPICS_AA_UPD, TOPICS_AA_FIX, UPD_IDS as _UPD_AA, RELATED_ADD as _REL_AA
_OLD_REL_AA = {t['id']: list(t.get('related') or []) for t in TOPICS if t['id'] in _UPD_AA}
for _t in TOPICS_AA_UPD + TOPICS_AA_FIX:
    _t['related'] = list(dict.fromkeys(_OLD_REL_AA.get(_t['id'], []) + list(_t.get('related') or [])))
TOPICS = [t for t in TOPICS if t['id'] not in _UPD_AA] + TOPICS_AA_UPD + TOPICS_AA_FIX + TOPICS_AA_NEW
for _t in TOPICS:
    if _t['id'] in _REL_AA:
        _t['related'] = list(dict.fromkeys(list(_t.get('related') or []) + _REL_AA[_t['id']]))
# 🆕 최근 받은 것 필터: 그날 저녁 저장에서 추가·보강한 카드 id (매일 저녁 저장이 새로 덮어쓴다)
# 12/11 낮 추가 — 클라우드 네이티브 성숙도 모델(시내 요청)
from kb_v18_ab import TOPICS_AB_NEW, RELATED_ADD as _REL_AB
TOPICS = TOPICS + TOPICS_AB_NEW
for _t in TOPICS:
    if _t['id'] in _REL_AB:
        _t['related'] = list(dict.fromkeys(list(_t.get('related') or []) + _REL_AB[_t['id']]))
# 12/11 저녁 저장 — 오늘 공부(DS ⑤ API·웹 서비스) + 12/10 MD 새 판(MEC·엣지 vs 클라우드) · 매일 보강(대상 없음)
from kb_v18_ac import TOPICS_AC_NEW, TOPICS_AC_UPD, TOPICS_AC_FIX, UPD_IDS as _UPD_AC, RELATED_ADD as _REL_AC
_OLD_REL_AC = {t['id']: list(t.get('related') or []) for t in TOPICS if t['id'] in _UPD_AC}
for _t in TOPICS_AC_UPD + TOPICS_AC_FIX:
    _t['related'] = list(dict.fromkeys(_OLD_REL_AC.get(_t['id'], []) + list(_t.get('related') or [])))
TOPICS = [t for t in TOPICS if t['id'] not in _UPD_AC] + TOPICS_AC_UPD + TOPICS_AC_FIX + TOPICS_AC_NEW
for _t in TOPICS:
    if _t['id'] in _REL_AC:
        _t['related'] = list(dict.fromkeys(list(_t.get('related') or []) + _REL_AC[_t['id']]))
# 12/12 저녁 저장 — 관리자 점검: 12/11 MD 새 판의 디지털 역기능 · 매일 보강(대상 없음)
from kb_v18_ad import TOPICS_AD_NEW
TOPICS = TOPICS + TOPICS_AD_NEW
# 12/13 저녁 저장 — 12/12 22시 이후 MD(가트너 2027 복습)로 가트너 카드 보강 · 매일 보강(대상 없음)
from kb_v18_ae import TOPICS_AE_NEW, TOPICS_AE_UPD, TOPICS_AE_FIX, UPD_IDS as _UPD_AE
_OLD_REL_AE = {t['id']: list(t.get('related') or []) for t in TOPICS if t['id'] in _UPD_AE}
for _t in TOPICS_AE_UPD:
    _t['related'] = list(dict.fromkeys(_OLD_REL_AE.get(_t['id'], []) + list(_t.get('related') or [])))
TOPICS = [t for t in TOPICS if t['id'] not in _UPD_AE] + TOPICS_AE_UPD + TOPICS_AE_FIX + TOPICS_AE_NEW
RECENT = [t['id'] for t in TOPICS_AE_NEW + TOPICS_AE_UPD + TOPICS_AE_FIX]
# 12/14 저녁 저장 — 오늘 공부(AI 학습데이터 품질관리·앙상블·PR vs ROC) + 12/13 22시 이후 MD(월드모델·SLAM·지오패트리에이션, FinOps FOCUS) · 매일 보강(대상 없음)
from kb_v18_af import TOPICS_AF_NEW, TOPICS_AF_UPD, TOPICS_AF_FIX, UPD_IDS as _UPD_AF, RELATED_ADD as _REL_AF
_OLD_REL_AF = {t['id']: list(t.get('related') or []) for t in TOPICS if t['id'] in _UPD_AF}
for _t in TOPICS_AF_UPD:
    _t['related'] = list(dict.fromkeys(_OLD_REL_AF.get(_t['id'], []) + list(_t.get('related') or [])))
TOPICS = [t for t in TOPICS if t['id'] not in _UPD_AF] + TOPICS_AF_UPD + TOPICS_AF_FIX + TOPICS_AF_NEW
for _t in TOPICS:
    if _t['id'] in _REL_AF:
        _t['related'] = list(dict.fromkeys(list(_t.get('related') or []) + _REL_AF[_t['id']]))
RECENT = [t['id'] for t in TOPICS_AF_NEW + TOPICS_AF_UPD + TOPICS_AF_FIX]
# 12/15 저녁 저장 — 오늘 공부(AI 기본법·고영향 AI·XAI, 윤리·거버넌스 보강) + 12/14 MD 새 판(과적합·과소적합·L1/L2 정규화·편향 vs 분산, 앙상블 기초 용어) · 매일 보강(대상 없음)
import copy as _copy_ag
from kb_v18_ag import TOPICS_AG_NEW, PATCH_AG
TOPICS_AG_UPD = []
for _t in TOPICS:
    if _t['id'] in PATCH_AG:
        _c = _copy_ag.deepcopy(_t); PATCH_AG[_t['id']](_c); TOPICS_AG_UPD.append(_c)
_UPD_AG = {t['id'] for t in TOPICS_AG_UPD}
TOPICS = [t for t in TOPICS if t['id'] not in _UPD_AG] + TOPICS_AG_UPD + TOPICS_AG_NEW
RECENT = [t['id'] for t in TOPICS_AG_NEW + TOPICS_AG_UPD]
# 12/16 저녁 저장 — 오늘 공부(RAG 복습 · 벡터 DB · ANN · HNSW · IVF · Transformer · Self-Attention · MoE · Physical AI vs 생성형 AI) + AI 기본법 두음 탭 반영 · 매일 보강(대상 없음)
import copy as _copy_ah
from kb_v18_ah import TOPICS_AH_NEW, PATCH_AH
TOPICS_AH_UPD = []
for _t in TOPICS:
    if _t['id'] in PATCH_AH:
        _c = _copy_ah.deepcopy(_t); PATCH_AH[_t['id']](_c); TOPICS_AH_UPD.append(_c)
_UPD_AH = {t['id'] for t in TOPICS_AH_UPD}
TOPICS = [t for t in TOPICS if t['id'] not in _UPD_AH] + TOPICS_AH_UPD + TOPICS_AH_NEW
RECENT = [t['id'] for t in TOPICS_AH_NEW + TOPICS_AH_UPD]
# 12/17 저녁 저장 — 오늘 공부(AI 프라이버시 리스크 관리 모델 · AI TRiSM) + 12/16 밤 거버넌스 보완(NIST AI RMF · ISO 42001 · 42001 vs 23894 vs RMF) · 매일 보강(대상 없음)
from kb_v18_ai import TOPICS_AI_NEW, TOPICS_AI_UPD
_UPD_AI = {t['id'] for t in TOPICS_AI_UPD}
TOPICS = [t for t in TOPICS if t['id'] not in _UPD_AI] + TOPICS_AI_UPD + TOPICS_AI_NEW
RECENT = [t['id'] for t in TOPICS_AI_NEW + TOPICS_AI_UPD]
# 12/17 추가 저장(12/18 새벽) — 시내 확인으로 12/17 공부 OWASP LLM Top 10(2026) · 프롬프트 인젝션 · MCP 보안 · PET (저녁 저장이 '일지 기록 없음'으로 뺀 것)
import copy as _copy_aj
from kb_v18_aj import TOPICS_AJ_NEW, PATCH_AJ
TOPICS_AJ_UPD = []
for _t in TOPICS:
    if _t['id'] in PATCH_AJ:
        _c = _copy_aj.deepcopy(_t); PATCH_AJ[_t['id']](_c); TOPICS_AJ_UPD.append(_c)
_UPD_AJ = {t['id'] for t in TOPICS_AJ_UPD}
TOPICS = [t for t in TOPICS if t['id'] not in _UPD_AJ] + TOPICS_AJ_UPD + TOPICS_AJ_NEW
# 12/18 저녁 저장 — 오늘 공부(정보시스템 감리·AI 감리 · 기술/추론통계 · 표본·추정·CLT · 가설검정 · t-검정 · 회귀 · 다중공선성 · 등분산성 · 상관/인과 · 카이제곱 · ANOVA · 베이즈) + 두음 탭 123~136 · 매일 보강(대상 없음)
import copy as _copy_ak
from kb_v18_ak import TOPICS_AK_NEW, PATCH_AK
TOPICS_AK_UPD = []
for _t in TOPICS:
    if _t['id'] in PATCH_AK:
        _c = _copy_ak.deepcopy(_t); PATCH_AK[_t['id']](_c); TOPICS_AK_UPD.append(_c)
_UPD_AK = {t['id'] for t in TOPICS_AK_UPD}
TOPICS = [t for t in TOPICS if t['id'] not in _UPD_AK] + TOPICS_AK_UPD + TOPICS_AK_NEW
RECENT = [t['id'] for t in TOPICS_AK_NEW + TOPICS_AK_UPD]
# 12/19 저녁 저장 — 오늘(토) 일지 공부 기록 없음 · 12/19 AI 기술 전체 관계도 MD·HTML은 보충 지도(공부 기록 아님)라 links.json만 · 매일 보강(대상 없음)
RECENT = []
# 12/20 저녁 저장 — 오늘(일) 일지 공부 기록 없음 · 02_정리MD 새 파일은 학원 AI 모의고사 문제·내 답안(답안 기록이라 카드 출처 X) · 매일 보강(대상 없음)
RECENT = []
# 12/21 저녁 저장 — 오늘(월) 일지 공부 기록 없음(아침 지시·교재 준비만) · 12/20 밤 MD 셀프 어텐션 → Self-Attention 카드 보강 · 매일 보강(대상 없음)
import copy as _copy_al
from kb_v18_al import TOPICS_AL_NEW, PATCH_AL
TOPICS_AL_UPD = []
for _t in TOPICS:
    if _t['id'] in PATCH_AL:
        _c = _copy_al.deepcopy(_t); PATCH_AL[_t['id']](_c); TOPICS_AL_UPD.append(_c)
_UPD_AL = {t['id'] for t in TOPICS_AL_UPD}
TOPICS = [t for t in TOPICS if t['id'] not in _UPD_AL] + TOPICS_AL_UPD + TOPICS_AL_NEW
RECENT = [t['id'] for t in TOPICS_AL_NEW + TOPICS_AL_UPD]
# 12/21 다시 저장(22시 감리 뒤) — 2026-12-21 정보보안 MD: 제로트러스트·N2SF·접근통제 보강 + 비교 3장 · 시내 암기송 두음 4개(판제집·식기네시응데·준등위보평·인마경)
import copy as _copy_am
from kb_v18_am import TOPICS_AM_NEW, PATCH_AM
TOPICS_AM_UPD = []
for _t in TOPICS:
    if _t['id'] in PATCH_AM:
        _c = _copy_am.deepcopy(_t); PATCH_AM[_t['id']](_c); TOPICS_AM_UPD.append(_c)
_UPD_AM = {t['id'] for t in TOPICS_AM_UPD}
TOPICS = [t for t in TOPICS if t['id'] not in _UPD_AM] + TOPICS_AM_UPD + TOPICS_AM_NEW
RECENT = [t['id'] for t in TOPICS_AM_NEW + TOPICS_AM_UPD]
# 12/22 저녁 저장 — 오늘 공부(KISA AI 보안 안내서 · OWASP Agentic Top 10 · 자율형 AI 통제·HITL/HOTL · AI 자율 공격과 방어·자율 침투테스트) + ZT 보강 · Transformer 두음 풀이 두음 탭에 맞춤 · 매일 보강(대상 없음)
import copy as _copy_an
from kb_v18_an import TOPICS_AN_NEW, PATCH_AN
TOPICS_AN_UPD = []
for _t in TOPICS:
    if _t['id'] in PATCH_AN:
        _c = _copy_an.deepcopy(_t); PATCH_AN[_t['id']](_c); TOPICS_AN_UPD.append(_c)
_UPD_AN = {t['id'] for t in TOPICS_AN_UPD}
TOPICS = [t for t in TOPICS if t['id'] not in _UPD_AN] + TOPICS_AN_UPD + TOPICS_AN_NEW
RECENT = [t['id'] for t in TOPICS_AN_NEW + TOPICS_AN_UPD]
# 12/23 저녁 저장 — 오늘 공부(비인간 신원관리 · PET 개별 기술) + N2SF 절차 풀이를 두음 탭(위협식별)에 맞춤 · 매일 보강(대상 없음)
import copy as _copy_ao
from kb_v18_ao import TOPICS_AO_NEW, PATCH_AO
TOPICS_AO_UPD = []
for _t in TOPICS:
    if _t['id'] in PATCH_AO:
        _c = _copy_ao.deepcopy(_t); PATCH_AO[_t['id']](_c); TOPICS_AO_UPD.append(_c)
_UPD_AO = {t['id'] for t in TOPICS_AO_UPD}
TOPICS = [t for t in TOPICS if t['id'] not in _UPD_AO] + TOPICS_AO_UPD + TOPICS_AO_NEW
RECENT = [t['id'] for t in TOPICS_AO_NEW + TOPICS_AO_UPD]
# 12/24 저녁 저장 — 오늘 공부(랜섬웨어 · APT·킬체인·ATT&CK · DDoS · 디지털 포렌식 · AI 프라이버시 리스크·PIA · SIEM/SOAR·ASM·CTEM · PET 복습) + 두음 탭 새 두음 2개(비가불교·신원하측봉) · 매일 보강(대상 없음)
import copy as _copy_ap
from kb_v18_ap import TOPICS_AP_NEW, PATCH_AP
TOPICS_AP_UPD = []
for _t in TOPICS:
    if _t['id'] in PATCH_AP:
        _c = _copy_ap.deepcopy(_t); PATCH_AP[_t['id']](_c); TOPICS_AP_UPD.append(_c)
_UPD_AP = {t['id'] for t in TOPICS_AP_UPD}
TOPICS = [t for t in TOPICS if t['id'] not in _UPD_AP] + TOPICS_AP_UPD + TOPICS_AP_NEW
RECENT = [t['id'] for t in TOPICS_AP_NEW + TOPICS_AP_UPD]
# 12/25 저녁 저장 — 오늘 공부(ISMS-P 수립·운영/인증 절차 · 간편·강화인증 · 정보통신망법 개정 · PQC · 암호 민첩성) + 복습(랜섬웨어 공격 흐름 · ASI06·09·10 · 파인튜닝/PEFT) · 새 두음 없음 · 매일 보강(대상 없음)
import copy as _copy_aq
from kb_v18_aq import TOPICS_AQ_NEW, PATCH_AQ
TOPICS_AQ_UPD = []
for _t in TOPICS:
    if _t['id'] in PATCH_AQ:
        _c = _copy_aq.deepcopy(_t); PATCH_AQ[_t['id']](_c); TOPICS_AQ_UPD.append(_c)
_UPD_AQ = {t['id'] for t in TOPICS_AQ_UPD}
TOPICS = [t for t in TOPICS if t['id'] not in _UPD_AQ] + TOPICS_AQ_UPD + TOPICS_AQ_NEW
RECENT = [t['id'] for t in TOPICS_AQ_NEW + TOPICS_AQ_UPD]
# 12/26 저녁 저장 — 오늘 공부(보안 1교시 10문제 + 주간 필수 토픽 인출): 변조 vs 위조 · HNDL 추가, NHI 새 두음(등권모회폐) 등 보강 11장 · 매일 보강(대상 없음)
import copy as _copy_ar
from kb_v18_ar import TOPICS_AR_NEW, PATCH_AR
TOPICS_AR_UPD = []
for _t in TOPICS:
    if _t['id'] in PATCH_AR:
        _c = _copy_ar.deepcopy(_t); PATCH_AR[_t['id']](_c); TOPICS_AR_UPD.append(_c)
_UPD_AR = {t['id'] for t in TOPICS_AR_UPD}
TOPICS = [t for t in TOPICS if t['id'] not in _UPD_AR] + TOPICS_AR_UPD + TOPICS_AR_NEW
RECENT = [t['id'] for t in TOPICS_AR_NEW + TOPICS_AR_UPD]
# 12/27 저녁 저장 — 오늘 공부(학원 보안 모의 1교시 8문제 · 2교시 3문제): AER · AI 퍼플팀 · ECC vs RSA · 개인정보 안전성 확보조치 추가, 접근통제 모델·ASI 접점 등 보강 8장 · 기밀 컴퓨팅 관계도 · 새 두음 없음 · 매일 보강(대상 없음)
import copy as _copy_as
from kb_v18_as import TOPICS_AS_NEW, PATCH_AS
TOPICS_AS_UPD = []
for _t in TOPICS:
    if _t['id'] in PATCH_AS:
        _c = _copy_as.deepcopy(_t); PATCH_AS[_t['id']](_c); TOPICS_AS_UPD.append(_c)
_UPD_AS = {t['id'] for t in TOPICS_AS_UPD}
TOPICS = [t for t in TOPICS if t['id'] not in _UPD_AS] + TOPICS_AS_UPD + TOPICS_AS_NEW
RECENT = [t['id'] for t in TOPICS_AS_NEW + TOPICS_AS_UPD]
# 12/28 저녁 저장 — 오늘 공부(정규화 · 무결성 · 반정규화 · 데이터 모델링 · CRUD): 함수 종속 · 무결성 · 모델링 · 엔티티 · 식별/비식별 · CRUD 추가, 정규화·반정규화·비교·NHI 보강 · 새 두음 없음 · 매일 보강(대상 없음)
import copy as _copy_at
from kb_v18_at import TOPICS_AT_NEW, PATCH_AT
TOPICS_AT_UPD = []
for _t in TOPICS:
    if _t['id'] in PATCH_AT:
        _c = _copy_at.deepcopy(_t); PATCH_AT[_t['id']](_c); TOPICS_AT_UPD.append(_c)
_UPD_AT = {t['id'] for t in TOPICS_AT_UPD}
TOPICS = [t for t in TOPICS if t['id'] not in _UPD_AT] + TOPICS_AT_UPD + TOPICS_AT_NEW
RECENT = [t['id'] for t in TOPICS_AT_NEW + TOPICS_AT_UPD]

# 12/29 저녁 저장 — 오늘 공부(트랜잭션·ACID · 격리수준 · 병행제어 · 교착상태 · 회복기법): MVCC · 타임스탬프 순서 기법 · 낙관적 검증 추가, 보강 13장(12/28 MD 보완분·두음 탭 새 확정 두음 포함) · 매일 보강(대상 없음)
import copy as _copy_au
from kb_v18_au import TOPICS_AU_NEW, PATCH_AU
TOPICS_AU_UPD = []
for _t in TOPICS:
    if _t['id'] in PATCH_AU:
        _c = _copy_au.deepcopy(_t); PATCH_AU[_t['id']](_c); TOPICS_AU_UPD.append(_c)
_UPD_AU = {t['id'] for t in TOPICS_AU_UPD}
TOPICS = [t for t in TOPICS if t['id'] not in _UPD_AU] + TOPICS_AU_UPD + TOPICS_AU_NEW
RECENT = [t['id'] for t in TOPICS_AU_NEW + TOPICS_AU_UPD]

# 12/30 저녁 저장 — 오늘 공부(인덱스·해싱 · 튜닝/옵티마이저/힌트 · 분산 DB·샤딩·투명성 · NoSQL·CAP·BASE · 지식그래프·온톨로지·GraphRAG): 추가 16장 · 보강 6장 · 새 두음 없음 · 매일 보강(대상 없음)
import copy as _copy_av
from kb_v18_av import TOPICS_AV_NEW, PATCH_AV
TOPICS_AV_UPD = []
for _t in TOPICS:
    if _t['id'] in PATCH_AV:
        _c = _copy_av.deepcopy(_t); PATCH_AV[_t['id']](_c); TOPICS_AV_UPD.append(_c)
_UPD_AV = {t['id'] for t in TOPICS_AV_UPD}
TOPICS = [t for t in TOPICS if t['id'] not in _UPD_AV] + TOPICS_AV_UPD + TOPICS_AV_NEW
RECENT = [t['id'] for t in TOPICS_AV_NEW + TOPICS_AV_UPD]

# 12/31 저녁 저장 — 오늘 공부(인덱스·확장성 해싱·옵티마이저·힌트 복습 · 반정규화 대안 · XGBoost · 벡터DB 앞부분): 추가 4장(밤에 데이터 레이크 2장 더함) · 보강 15장(12/30 MD 보완분 포함) · 새 두음 없음 · 매일 보강(대상 없음)
import copy as _copy_aw
from kb_v18_aw import TOPICS_AW_NEW, PATCH_AW
TOPICS_AW_UPD = []
for _t in TOPICS:
    if _t['id'] in PATCH_AW:
        _c = _copy_aw.deepcopy(_t); PATCH_AW[_t['id']](_c); TOPICS_AW_UPD.append(_c)
_UPD_AW = {t['id'] for t in TOPICS_AW_UPD}
TOPICS = [t for t in TOPICS if t['id'] not in _UPD_AW] + TOPICS_AW_UPD + TOPICS_AW_NEW
RECENT = [t['id'] for t in TOPICS_AW_NEW + TOPICS_AW_UPD]


# 1/1 저녁 저장 — 오늘 공부(벡터DB HNSW·IVF·PQ · NoSQL 패턴·절차 · 거버넌스·MDM · 투명성 · 샤딩): PQ 추가 · 보강 11장 · 1/1 확정 두음 4개를 카드에 연결 · 매일 보강(대상 없음)
import copy as _copy_ax
from kb_v18_ax import TOPICS_AX_NEW, PATCH_AX
TOPICS_AX_UPD = []
for _t in TOPICS:
    if _t['id'] in PATCH_AX:
        _c = _copy_ax.deepcopy(_t); PATCH_AX[_t['id']](_c); TOPICS_AX_UPD.append(_c)
_UPD_AX = {t['id'] for t in TOPICS_AX_UPD}
TOPICS = [t for t in TOPICS if t['id'] not in _UPD_AX] + TOPICS_AX_UPD + TOPICS_AX_NEW
RECENT = [t['id'] for t in TOPICS_AX_NEW + TOPICS_AX_UPD]


# 1/2 저녁 저장 — 오늘 공부(해싱 · 하이브리드 검색 · 데이터 레이크·스웜프 · 데이터 가치평가·자산화 · 벡터 검색·지식그래프 복습): 추가 6장 · 보강 8장 · 새 두음 없음(원시수를 카드에 연결) · 매일 보강(대상 없음)
import copy as _copy_ay
from kb_v18_ay import TOPICS_AY_NEW, PATCH_AY
TOPICS_AY_UPD = []
for _t in TOPICS:
    if _t['id'] in PATCH_AY:
        _c = _copy_ay.deepcopy(_t); PATCH_AY[_t['id']](_c); TOPICS_AY_UPD.append(_c)
_UPD_AY = {t['id'] for t in TOPICS_AY_UPD}
TOPICS = [t for t in TOPICS if t['id'] not in _UPD_AY] + TOPICS_AY_UPD + TOPICS_AY_NEW
RECENT = [t['id'] for t in TOPICS_AY_NEW + TOPICS_AY_UPD]
