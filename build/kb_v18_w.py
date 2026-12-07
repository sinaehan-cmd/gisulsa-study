# 12/07 저녁 저장 — 오늘 공부(디지털서비스 ① 클라우드 기초·가상화: 일지 220~222행)
#   근거: 2026-12-07_디지털서비스_클라우드·멀티클라우드·쿠버네티스.md(02_정리MD) · 교재_20261207 (디지털서비스)
#   추가: DaaS · VDI vs DaaS · 하이퍼바이저 Type 1 vs Type 2 · VM vs 컨테이너 · 스토리지 가상화
#         PaaS vs FaaS · 멀티클라우드 vs 하이브리드 클라우드 · HPA vs VPA vs Cluster Autoscaler
#   보강: 클라우드 Service Model · 클라우드 Deployment Model · 쿠버네티스 · 멀티클라우드
# 매일 보강: 보강할 v18 개념 카드 0장 · warn 옛 기록 0장 → 대상 없음
#   근거 없는 설명은 [새로]
import copy
from kb_v18_b import TOPICS_B
from kb_v18_d import TOPICS_D
from kb_v18_q import TOPICS_Q_UPD

_SM, _DM, _K8S, _MC = 'w141_servicemodel', 'w141_deploymodel', 'w141_k8s', 'w141_multicloud'

def _get(lst, cid):
    return copy.deepcopy(next(t for t in lst if t['id'] == cid))

