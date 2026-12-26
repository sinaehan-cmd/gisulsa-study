# 12/26 저녁 저장 — 02_정리MD '2026-12-26_정보보안_제로트러스트·PET·ISMS-P.md' (일지 431~433)
#   오늘 공부: 보안 1교시 10문제(공격표면 · 변조와 위조 · Security for/by AI · HNDL · CTEM · N2SF · 포렌식 · 접근제어 · PET · NHI) + 주간 필수 토픽 인출
#   두음: 두음 탭 새 줄 1개(NHI 수명주기 등권모회폐)

TOPICS_AR_NEW = [

dict(id='kb_cmp_modfab', new=True, imp='상', subject='보안', fmt=3, cmp=['변조 (Modification)','위조 (Fabrication)'], related=['sec_hash','sec_cia'],
  title='변조 vs 위조', en='127관 1교시 · 비교',
  defn='변조는 기존 메시지를 무단으로 수정해 무결성을 해치는 공격, 위조는 송신자를 가장해 가짜 메시지를 만들어 인증성을 해치는 공격',
  kw='기존 메시지 무단 수정 ↔ 송신자 가장·가짜 메시지 생성 · 무결성 ↔ 인증성 · 인증된 해시/MAC·서명 ↔ MAC·전자서명 · 원문 있음 ↔ 원문 없음 · 단순 해시만으로는 변경을 막을 수 없음',
  mnem='',
  pair='변조 = 있던 메시지를 고침(무결성) / 위조 = 없던 메시지를 만듦(인증성) · 단순 해시 = 공격자가 해시까지 다시 계산 가능 / MAC·서명 = 키가 있어야 만들 수 있음 [새로]',
  kb=[('개념','기존 메시지의 무단 수정','송신자를 가장한 가짜 메시지 생성'),
      ('깨지는 보안 요소','무결성','인증성'),
      ('원문','있음 (내용만 바뀜)','없음 (새로 만듦)'),
      ('대응','인증된 해시/MAC · 전자서명','MAC · 전자서명'),
      ('유의점','단순 해시만으로는 공격자에 의한 변경을 막을 수 없음','송신자 확인이 핵심')]),

dict(id='kb_hndl', new=True, subject='보안', fmt=3, related=['sec_pqc','kb_crypto_agility'],
  title='HNDL 공격 (선수집 후복호화)', en='Harvest Now, Decrypt Later',
  defn='현재 암호화된 데이터를 미리 수집해 두었다가 미래의 양자컴퓨터 등으로 해독하려는 공격',
  kw='Harvest Now, Decrypt Later · 암호화된 데이터 선수집 · 미래 해독 · 장기 기밀 데이터 우선 · 쇼어 알고리즘 · RSA·ECC · PQC · 하이브리드 · 암호 민첩성 · FIPS 203 ML-KEM · FIPS 204 ML-DSA · FIPS 205 SLH-DSA',
  mnem='',
  pair='HNDL = 공격 방식 / PQC = 대응 암호 · 쇼어 = RSA·ECC 등 공개키 암호 위협 / 그로버 = 대칭키·해시의 탐색 가속 [새로]',
  kb=[('흐름','암호화된 데이터 수집 → 보관 → 미래 해독','지금 못 풀어도 모아 둠'),
      ('위험 대상','장기 기밀 데이터','오래 지켜야 하는 데이터부터 우선 보호'),
      ('위협 근거','쇼어 알고리즘','RSA·ECC 등 공개키 암호 해독 위협'),
      ('대응 ①','PQC 전환','FIPS 203 ML-KEM · 204 ML-DSA · 205 SLH-DSA'),
      ('대응 ②','하이브리드','기존 암호 + PQC 병행'),
      ('대응 ③','암호 민첩성','알고리즘을 쉽게 바꿀 수 있는 구조')]),
]



def _row(c, key, new):
    assert any(r[0] == key for r in c['kb']), (c['id'], key)
    c['kb'] = [new if r[0] == key else r for r in c['kb']]


