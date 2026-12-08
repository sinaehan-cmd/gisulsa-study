# 12/08 저녁 저장 — 오늘 공부(DS ② 클라우드 네이티브·운영: 일지 234~239행)
#   근거: 2026-12-08_디지털서비스_쿠버네티스·오토스케일링·민첩성.md(02_정리MD) · 교재_20261208 (디지털서비스) · kb_gartner27
#   추가: 오토 스케일링 · 클라우드 네이티브 · 클라우드 네이티브 보안 · 지속가능한 민첩성 · 클라우드 이전 vs 클라우드 네이티브
#   보강: 서버리스(kb_serverless) · 쿠버네티스(w141_k8s, 특징별 대표 담당)
# 매일 보강: 보강할 v18 개념 카드 0장 · warn 옛 기록 0장 → 대상 없음
#   IaC·클라우드 스토리지·ISO 27017은 교재에 있으나 일지상 아직 학습 전 → 대상 아님
import copy
from kb_v18_d import TOPICS_D_NEW
from kb_v18_w import TOPICS_W_UPD

_K8S, _MC = 'w141_k8s', 'w141_multicloud'

def _get(lst, cid):
    return copy.deepcopy(next(t for t in lst if t['id'] == cid))

TOPICS_X_NEW = [
dict(id='kb_autoscaling', new=True, imp='상', related=['kb_cmp_hpa_vpa_ca',_K8S,'kb_cloudnative'],
  subject='디지털서비스', fmt=3, title='오토 스케일링 (Auto Scaling)', en='131회 관리 1교시 8번',
  defn='부하·정책에 따라 컴퓨팅 자원의 수량 또는 용량을 자동 증감하는 탄력적 자원 관리 기법',
  kw='부하·정책 · 자원 수량·용량 · 자동 증감 · 탄력성 · 대상(Pod·VM·노드) · 지표(CPU·메모리·요청률·큐 길이) · 정책(최솟값·최댓값·목표값·임계값·목표 추적) · 수평(Scale out/in) · 수직(Scale up/down) · 안정화 · 쿨다운 · 진동 방지 · 헬스체크 · HPA · VPA · Cluster Autoscaler · Metrics Server',
  pair='로드밸런싱 = 요청 분산(기존 자원에 배치) / 오토 스케일링 = 자원 증감(용량 조절) · 수평 = 개수 / 수직 = 용량',
  kb=[('답안 6행','① 대상','Pod · VM · 노드'),
      ('답안 6행','② 지표','CPU · 메모리 · 요청률 · 큐 길이'),
      ('답안 6행','③ 정책','최솟값 · 최댓값 · 목표값'),
      ('답안 6행','④ 판단','관측 → 목표 비교'),
      ('답안 6행','⑤ 수평·수직 조절','개수(Scale out/in) vs 자원량(Scale up/down)'),
      ('답안 6행','⑥ 안정화','진동 방지 · 쿨다운 · 상태 확인'),
      ('흐름','지표 수집 → 정책 판단 → 확장/축소 → 헬스체크·부하 분산 → 재측정','피드백 제어'),
      ('K8s 흐름','CPU·메모리 → Metrics Server/API → HPA 목표 비교·복제 수 산정 → Deployment/ReplicaSet → Scheduler·kubelet','Pod 부족 시 CA가 노드 증설'),
      ('K8s 3종','HPA · VPA · CA','Pod 수 · Pod 자원 요청량 · 노드 수')]),

dict(id='kb_cloudnative', new=True, imp='상', related=['kb_cn_security','kb_cmp_lift_native',_K8S,'kb_serverless','kb_iac','c1787879368880','c1788317660742'],
  subject='디지털서비스', fmt=3, title='클라우드 네이티브', en='Cloud Native · NIA 클라우드 네이티브 구축·운영 가이드 · 학원 모의 2교시',
  defn='느슨하게 결합된 시스템과 자동화를 적용해 워크로드를 반복적으로 구축·배포하고 규모 변화와 장애에 대응하는 접근',
  kw='느슨한 결합 · 자동화 · 반복 구축·배포 · 규모 변화·장애 대응 · MSA · API · 컨테이너 · 이미지 · 오케스트레이션(쿠버네티스) · DevOps · CI/CD · IaC · 선언형 API · 관측성(로그·메트릭·트레이스) · 보안·복구 · NIA 가이드 · 개념·구성요소 · 사업 유형 · 성숙도 모델 · 체크리스트 진단',
  pair='클라우드 이전 = 위치 이동 / 클라우드 네이티브 = 설계·배포·운영 방식 변경 · 컨테이너 = 실행 패키징 기술 / 서버리스 = 운영 추상화 모델',
  kb=[('답안 6행','① 서비스 경계','MSA · API'),
      ('답안 6행','② 이식 가능한 실행','컨테이너 · 이미지'),
      ('답안 6행','③ 배치와 회복','오케스트레이션 (쿠버네티스)'),
      ('답안 6행','④ 변경 자동화','DevOps · CI/CD'),
      ('답안 6행','⑤ 환경 재현','IaC · 선언형 API'),
      ('답안 6행','⑥ 운영 품질','로그 · 메트릭 · 트레이스 · 보안 · 복구'),
      ('NIA 가이드 문제','가. 개념·구성요소 / 나. 사업 유형 / 다. 성숙도 모델','한 목차에 섞지 않기'),
      ('나. 사업 유형','신규 구축 vs 현행 시스템 전환','사업 발주 범위와 혼동 X'),
      ('다. 성숙도 모델','체크리스트 진단 → 목표 → 개선 우선순위','현황 진단 → 목표 → 개선 계획')]),

dict(id='kb_cn_security', new=True, imp='상', related=['kb_cloudnative',_K8S,'w141_iso27017'],
  subject='디지털서비스', fmt=3, title='클라우드 네이티브 보안', en='137회 · Cloud Native Security',
  defn='코드·이미지·배포·실행 환경에 연속적으로 보안 통제를 적용하는 접근',
  kw='코드·이미지·배포·실행 · 연속적 보안 통제 · 공급망(검사·서명·출처) · 배포 정책(허용 이미지·권한 제한) · ID·권한(최소권한·RBAC) · 격리(NetworkPolicy·워크로드 경계) · 비밀·데이터(암호화·비밀 저장소) · 운영(감사 로그·경보·복구) · K8s 위협 = 과도한 권한·검증 안 된 이미지·평면 네트워크',
  pair='보안 기준 = ISO 27017로 책임·통제 정리 / 보안 구현 = RBAC·검사·감사로 입증',
  kb=[('답안 6행','① 공급망','이미지 검사 · 서명 · 출처'),
      ('답안 6행','② 배포 정책','허용된 이미지 · 권한 제한'),
      ('답안 6행','③ ID·권한','최소권한 · RBAC'),
      ('답안 6행','④ 격리','네트워크 정책 · 워크로드 경계'),
      ('답안 6행','⑤ 비밀·데이터','암호화 · 비밀 저장소'),
      ('답안 6행','⑥ 운영','감사 로그 · 경보 · 복구'),
      ('K8s 보안 위협→대응','과도한 권한 → RBAC','최소권한'),
      ('K8s 보안 위협→대응','검증되지 않은 이미지 → 이미지 검증','공급망 통제'),
      ('K8s 보안 위협→대응','평면 네트워크 → NetworkPolicy','워크로드 격리')]),

dict(id='kb_durable_agility', new=True, related=['kb_gartner27',_MC,'kb_iac','kb_serverless','kb_cloudnative'],
  subject='디지털서비스', fmt=3, title='지속가능한 민첩성 (Architect Durable Agility)', en='가트너 2027 방향 ③ · 예상문제',
  defn='기술 주권과 회복탄력성을 확보하고 변화에 유연하게 대응하는 IT 아키텍처 전략',
  kw='가트너 2027 방향 ③ · 기술 주권 · 회복탄력성 · 변화 대응 · 소버린 테크 · 공급자 독립 · Exit · 데이터 이식 · 일회용 앱 · 신속 생성·단기 사용·폐기 · 기술 부채↓ · Wetware as a Service · 생물학적 시스템 연산 원격 제공 · 멀티CSP · K8s · IaC · DB 동기화 · CMP · FinOps',
  pair='소버린 테크 = 데이터만이 아니라 HW·SW·데이터·AI 전체 통제 + Exit · Disposable App = 만들고 끝나면 의도적 폐기 · Wetware = 생물로 연산',
  kb=[('3대 기술','소버린 테크 (Sovereign Tech)','공급자 독립 · Exit 계획 · 검증'),
      ('3대 기술','일회용 앱 (Disposable Applications)','신속 생성 · 단기 사용 · 종료·폐기 (FaaS 등 활용)'),
      ('3대 기술','Wetware as a Service','생물학적 시스템 연산의 원격 제공 (연구 단계)'),
      ('클라우드 구현','멀티CSP · K8s · IaC · 데이터 이식','소버린 테크 — 종속 회피·이식성'),
      ('클라우드 구현','FaaS · 서버리스 · CI/CD 자동 폐기','일회용 앱'),
      ('클라우드 구현','DB 동기화 · CMP · FinOps','회복탄력성 · 통합 운영 · 비용 가치')]),

dict(id='kb_cmp_lift_native', new=True, related=['kb_cloudnative'],
  subject='디지털서비스', fmt=3, title='클라우드 이전 vs 클라우드 네이티브', en='Migration vs Cloud Native',
  defn='기존 시스템의 위치만 클라우드로 옮기는 이전과 설계·배포·운영 방식을 바꾸는 클라우드 네이티브의 비교',
  kw='이전 = 위치 이동 · 진단·이행·롤백 / 네이티브 = 설계·배포·운영 방식 변경 · MSA·컨테이너·자동화 · 서비스 하나씩 배포·복구',
  pair='클라우드 이전 = 서버 위치만 옮김 / 네이티브 = 변경이 잦아도 서비스 하나씩 배포·복구',
  cmp=['클라우드 이전(전환)','클라우드 네이티브'],
  kb=[('바뀌는 것','위치(인프라)','설계 · 배포 · 운영 방식'),
      ('절차·핵심','현행 의존성 조사 → 이행 계획 → 이전·검증 → 단계 전환','MSA · 컨테이너 · 오케스트레이션 · CI/CD · IaC · 관측성'),
      ('NIA 사업 유형','현행 시스템 전환','신규 구축')]),
]

