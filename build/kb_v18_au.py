# 12/29 저녁 저장 — 02_정리MD '2026-12-29_DB_트랜잭션·병행제어·회복.md' (일지 463~469·471~474, 시험 55~57)
#   오늘 공부: 트랜잭션·ACID·상태전이 · 격리수준 · 병행제어(2PL·타임스탬프·낙관적 검증·MVCC) · 교착상태 · 회복기법(WAL)
#   + 12/28 MD 보완분(정규화 기본 원칙 3 · 제약조건 5 · 엔티티 유형 설명 등)과 두음 탭 새 확정 두음(개논물 · 개참도 · 무용정변)
#   두음: '즉U지R'은 두음 탭에 없어 넣지 않음

TOPICS_AU_NEW = [

dict(id='kb_mvcc', new=True, imp='상', subject='데이터베이스', fmt=3, related=['w141db_cc','w141db_isolation','w141db_recovery'],
  title='MVCC (다중 버전 병행제어)', en='Multi-Version Concurrency Control · 병행제어 기법',
  defn='데이터의 여러 버전을 유지하고 트랜잭션이 읽기 시점의 스냅샷을 조회하게 하여 읽기·쓰기 경합을 줄이는 병행제어 기법',
  kw='다중 버전 · 스냅샷 조회 · 읽기/쓰기 경합 감소 · SCN(System Change Number) · UNDO 기반 과거 버전 복원 · 버전 저장·정리 비용 · 쓰기 충돌 가능',
  mnem='',
  pair='과거 버전 복원 = UNDO / 커밋 결과 재실행 = REDO · MVCC가 모든 교착·쓰기 충돌을 없애는 것은 아님',
  kb=[('원리','다중 버전 · 스냅샷','T1은 옛 버전 V1(100)을 읽고, T2는 새 버전 V2(80)를 씀'),
      ('읽기 시점 (Oracle 예)','SCN (System Change Number)','읽기 시점의 기준 번호'),
      ('과거 버전 (Oracle 예)','UNDO','필요한 과거 버전을 UNDO로 복원'),
      ('장점','읽기/쓰기 경합 감소','읽기와 쓰기가 서로 덜 막음'),
      ('한계','버전 보존·정리 비용','저장공간, Undo 관리 부담'),
      ('한계','쓰기 충돌 가능','쓰기끼리의 충돌은 남음')]),

dict(id='kb_tso', new=True, imp='상', subject='데이터베이스', fmt=3, related=['w141db_cc'],
  title='타임스탬프 순서 기법 (Timestamp Ordering)', en='TS · RTS · WTS · 병행제어 기법',
  defn='트랜잭션에 부여한 시간 순서(TS)와 데이터의 읽기·쓰기 시각(RTS·WTS)을 비교하여, 순서를 위반하면 철회·재시작하는 병행제어 기법',
  kw='TS(T) · RTS(X) · WTS(X) · Read 철회 TS < WTS · Write 철회 TS < RTS 또는 TS < WTS · 철회·재시작 · 교착 없음 · 기아 가능',
  mnem='',
  pair='Read는 WTS만 검사(읽기끼리는 값을 바꾸지 않음) / Write는 RTS·WTS 둘 다 검사 · 2PL = 교착 가능 / 타임스탬프 = 교착 없음, 기아 가능',
  kb=[('값 ①','TS(T)','트랜잭션 T에 부여된 시간 순서'),
      ('값 ②','RTS(X)','X를 성공적으로 읽은 트랜잭션 중 최대 TS'),
      ('값 ③','WTS(X)','X를 성공적으로 쓴 트랜잭션 중 최대 TS'),
      ('Read 철회 조건','TS < WTS','미래 트랜잭션이 이미 쓴 값을 과거 트랜잭션이 읽으려 함'),
      ('Write 철회 조건','TS < RTS 또는 TS < WTS','미래 트랜잭션이 이미 읽거나 쓴 값을 과거 트랜잭션이 바꾸려 함'),
      ('예시','TS 15 · RTS 20 · WTS 10','Read 허용, Write 철회'),
      ('특징','교착 없음','기본 방식은 기다리지 않고 철회·재시작'),
      ('한계','기아 가능','반복 취소로 계속 밀릴 수 있음')]),

dict(id='kb_occ', new=True, imp='상', subject='데이터베이스', fmt=3, related=['w141db_cc'],
  title='낙관적 검증 (OCC)', en='Optimistic Concurrency Control · 병행제어 기법',
  defn='충돌이 적다고 보고 임시 작업 공간에서 먼저 실행한 뒤, 충돌 여부를 검증하여 실제 DB에 반영하는 병행제어 기법',
  kw='Read → Validation → Write · 임시 작업 공간 · 충돌/직렬가능성 검증 · 낮은 충돌 · 읽기 중심 · 실패 시 철회·재시작 · 재처리 비용',
  mnem='',
  pair='낙관적 검증 = 실행 후 검증(충돌 적을 때) / 2PL = 락을 먼저 획득(충돌 많을 때)',
  kb=[('단계 ①','Read','읽기, 임시 작업 공간에서 변경'),
      ('단계 ②','Validation','충돌·직렬가능성 검증'),
      ('단계 ③','Write','실제 DB 반영 (실패하면 철회·재시작)'),
      ('유리한 환경','낮은 충돌 · 읽기 중심',''),
      ('한계','검증 실패 · 재처리 비용','충돌이 많으면 재시작이 늘어남')]),
]