TOPICS_W_NEW = [
dict(id='kb_daas', new=True, imp='상', related=['kb_cmp_vdi_daas',_SM],
  subject='디지털서비스', fmt=3, title='DaaS (Desktop as a Service)', en='127회 관리 1교시 13번',
  defn='가상 데스크톱 환경을 클라우드 기반 서비스 형태로 제공하는 모델',
  kw='Desktop as a Service · 가상 데스크톱 · 클라우드 서비스 · 원격접속 · 중앙 관리 · 데이터 유출 통제 · 사용자 단말 · 인증 시스템 · 접속 브로커 · 가상 데스크톱 풀 · 스토리지·프로필 · 관리 플랫폼 · 비영구형(일회용) · 골든 이미지 · 영구형(개인 전용) · OPEX · 주문형 확장',
  pair='VDI = 가상 데스크톱 구현 인프라 / DaaS = 서비스 제공 모델 · DaaS(Desktop) ≠ DRaaS(Disaster Recovery) ≠ Data as a Service (같은 약어)',
  kb=[('구성요소','사용자 단말','원격 접속 · 화면 입출력'),
      ('구성요소','인증 시스템','사용자 인증 · 접근제어(MFA)'),
      ('구성요소','접속 브로커','VM 배정 · 연결 중개 · 세션 재연결'),
      ('구성요소','가상 데스크톱 풀','사용자 업무 실행 환경'),
      ('구성요소','스토리지 · 프로필','데이터 · 개인 환경 유지'),
      ('구성요소','관리 플랫폼','이미지 · VM · 자원 · 정책 관리'),
      ('흐름','단말 → 인증 → 접속 브로커 → 가상 데스크톱 풀 → 사용자 프로필·스토리지','사용자 관점 구성도'),
      ('VM 유형','일회용 VM(비영구형) · 팀별 VM 풀(골든 이미지) · 개인 전용 VM(영구형)','프로필·데이터를 VM과 분리하면 초기화 뒤에도 개인 환경 유지'),
      ('꼭 외울 것','중앙 관리 · 원격접속 · 데이터 유출 통제','DaaS 효과')]),

dict(id='kb_cmp_vdi_daas', new=True, related=['kb_daas'],
  subject='디지털서비스', fmt=3, title='자체 구축형 VDI vs DaaS', en='VDI vs DaaS',
  defn='기업이 직접 구축하는 가상 데스크톱 인프라(VDI)와 CSP가 서비스로 제공하는 DaaS의 비교',
  kw='VDI = 기업 직접 구축 · 기업 중심 운영 · CAPEX · 자원 확보·증설 · 통제권 높음 · 구축·운영 부담 / DaaS = 서비스 이용 · CSP 중심 운영 · OPEX · 주문형 확장 · 공급자 의존 · 네트워크·종속성·보안',
  pair='VDI = 구현 인프라 / DaaS = 서비스 제공 모델',
  cmp=['자체 구축형 VDI','DaaS'],
  kb=[('방식','기업 직접 인프라 구축','서비스 이용'),
      ('운영','기업 중심','CSP 중심 (고객 책임도 존재)'),
      ('비용','CAPEX 중심','OPEX 중심'),
      ('확장','자원 확보 · 증설','주문형 확장'),
      ('통제권','상대적으로 높음','공급자 의존'),
      ('고려사항','구축 · 운영 부담','네트워크 · 종속성 · 보안')]),

dict(id='kb_cmp_hypervisor', new=True, related=['kb_cmp_vm_container','kb_storage_virt'],
  subject='디지털서비스', fmt=3, title='하이퍼바이저 Type 1 vs Type 2', en='Bare-metal vs Hosted Hypervisor · 가상화',
  defn='물리 자원을 가상머신에 할당·격리하여 독립 실행 환경을 제공하는 가상화 계층(하이퍼바이저)의 설치 위치별 비교',
  kw='하이퍼바이저 = 물리 자원 VM 할당·격리 · 가상화 계층 · Type 1 = Bare-metal · 물리 HW 위 직접 · ESXi · VMkernel / Type 2 = Hosted · Host OS 위 · VMware Workstation · VM·vCPU·VM 메모리 관리',
  pair='OS = 프로세스·스레드 관리 / 하이퍼바이저 = VM·vCPU·VM 메모리 관리 (모든 하이퍼바이저가 독립 OS는 아님)',
  cmp=['Type 1 (Bare-metal)','Type 2 (Hosted)'],
  kb=[('설치 위치','물리 HW 바로 위','Host OS(Windows 등) 위'),
      ('계층','HW → Hypervisor → Guest OS → APP','HW → Host OS → Hypervisor → Guest OS → APP'),
      ('예','ESXi (VMkernel)','VMware Workstation')]),

dict(id='kb_cmp_vm_container', new=True, related=['kb_cmp_hypervisor',_K8S],
  subject='디지털서비스', fmt=3, title='VM vs 컨테이너', en='Virtual Machine vs Container · 가상화',
  defn='독립 Guest OS를 갖는 하드웨어 가상화(VM)와 호스트 커널을 공유하는 OS 수준 격리 실행 환경(컨테이너)의 비교',
  kw='VM = 독립 Guest OS · 하드웨어 가상화 · Hypervisor / 컨테이너 = 호스트 커널 공유 · OS 수준 격리 · Container Runtime · 별도 Guest OS 부팅 없음 · 경량 · 신속 실행 · 이미지',
  pair='VM = Guest OS 포함 / 컨테이너 = 커널 공유 (경량·신속) · 응용프로그램 가상화 = 패키징·격리·호환성',
  cmp=['VM','컨테이너'],
  kb=[('격리 수준','하드웨어 가상화','OS 수준 격리'),
      ('OS','독립 Guest OS','호스트 커널 공유'),
      ('계층','HW → Hypervisor → Guest OS → APP','HW → Host OS → Container Runtime → Library → APP'),
      ('특징','무거움 · 부팅 필요','별도 Guest OS 부팅 없음 → 경량 · 신속 실행'),
      ('연계','IaaS 기반','Kubernetes 기반')]),

dict(id='kb_storage_virt', new=True, related=['kb_cmp_hypervisor'],
  subject='디지털서비스', fmt=3, title='스토리지 가상화', en='Storage Virtualization · 가상화',
  defn='물리 저장 자원을 논리적으로 추상화해 통합된 저장공간으로 제공하는 기술',
  kw='물리 저장 자원 · 논리적 추상화 · 통합 저장공간 · Pooling · Mapping · Volume · 논리 주소 ↔ 물리 주소 · 물리 위치 독립성 · 마이그레이션 · 용량 확장 · 이기종 통합 · 호스트 기반(LVM) · 네트워크 기반(SVC) · 분산 SDS 기반(vSAN)',
  pair='Pooling = 자원 통합 / Polling = 주기적 상태 확인 (Interrupt = 이벤트 통지)',
  kb=[('핵심 기술','Pooling','물리 자원을 하나의 자원 풀로 통합'),
      ('핵심 기술','Mapping','논리 주소와 실제 저장 위치 연결'),
      ('핵심 기술','Volume','필요한 용량만큼 논리 저장공간 할당'),
      ('유형','호스트 기반','LVM — 논리 볼륨 ↔ Disk'),
      ('유형','네트워크 기반','가상화 장비(SVC) — Array 통합'),
      ('유형','분산 SDS 기반','vSAN — Node 간 Datastore'),
      ('효과','물리 위치 독립성','논리 볼륨 유지한 채 데이터 이동 · 용량 확장 · 이기종 통합 관리'),
      ('양방향','합치기 · 나누기','여러 장치를 하나로 / 물리 자원을 여러 논리 볼륨으로')]),

dict(id='kb_cmp_paas_faas', new=True, related=[_SM,'kb_serverless'],
  subject='디지털서비스', fmt=3, title='PaaS vs FaaS', en='137회 컴시응 3교시 서비스 유형',
  defn='애플리케이션 실행 플랫폼(PaaS)과 이벤트 단위 함수 실행(FaaS)의 비교',
  kw='PaaS = 런타임·미들웨어·실행 플랫폼 · 지속 실행 · 고객 앱·데이터 관리 / FaaS = 이벤트 기반 함수 실행 · 자동 확장 · 고객 코드·데이터 관리 · 콜드스타트 · 서버리스 구현 유형',
  pair='FaaS = 서버리스 구현 유형 (서버리스 = FaaS만 아님) · NIST 기본 서비스 모델 = IaaS·PaaS·SaaS 3종',
  cmp=['PaaS','FaaS'],
  kb=[('실행 단위','애플리케이션 (지속 실행 플랫폼)','함수 (이벤트 단위)'),
      ('제공','런타임 · 미들웨어 · 배포 플랫폼','이벤트 기반 함수 실행 · 자동 확장'),
      ('고객 관리','앱 · 데이터','함수 코드 · 데이터'),
      ('고려','제어권 · 종속성','콜드스타트 · 종속성')]),

dict(id='kb_cmp_multi_hybrid', new=True, related=[_MC,_DM],
  subject='디지털서비스', fmt=3, title='멀티클라우드 vs 하이브리드 클라우드', en='Multi vs Hybrid Cloud',
  defn='복수 CSP를 이용하는 멀티클라우드와 서로 다른 클라우드 환경을 결합하는 하이브리드 클라우드의 비교',
  kw='멀티 = 복수 CSP 이용 · 사업자 선택 · 이용 전략 / 하이브리드 = 서로 다른 클라우드 환경 결합 · Public + Private · NIST 배포 모델 · 동시 충족 가능 · 자동 DR 보장 아님',
  pair='서로 배타적 아님 (멀티이면서 하이브리드 가능) · 멀티클라우드는 NIST 배포 모델이 아니라 이용 전략',
  cmp=['멀티클라우드','하이브리드 클라우드'],
  kb=[('기준','복수 CSP 이용','서로 다른 클라우드 환경 결합'),
      ('성격','이용 전략','NIST 배포 모델'),
      ('예','AWS + Azure','Public + Private'),
      ('주의','CSP 여럿이어도 종속성 자동 해소·자동 DR 아님','소유·통제 경계 연계')]),

dict(id='kb_cmp_hpa_vpa_ca', new=True, related=[_K8S],
  subject='디지털서비스', fmt=3, title='HPA vs VPA vs Cluster Autoscaler', en='쿠버네티스 자동 확장',
  defn='쿠버네티스 자동 확장 3종의 조절 대상과 동작 비교',
  kw='HPA = Pod 개수 · 수평 확장 · 기본 내장 Controller · Metrics Server · ceil(현재 Pod × 현재 지표 ÷ 목표) / VPA = Pod 자원 요청량(CPU·메모리) · Pod 재생성 필요 가능 / Cluster Autoscaler = Node 개수 · Pending Pod → CSP에 VM 증설',
  pair='HPA = 목표 복제 수 변경 / ReplicaSet = 정해진 복제 수 유지 · CPU utilization = Pod CPU request 대비 사용률(노드 전체 CPU 아님)',
  cmp=['HPA','VPA','Cluster Autoscaler'],
  kb=[('조절 대상','Pod 개수','Pod 자원 요청량 (CPU·메모리)','Node 개수'),
      ('예','[P][P] → [P][P][P][P]','[1 CPU] → [2 CPU]','[N1][N2] → [N1][N2][N3]'),
      ('설치','기본 내장 (Metrics Server는 별도)','별도 설치·구성','별도 설치·구성'),
      ('주의','계산 예: 4 × 90 ÷ 60 = 6개','환경에 따라 Pod 재생성','자원 부족(Pending) 때 VM 증설 요청')]),
]