_sv = _get(TOPICS_D_NEW, 'kb_serverless')
_sv['imp'] = '상'
_sv['en'] = 'Serverless · 136회 · 140회 관리 2교시 1번 · 140회 컴시응'
_sv['related'] = list(dict.fromkeys((_sv.get('related') or []) + ['kb_cmp_paas_faas','kb_cloudnative']))
_sv['kw'] += ' · 사용량 과금 · 자동 확장 · 동시성 한도 · 재시도 · 멱등성 · 도입 고려(지연·트래픽 패턴·권한·비용)'
_sv['pair'] += ' · 컨테이너 = 실행 패키징 기술 / 서버리스 = 운영 추상화 모델 (서버리스도 컨테이너 사용 가능)'
_sv['kb'] = _sv['kb'] + [
    ('답안 6행','① 이벤트·트리거 · ② FaaS 런타임 · ③ 외부 상태 저장·관리형 서비스','API · 큐 · 스케줄'),
    ('답안 6행','④ 자동 확장·사용량 과금 · ⑤ 한계 · ⑥ 도입 고려','콜드 스타트·시간/동시성 한도·상태·종속·관측 / 지연·트래픽 패턴·권한·재시도/멱등성·비용'),
    ('대응','콜드 스타트 → 짧은 초기화 · 준비된 실행 용량','중복 이벤트 → 멱등 처리'),
    ('140회 2교시 1번','가. 정의·특징 / 나. 구성요소·장단점 / 다. 도입 고려사항','소문항 목차')]

_k8s = _get(TOPICS_W_UPD, _K8S)
_k8s['related'] = list(dict.fromkeys(_k8s['related'] + ['kb_autoscaling','kb_cn_security','kb_cloudnative']))
_k8s['pair'] += ' · HPA = Horizontal Pod Autoscaler'
_k8s['kb'] = _k8s['kb'] + [
    ('특징 → 대표 담당','자가치유 → ReplicaSet Controller · 자동확장 → HPA · 자동 스케줄링 → Scheduler','복제본 수 유지 · Pod 수 증감 · 노드 선택'),
    ('특징 → 대표 담당','배포 자동화 → Deployment · 서비스 디스커버리 → CoreDNS · 선언적 상태 관리 → Controller','롤링 업데이트·롤백 · 이름 해석 · 목표↔실제 조정')]

TOPICS_X_UPD = [_sv, _k8s]
TOPICS_X_FIX = []
UPD_IDS = {t['id'] for t in TOPICS_X_UPD + TOPICS_X_FIX}
RELATED_ADD = {}