def _p_nhi(c):
    c['mnem'] = '수명주기 등권모회폐 = 등록 · 권한 부여 · 모니터링 · 회전(Rotation) · 폐기'
    c['kw'] += ' · 등록 → 권한 부여 → 모니터링 → 회전 → 폐기'
    _row(c, '수명주기 ③', ('수명주기 ③', '모니터링 (사용·감시)', '로그 · 이상탐지'))
    _row(c, '수명주기 ⑤', ('수명주기 ⑤', '폐기 (회수)', '권한·자격증명 회수'))


def _p_asm(c):
    c['kw'] += ' · 디지털·물리·인적 노출 경로'
    c['kb'].insert(0, ('공격표면 3', '디지털 · 물리 · 인적', '공격자가 들어올 수 있는 노출 경로'))
    c['pair'] += ' · 공격표면 = 노출 경로 자체 / ASM = 그것을 식별·관리하는 활동'


def _p_ctem(c):
    c['kw'] += ' · 담당 조직 조치'
    _row(c, '⑤ 동원', ('⑤ 동원', 'Mobilization', '담당 조직이 조치 실행'))


def _p_secfor(c):
    c['kw'] += ' · AI 생애주기 보호 ↔ AI를 이용한 보안 · 데이터 검증·신뢰경계 ↔ 이상탐지·AER·위험 분석'
    _row(c, '사례', ('사례', '데이터 검증 · 신뢰경계 · 가드레일 · 적대적 학습 · 모델 무결성 검증', '이상탐지 · AI SOC · AER · 위험 분석 · 지능형 침입 탐지 · 악성코드 탐지'))


def _p_access(c):
    c['kw'] += ' · 식별 → 인증 → 인가 → 집행·기록 · 책임추적'
    c['kb'].insert(3, ('절차', '식별 → 인증 → 인가 → 집행·기록', '기록 = 책임추적'))


def _p_dp(c):
    c['kw'] += ' · ε↓ → 노이즈↑ → 보호↑ → 정확도↓'
    c['kb'].insert(1, ('ε 방향', 'ε↓ → 노이즈↑ → 보호↑ → 정확도↓', '같은 민감도 · 같은 메커니즘일 때'))
    _row(c, '노이즈 크기', ('노이즈 크기', '같은 ε에서 민감도가 클수록 큰 노이즈', ''))


def _p_mpc(c):
    c['kb'] = [(r[0], r[1], r[2] + ' · 결과에도 개인정보가 드러날 수 있음 → 결과 공개 최소화') if r[1].startswith('PSI') else r for r in c['kb']]


def _p_fl(c):
    c['pair'] += ' · DP = 개인 한 명의 결과 영향 제한 / FL = 원본을 분산한 채 학습 (FL 자체가 DP를 보장하지 않음)'


def _p_attck(c):
    c['kw'] += ' · TTP(전술·기법·절차)'
    _row(c, '구성', ('구성', 'TTP = 전술 (Tactics) · 기법 (Techniques) · 절차 (Procedures)', '공격자의 목적 · 목적을 이루는 방법 · 실제 수행 방식 [새로]'))


def _p_ransom(c):
    c['kw'] = c['kw'].replace('정찰 → 침투 → 내부 확산', '정찰 → 무기화 → 침투 → 내부 확산')
    _row(c, '공격 흐름', ('공격 흐름', '정찰 → 무기화 → 침투 → 내부 확산 → 백업 파괴·유출 → 암호화 → 협박', '침투 = 피싱·RDP·VPN 취약점 / 내부 확산 = 측면 이동'))
    c['kw'] = c['kw'].replace('백업 삭제·유출', '백업 파괴·유출')


def _p_asi(c):
    _row(c, 'ASI07', ('ASI07', '에이전트 간 통신 취약점 (Insecure Inter-Agent Communication)', 'mTLS(서버와 클라이언트 상호 인증) · 암호화 · 무결성'))


PATCH_AR = {'kb_nhi': _p_nhi, 'kb_asm': _p_asm, 'kb_ctem': _p_ctem, 'kb_cmp_secfor_secby': _p_secfor, 'sec_access': _p_access, 'kb_dp': _p_dp,
            'kb_mpc': _p_mpc, 'kb_fl': _p_fl, 'kb_attck': _p_attck, 'sec_ransom': _p_ransom, 'kb_owasp_asi26': _p_asi}