# ---- 보강 ----
_sm = _get(TOPICS_D, _SM)
_sm['imp'] = '최상'
_sm['related'] = list(dict.fromkeys((_sm.get('related') or []) + ['w141_cmp_cloudmodel', _DM, 'kb_cmp_paas_faas', 'kb_daas']))
_sm['kw'] += ' · 관리 책임 계층 · 데이터·권한 항상 고객 · FaaS = 서버리스 구현 유형(NIST 기본 3종 아님)'
_sm['pair'] += ' · PaaS = 지속 실행 플랫폼 / FaaS = 이벤트 단위 함수 실행'
_sm['kb'] = _sm['kb'] + [
    ('관리 책임 (고객)','IaaS = OS 이상 · PaaS = 앱·데이터 · SaaS = 데이터·계정·권한 · FaaS = 함수 코드·데이터','가상화·서버·스토리지·네트워크는 모두 제공자'),
    ('관리 책임 계층','데이터·권한 → 앱·함수 코드 → 런타임 → 미들웨어 → OS → 가상화 → 서버·스토리지·네트워크','위에서부터 고객 책임'),
    ('NIST 기본','IaaS · PaaS · SaaS 3종','FaaS = 서버리스 구현 유형 (서버리스 전체와 동의어 아님)'),
    ('구성도','사용자 → 서비스 API/포털 → 자원 풀(컴퓨팅·스토리지·네트워크) ↔ 계량·자동 확장','')]