def _row(c, key, new):
    assert any(r[0] == key for r in c['kb']), (c['id'], key)
    c['kb'] = [new if r[0] == key else r for r in c['kb']]


def _rel(c, *ids):
    c['related'] = list(dict.fromkeys(list(c.get('related') or []) + list(ids)))


def _p_tx(c):
    c['kw'] += ' · 활동→부분완료→완료 · 직렬가능성'
    c['pair'] += ' · 일관성 = 제약·업무 규칙을 지킴 / 직렬가능성 = 섞어 실행해도 하나씩 차례로 실행한 결과와 같음'
    _row(c, 'A 원자성', ('A 원자성', 'All or Nothing', '전부 반영 또는 전부 취소 — 보장: UNDO · Rollback'))
    _row(c, 'C 일관성', ('C 일관성', '유효 상태 → 유효 상태', '무결성 유지 — 보장: PK·FK·CHECK · 업무 규칙'))
    _row(c, 'I 고립성', ('I 고립성', '동시 작업의 간섭 제어', '보장: Lock · MVCC · 격리수준'))
    _row(c, 'D 영속성', ('D 영속성', 'Commit 결과 영구 보존', '보장: WAL · REDO · 백업'))
    _rel(c, 'w141db_txstate', 'w141db_isolation', 'w141db_cc', 'w141db_recovery', 'kb_integrity')


def _p_txstate(c):
    c['kb'] += [('흐름: 성공', '활동 → 부분완료 → 완료', '마지막 연산 완료 → Commit'),
                ('흐름: 실패', '활동·부분완료 → 실패 → 철회', 'Rollback 뒤 재시작 또는 종료')]