_dm = _get(TOPICS_D, _DM)
_dm['imp'] = '최상'
_dm['related'] = list(dict.fromkeys((_dm.get('related') or []) + ['w141_cmp_cloudmodel', _SM, 'kb_cmp_multi_hybrid']))
_dm['kw'] += ' · Private Cloud ≠ On-premise · 소버린 클라우드'
_dm['pair'] += ' · Private Cloud = 전용 운영 모델 / On-premise = 자체 시설 배치 위치 (동의어 아님, Private이 반드시 온프레미스일 필요 없음)'
_dm['kb'] = _dm['kb'] + [
    ('헷갈리는 짝','Private Cloud vs On-premise','전용 운영 모델 vs 자체 시설 배치 위치'),
    ('관련','소버린 클라우드','데이터·운영의 관할권과 통제권을 보장하도록 설계한 클라우드')]

_k8s = _get(TOPICS_B, _K8S)
_k8s['imp'] = '상'
_k8s['related'] = list(dict.fromkeys((_k8s.get('related') or []) + ['w141_cmp_dockerk8s', 'kb_cmp_hpa_vpa_ca', 'kb_cmp_vm_container', _MC]))
_k8s['kw'] += ' · Controller Manager · CoreDNS · Service · Deployment · ReplicaSet · HPA · 선언적 상태 관리 · 자동 스케줄링 · 서비스 디스커버리 · Container Runtime'
_k8s['pair'] += ' · etcd = 클러스터 상태·설정 / Registry = 이미지 저장 · Controller = 목표 상태 유지 / Scheduler = 실행 노드 선정 · kubelet = 노드 실행 상태 관리 / Runtime = 실제 컨테이너 실행 · Pod IP = 재생성 시 변경 / Service IP = 안정적 접속점'
_k8s['kb'] = _k8s['kb'] + [
    ('Control Plane','API Server','요청 처리 · 컴포넌트 간 통신 창구'),
    ('Control Plane','Controller Manager','목표 상태와 실제 상태 일치 유지 (Deployment·ReplicaSet·Node·HPA Controller)'),
    ('Control Plane','Scheduler','Pod 실행 Node 선정'),
    ('Worker Node','kubelet · kube-proxy · Container Runtime','Pod 실행 상태 관리·보고 · Service 트래픽 규칙 · 컨테이너 생성·실행'),
    ('서비스','Service · CoreDNS','안정적 접속점(ClusterIP) · 서비스 이름 해석 (업무 트래픽은 CoreDNS 경유 X)'),
    ('특징','자가 치유 · 자동 확장 · 배포 자동화 · 자동 스케줄링 · 서비스 디스커버리 · 선언적 상태 관리','Controller·kubelet · HPA · Deployment(롤링 업데이트·롤백) · Scheduler · Service·CoreDNS · Controller'),
    ('장애 시 흐름','Controller 목표 수 미달 확인 → Scheduler 노드 선정 → kubelet 실행 요청 → Runtime 실행','자가 치유'),
    ('HPA 흐름','지표 → Metrics Server → HPA Controller → API Server → Deployment/ReplicaSet → Scheduler → kubelet','피드백 제어')]

_mc = _get(TOPICS_Q_UPD, _MC)
_mc['related'] = list(dict.fromkeys((_mc.get('related') or []) + ['kb_cmp_multi_hybrid', _K8S]))
_mc['kw'] += ' · Best of Breed · 이식성 · 상호운용성 · 배포 자동화 · 통합 관리성 · 네트워크 연결성(VPN·SD-WAN) · 보안성(통합 IAM·SSO) · PACELC'
_mc['pair'] += ' · Best of Breed = 특화 서비스 최적 선택 / Cloud Agnostic = 특정 CSP 의존 최소화 · Portability = 이동·재실행 / Interoperability = 환경 간 정보 교환·협력 · IaC = 구축 자동화 / CMP = 운영 통합'
_mc['kb'] = _mc['kb'] + [
    ('필요성','벤더 종속성 완화 · Best of Breed · 가용성·복원력 · 비용·업무 요구 최적화','CSP 여럿 ≠ 종속성 자동 해소'),
    ('요구사항 → 기술','이식성 → 컨테이너·Kubernetes · 상호운용성 → 표준 API·Cloud Agnostic','무엇 → 어떻게'),
    ('요구사항 → 기술','배포 자동화 → IaC(Terraform) · 통합 관리성 → CMP·통합 모니터링','무엇 → 어떻게'),
    ('요구사항 → 기술','네트워크 연결성 → VPN·SD-WAN · 가용성 → DB 복제·Failover·DR','무엇 → 어떻게'),
    ('요구사항 → 기술','보안성 → 통합 IAM·SSO·정책 · 비용 효율성 → FinOps·전송/복제비용 관리','무엇 → 어떻게'),
    ('CSP 간 K8s DR','독립 멀티 클러스터 + GSLB·DNS · GitOps · IaC · 이미지 레지스트리 · DB 승격·데이터 복제','PV/PVC는 데이터 복제를 보장하지 않음'),
    ('PACELC','P → A vs C / Else → L vs C','분할 시 가용성·일관성, 평시 지연·일관성')]

TOPICS_W_UPD = [_sm, _dm, _k8s, _mc]
TOPICS_W_FIX = []

UPD_IDS = {t['id'] for t in TOPICS_W_UPD + TOPICS_W_FIX}

RELATED_ADD = {}