def _p_iso(c):
    c['defn'] = '동시에 실행되는 트랜잭션 사이에서 서로의 변경을 어디까지 볼 수 있는지 정하는 단계'
    c['kw'] += ' · RU · RC · RR · S · 표준 ≠ DBMS 구현'
    c['pair'] = c['pair'].replace(' [새로]', '')
    _row(c, '레벨 0', ('레벨 0', 'Read Uncommitted (RU)', 'Commit 안 된 것도 읽음 · Dirty O / Non-Repeatable O / Phantom O'))
    _row(c, '레벨 1', ('레벨 1', 'Read Committed (RC)', 'Commit된 것만 읽음 · Dirty X / Non-Repeatable O / Phantom O'))
    _row(c, '레벨 2', ('레벨 2', 'Repeatable Read (RR)', '같은 행은 다시 읽어도 같은 값 · Dirty X / Non-Repeatable X / Phantom O'))
    _row(c, '레벨 3', ('레벨 3', 'Serializable (S)', '순차 실행과 같은 결과 · Dirty X / Non-Repeatable X / Phantom X'))
    c['kb'] = [r for r in c['kb'] if r[0] not in ('이상현상', '방향')] + [
        ('이상현상', 'Dirty Read (부정판독)', '미커밋 값 조회 · 100→50 미커밋 값을 읽은 뒤 원 트랜잭션 롤백'),
        ('이상현상', 'Non-Repeatable Read (비반복판독)', '같은 행의 값 변동 · 100 조회 → 다른 트랜잭션이 80 커밋 → 80 조회'),
        ('이상현상', 'Phantom Read (가상판독)', '같은 조건의 행 집합 변화 · 3행 → 삽입 커밋 → 4행'),
        ('방향', '레벨↑', '일관성↑ 동시성↓ (경합·재시도 비용)'),
        ('표준과 구현', 'ANSI SQL = 최소 보장', 'DBMS마다 다름 · PostgreSQL은 RU=RC, RR에서 팬텀도 방지 · InnoDB 기본은 RR')]
    _rel(c, 'w141db_cc')


def _p_cc(c):
    c['kw'] += ' · 직렬가능성 · S/X 호환 · 충돌 직렬가능성 · Strict 2PL · 스냅샷 · 기아'
    c['pair'] += ' · 연쇄복귀 = 뒤 트랜잭션도 취소 / 복귀 불가 = 뒤 트랜잭션이 이미 커밋해 취소 못 함 · 격리수준 = 얼마나 막을지 정책 / 병행제어 = 그 실현 수단'
    c['kb'] = [('문제 ① 갱신손실', '먼저 한 갱신을 덮어씀', '재고 10에서 -1·-2 동시 처리 → 8만 남음 · 해결: 배타 락·2PL, 충돌 검증'),
               ('문제 ② 현황파악오류', 'Dirty Read', '미커밋 값을 읽음 · 해결: RC 이상, 커밋된 버전 조회'),
               ('문제 ③ 모순성', '서로 다른 시점의 값을 합산', 'A→B 이체 중 합계가 어긋남 · 해결: 일관된 스냅샷, 직렬성'),
               ('문제 ④ 연쇄복귀', '한 Rollback이 줄줄이 Rollback', '미커밋 값을 참조한 탓 · 해결: Strict 2PL, 미커밋 값 참조 차단'),
               ('Locking', '공유락 S(읽기) · 전용락 X(수정)', 'S-S만 함께 가능, X가 끼면 대기 · 교착 가능'),
               ('2PL', '확장(획득만) → 축소(해제만)', '충돌 직렬가능성 보장, 교착 가능'),
               ('타임스탬프', 'TS와 RTS·WTS 비교', '순서 위반 시 철회 · 교착 없음, 기아 가능'),
               ('낙관적 검증', 'Read → Validation → Write', '충돌 적은 환경에 유리 · 실패 시 재처리 비용'),
               ('MVCC', '다중 버전 · 스냅샷', '읽기는 옛 버전, 쓰기는 새 버전 · 버전 저장·정리 비용'),
               ('적용 고려', '충돌 많음 → 2PL / 충돌 적음 → 낙관적 / 읽기 위주 → MVCC', '기법 선택 기준')]
    _rel(c, 'w141db_2pl', 'os_deadlock')


def _p_2pl(c):
    c['pair'] += ' · 2PL = 락 단계 / 2PC = 분산 커밋'
    _row(c, '특징', ('특징', '충돌 직렬가능성 보장', '교착상태는 못 막음 (Strict 2PL도 교착 가능)'))
    c['kb'].append(('기본 2PL 위험', '커밋 전 락 해제 가능', '미커밋 값 읽기 → 연쇄복귀 위험'))
    _rel(c, 'os_deadlock')


def _p_deadlock(c):
    c['kw'] += ' · Wait-for Graph(WFG) · 락 순서 고정 · 희생 트랜잭션'
    _row(c, '해결 ①', ('해결 ①', '예방', '조건 하나 깨기 (자원 번호순 요청, DB는 락 순서 고정 등)'))
    _row(c, '해결 ③', ('해결 ③', '탐지', '자원할당·대기 그래프에서 사이클 찾기 · DB는 Wait-for Graph(WFG)'))
    c['kb'].append(('DB에서의 회복', '희생 트랜잭션 선정', '강제 Rollback → 락 해제 → 재시도'))


def _p_recovery(c):
    c['kw'] = c['kw'].replace(' · NO-UNDO/REDO · UNDO/NO-REDO', ' · NO-UNDO/REDO · UNDO/REDO · 트랜잭션·시스템·미디어 장애 · 로그 선기록 · 포인터 전환 · 백업')
    c['pair'] += ' · 회복 연산 = UNDO·REDO / 회복 기법 = 즉시·지연·체크포인트·그림자 페이징 · 즉시갱신 = UNDO+REDO / 지연갱신 = REDO만'
    c['kb'] = [('장애 유형', '트랜잭션 장애', '개별 작업 실패·취소 → UNDO'),
               ('장애 유형', '시스템 장애', '전원·프로세스 장애, 메모리 소실 → 로그로 UNDO·REDO'),
               ('장애 유형', '미디어 장애', '저장장치 손실 → 백업 복원 + 로그 적용'),
               ('회복 연산', 'REDO', '커밋했으나 DB에 남지 않은 변경 재실행 (영속성)'),
               ('회복 연산', 'UNDO', '미커밋 변경 취소 (원자성)'),
               ('WAL 원칙 ①', '변경 페이지를 디스크에 쓰기 전', '해당 로그를 먼저 안정 저장'),
               ('WAL 원칙 ②', 'Commit 성공 반환 전', '변경 로그와 커밋 로그를 안정 저장'),
               ('로그 기반', '지연갱신', '커밋 전 DB 반영 금지 → REDO만'),
               ('로그 기반', '즉시갱신', '커밋 전 DB 반영 가능 → UNDO+REDO'),
               ('검사점', '체크포인트', '회복 기준 정보 기록, 로그 탐색 범위 축소 · 이전 커밋 제외, 이후 커밋 REDO, 미완료 UNDO'),
               ('교체', '그림자 페이징', '원본 페이지표 보존 → 새 페이지 수정 → 커밋 시 포인터 전환 · 실패하면 원본 유지'),
               ('그림자 페이징 한계', '단편화 · 동시성 · 복사 비용', '복구는 빠름'),
               ('복구 알고리즘 4', 'NO-UNDO/REDO · UNDO/REDO · UNDO/NO-REDO · NO-UNDO/NO-REDO', 'NO-UNDO/REDO = 지연갱신 · UNDO/REDO = 즉시갱신 · 커밋 때 변경 페이지를 모두 강제 기록하면 UNDO/NO-REDO (교재의 즉시갱신 표기)'),
               ('장애 5 (교재)', '사용자 에러 · 미디어 · 구문 · 사용자 프로세스 · 인스턴스', ''),
               ('고가용성', '복제·이중화·장애조치 · 백업/PITR', 'RTO/RPO · 장애 도메인 분리')]


def _p_cmpupdate(c):
    c['defn'] = '즉시갱신은 커밋 전에도 DB에 반영하여 장애 시 UNDO+REDO하고, 지연갱신은 커밋 전 반영을 금지하여 REDO만 수행하는 로그 기반 회복 기법이다'
    c['kw'] = '로그 기반 회복 · 즉시갱신(Immediate) · 지연갱신(Deferred) · 커밋 전 반영 가능 vs 금지 · UNDO/REDO · NO-UNDO/REDO · 지연 = 되돌릴 것 없음 = NO-UNDO'
    c['pair'] = '즉시갱신 = UNDO+REDO / 지연갱신 = REDO만 · 교재의 즉시갱신 UNDO/NO-REDO 표기는 커밋 때 변경 페이지를 모두 강제 기록하는 경우'
    _row(c, 'DB 반영 시점', ('DB 반영 시점', '커밋 전에도 반영 가능', 'Commit 뒤 반영'))
    _row(c, '장애 시 동작', ('장애 시 동작', '미커밋 UNDO + 커밋 REDO', 'REDO만 (미완료는 무시)'))
    _row(c, '복구 알고리즘', ('복구 알고리즘', 'UNDO/REDO', 'NO-UNDO/REDO'))


def _p_norm(c):
    c['kw'] += ' · 무손실 표현 · 분리의 원칙 · 후보키 · 슈퍼키'
    c['pair'] += ' · 슈퍼키 = 행을 유일하게 식별하는 속성 집합 / 후보키 = 불필요한 속성이 없는 최소 슈퍼키'
    i = next(n for n, r in enumerate(c['kb']) if r[0] == '원칙')
    c['kb'][i:i] = [('기본 원칙 3', '무손실 표현 · 분리의 원칙 · 중복 최소화', '분리의 원칙 = 독립된 관계는 따로')]


def _p_denorm(c):
    c['mnem'] = '유형 테병분추 / 컬중계이 / 관중 · 절차 대·다·반 · 고려 무·용·정·변'
    c['kw'] += ' · 의도적 중복'


def _p_integrity(c):
    c['mnem'] = '유형 개·참·도 (개체 · 참조 · 도메인)'
    c['kw'] += ' · PRIMARY KEY · FOREIGN KEY · UNIQUE · NOT NULL · 오류 처리'
    i = next(n for n, r in enumerate(c['kb']) if r[0] == '고려: 적용 전')
    c['kb'][i:i] = [('제약조건', 'PRIMARY KEY', '기본키의 중복·NULL 금지'),
                    ('제약조건', 'FOREIGN KEY', '참조 관계의 유효성 보장'),
                    ('제약조건', 'UNIQUE', '지정 속성(집합)의 중복 제한'),
                    ('제약조건', 'NOT NULL', 'NULL 입력 금지'),
                    ('제약조건', 'CHECK', '지정 조건 만족 여부 검증 (나이 범위 등)')]
    _row(c, '고려: 운영 시', ('고려: 운영 시', '참조 정책 · 오류 처리 · 성능', '부모 키 변경·삭제 시 자식 처리 / 위반 작업 거부·롤백 / 검사에 따른 DML 부하'))


def _p_dmodel(c):
    c['mnem'] = '단계 개·논·물 (개념 · 논리 · 물리)'
    _row(c, '특징', ('특징', '추상화 · 단순화 · 명확화', '핵심 특징만 추출 / 이해하기 쉽게 표현 / 모호하지 않게 정의'))


def _p_entity(c):
    c['kb'] = [r for r in c['kb'] if not r[0].startswith('유형:')] + [
        ('유형: 존재 형태', '유형 엔티티', '물리적 실체가 있음 · 사원, 서버'),
        ('유형: 존재 형태', '개념 엔티티', '실체 없이 업무상 의미가 있음 · 부서, 보험상품'),
        ('유형: 존재 형태', '사건 엔티티', '업무 활동에서 발생 · 주문, 장애접수'),
        ('유형: 발생 시점', '기본 엔티티', '독립적으로 발생 · 고객, 서버'),
        ('유형: 발생 시점', '중심 엔티티', '기본 엔티티를 기반으로 발생 · 주문'),
        ('유형: 발생 시점', '행위 엔티티', '업무 수행 중 생기는 상세 활동 · 주문상세')]


PATCH_AU = {'w141db_tx': _p_tx, 'w141db_txstate': _p_txstate, 'w141db_isolation': _p_iso, 'w141db_cc': _p_cc, 'w141db_2pl': _p_2pl,
            'os_deadlock': _p_deadlock, 'w141db_recovery': _p_recovery, 'w141db_cmp_update': _p_cmpupdate, 'w141db_norm': _p_norm, 'w141db_denorm': _p_denorm,
            'kb_integrity': _p_integrity, 'kb_dmodel': _p_dmodel, 'kb_entity': _p_entity}
