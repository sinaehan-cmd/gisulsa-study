# 12/10 저녁 저장 — 오늘 공부(DS ④ AI 인프라·엣지: AIDC·All-reduce · AI 데이터센터 · AI 슈퍼컴퓨팅 · 양자머신러닝 · 엣지 컴퓨팅 · MEC)
#   근거: 2026-12-10_디지털서비스_All-reduce·AI데이터센터·AI슈퍼컴퓨팅.md(02_정리MD) · 같은 이름 HTML · 교재_20261210 · 두음 탭 104행(데리올·링트알)
#   추가: AI 슈퍼컴퓨팅 플랫폼 · 전통 HPC vs 클라우드 vs AI 슈퍼컴퓨팅 · 양자머신러닝 · 엣지 컴퓨팅 · MEC
#   보강: AI 데이터센터(kb_aidc) · 데이터/모델 병렬화·All-reduce(kb_allreduce)
#   미확정 두음(연통저전냉관 · 연통메저·전냉학관 · 자학통연하 · 텐자신·최분저)은 넣지 않음
#   엣지 vs 클라우드(139회)는 오늘 별도 공부 완료 근거 없음 → 카드 안 만듦(엣지 카드 pair에 온디바이스 구분만)
# 매일 보강: 보강할 v18 개념 카드 0장 · warn 옛 기록 0장 → 대상 없음
import copy
from kb_v18_d import TOPICS_D_NEW

def _get(lst, cid):
    return copy.deepcopy(next(t for t in lst if t['id'] == cid))

TOPICS_AA_NEW = [
dict(id='kb_aisupercomp', new=True, imp='상', related=['kb_aidc','kb_allreduce','kb_cmp_hpc_cloud_aisc'],
  subject='디지털서비스', fmt=3, title='AI 슈퍼컴퓨팅 플랫폼', en='140회 정보관리 2교시',
  defn='대규모 AI 연산을 위해 가속기·고속 통신·스토리지·분산 실행 소프트웨어를 통합한 고성능 컴퓨팅 플랫폼',
  kw='가속기(GPU·TPU) · 고속 통신(RDMA·NVLink·InfiniBand) · 병렬 파일시스템 · 고성능 I/O · 분산 학습 프레임워크 · All-reduce · Slurm · Kubernetes · GPU 스케줄링 · 체크포인트(가중치·옵티마이저·진행 상태) · PyTorch(DDP·FSDP) · TensorFlow(Distributed Strategy) · NCCL · CUDA · HBM · 학습 처리량 · GPU 활용률',
  pair='AI 데이터센터 = 시설까지 포함 / AI 슈퍼컴퓨팅 = 대규모 AI 작업을 실행하는 컴퓨팅 체계 · CUDA = GPU 병렬 연산(계산) / NCCL = GPU 간 집단 통신(소통) · 클라우드 위에도 구축 가능 (서로 배타적 아님)',
  kb=[('배경','초거대 모델·데이터 증가 · 단일 GPU 연산/메모리 한계','분산 학습 효율화'),
      ('흐름','사용자 작업 → 스케줄러 → GPU 노드 ↔ 패브릭 ↔ 병렬 파일시스템 → 체크포인트',''),
      ('연산 · 통신','GPU·TPU 병렬 연산 · RDMA·NVLink·InfiniBand',''),
      ('저장 · 실행','병렬 파일시스템·고성능 I/O · 분산 학습 프레임워크·All-reduce',''),
      ('운영 · 복구','Slurm·Kubernetes GPU 스케줄링 · 체크포인트','가중치·옵티마이저·진행 상태 저장 및 복구'),
      ('기술 스택 ①','자원관리 Kubernetes·Slurm · 학습 PyTorch·TensorFlow','GPU 할당·작업 배치 · 딥러닝 개발·학습'),
      ('기술 스택 ②','통신 NCCL · 연산 CUDA · 하드웨어 GPU·HBM','NVIDIA 환경의 대표 구성 (공식 표준 계층 아님)'),
      ('딥러닝 프레임워크','텐서 연산 · 자동 미분 · 옵티마이저','순전파 → 손실 → 역전파 → 가중치 갱신 → 반복')]),

dict(id='kb_cmp_hpc_cloud_aisc', new=True, related=['kb_aisupercomp'],
  subject='디지털서비스', fmt=3, title='전통 HPC vs 클라우드 vs AI 슈퍼컴퓨팅', en='비교',
  defn='과학·공학 계산, 자원 서비스 제공, AI 학습·추론이라는 목적 차이로 구분하는 컴퓨팅 체계 비교',
  kw='목적 · 작업 · 연산 · 통신 · 관리 · 최적화 · MPI · 고속 패브릭 · GPU 스케줄링 · 탄력적 자원',
  pair='서로 배타적이지 않음 — AI 슈퍼컴퓨팅은 클라우드 위에도 구축 가능',
  cmp=['전통 HPC','클라우드','AI 슈퍼컴퓨팅'],
  kb=[('목적','과학·공학 계산','자원 서비스 제공','AI 학습·추론'),
      ('작업','시뮬레이션','범용 워크로드','거대 모델'),
      ('연산','CPU·GPU','CPU·GPU 등','AI 가속기 최적화'),
      ('통신','MPI 등','가상 네트워크 등','고속 패브릭·All-reduce'),
      ('관리','배치·작업 큐','탄력적 자원 제공','GPU 스케줄링'),
      ('최적화','과학 계산 성능','유연성·확장성','학습 처리량·GPU 활용률')]),

dict(id='kb_qml', new=True, imp='상', related=[],
  subject='디지털서비스', fmt=3, title='양자머신러닝 (QML)', en='Quantum Machine Learning · 137회 컴시응 4교시 · 139회',
  defn='양자 상태·회로와 고전 학습을 결합해 분류·회귀 등 머신러닝 문제를 푸는 접근',
  kw='양자 상태·회로 · 고전 학습 결합 · 데이터 전처리·스케일링 · 양자 인코딩 · 각도 인코딩 · 진폭 인코딩 · 파라미터화 회로 · VQC · 측정·기댓값 · 손실 · 고전 최적화기 · 양자 커널 · QNN · 잡음 · 측정 비용',
  pair='VQC = 가변 회로로 분류기 학습 / 양자 커널 = 양자 특징공간 유사도 추정 → 고전 분류기 활용 · QNN = 양자 회로 활용 신경망 계열 (VQC와 동의어 아님) · 각도 = 특징을 회전 게이트 각도로 / 진폭 = 정규화 벡터를 상태 진폭에',
  kb=[('흐름','데이터 전처리 → 양자 인코딩 → 파라미터화 회로 → 측정·예측 → 손실 계산 → 고전 최적화 → 반복',''),
      ('입력','데이터 전처리·스케일링',''),
      ('각도 인코딩','특징 → 회전 게이트의 각도',''),
      ('진폭 인코딩','정규화한 벡터 → 양자 상태의 진폭',''),
      ('가변 회로','파라미터화된 게이트로 상태 변환',''),
      ('측정','여러 번 실행 → 측정 분포·기댓값 추정',''),
      ('학습','고전 최적화기가 손실을 줄이도록 회로 파라미터 갱신',''),
      ('한계','데이터 인코딩 비용 · 잡음 · 측정 비용','일반적인 속도 우위 단정 못 함')]),

dict(id='kb_edge', new=True, imp='상', related=['kb_mec','kb_physical'],
  subject='디지털서비스', fmt=3, title='엣지 컴퓨팅 (Edge Computing)', en='135회 컴시응 3교시',
  defn='발생지 가까이에서 데이터를 연산·저장·분석해 응답 지연과 네트워크 전송 부담을 줄이는 분산 컴퓨팅',
  kw='발생지 인근 · 연산·저장·분석 · 응답 지연 감소 · 전송 부담 감소 · 분산 컴퓨팅 · 현장 엣지 노드 · 게이트웨이 · 필터링 · 서비스 연속성 · 간헐적 연결 · 데이터 일관성 · 물리 보안 · 온디바이스 · Edge AI · MEC',
  pair='온디바이스 = 단말 안에서 연산 / 엣지 = 단말 주변 서버·게이트웨이에서도 연산 · Edge AI = 배치된 AI 워크로드 / MEC = 앱 실행과 통신망 연계를 지원하는 플랫폼 구조',
  kb=[('흐름','단말·센서 → 현장 엣지 노드(필터링·판단) → 중앙 클라우드(장기 저장·통합 분석) → 현장 반영',''),
      ('예','공장 카메라 영상 → 현장 게이트웨이에서 이상 장면만 골라 전송',''),
      ('장점 ①','저지연','현장 제동·경보처럼 빠른 응답'),
      ('장점 ②','전송 절감','필요한 데이터만 중앙에 전달'),
      ('장점 ③','서비스 연속성','설계에 따라 회선이 끊겨도 핵심 로컬 기능 유지'),
      ('고려 ①','분산 운영','노드 상태·버전·설정 통합 관리'),
      ('고려 ②','연결·동기화','간헐적 연결, 지연·대역폭·데이터 일관성 관리'),
      ('고려 ③','물리·접근 보안','현장 장비 보호, 인증·접근통제')]),

dict(id='kb_mec', new=True, imp='상', related=['kb_edge','kb_physical'],
  subject='디지털서비스', fmt=3, title='MEC (다중 접속 엣지 컴퓨팅)', en='Multi-access Edge Computing · 132회 컴시응 4교시',
  defn='네트워크의 에지에서 컴퓨팅 자원과 서비스 플랫폼을 제공해 앱을 사용자 가까이 실행하는 구조',
  kw='네트워크 에지 · 컴퓨팅 자원 · 서비스 플랫폼 · 사용자 가까이 실행 · MEC 호스트 · MEC Application · MEC Platform · 가상화 인프라(VM·컨테이너) · MEC Orchestrator · UE · gNB · 로컬 UPF · AMF · SMF · ETSI MEC 003',
  pair='MEC 호스트 안 = 앱 · 플랫폼 · 가상화 인프라 / 호스트 밖 = Orchestrator (시스템 수준 조정) · UPF·AMF·SMF = 5G 코어 (MEC 호스트 구성요소 아님) · 접속망은 이동통신만 뜻하지 않음',
  kb=[('꼭 외울 것','호스트 안 = 앱 · 플랫폼 · 가상화 인프라','호스트 밖 = MEC Orchestrator (서버 한 대 뜻 아님)'),
      ('5G 데이터 경로 (예)','UE(단말) → gNB(기지국) → 로컬 UPF → MEC 앱',''),
      ('관리 경로','MEC Orchestrator → 적합한 호스트 선택·앱 배치 조정','사용자 데이터는 Orchestrator를 왕복하지 않음'),
      ('MEC Application','실제 서비스 실행','영상 분석 · 게임'),
      ('MEC Platform','서비스 등록·발견','트래픽 규칙·DNS 처리 지원'),
      ('가상화 인프라','VM·컨테이너용 컴퓨팅·저장·네트워크 자원',''),
      ('MEC Orchestrator','여러 호스트의 자원·요구조건을 보고 앱 배치 조정','시스템 수준 관리'),
      ('5G 코어 (구분)','UPF 사용자 데이터 전달 · AMF 접속·이동성 · SMF 세션·UPF 제어','MEC 호스트 구성요소 아님')]),
]

# ── 보강 ──
_ad = _get(TOPICS_D_NEW, 'kb_aidc')
_ad['imp'] = '상'
_ad['en'] = '140회 정보관리 4교시 6번 · 134회'
_ad['defn'] = '대규모 AI 학습·추론을 지원하기 위해 가속기, 고속 네트워크, 저장장치, 전력·냉각을 통합한 컴퓨팅 시설'
_ad['related'] = list(dict.fromkeys((_ad.get('related') or []) + ['kb_allreduce','kb_aisupercomp','ca_hbm']))
_ad['kw'] += ' · HBM · DCI · 병렬 파일시스템 · GPU 스케줄링(Kubernetes·Slurm) · Device Plugin · kube-scheduler · kubelet · 동서 트래픽 · 고밀도 전력 · 직접 액체냉각 · Tensor 병렬화 · Pipeline 병렬화 · Pipeline Bubble · Micro-batch · GPipe'
_ad['pair'] += ' · HBM = 대역폭 / CXL = 확장·풀링 · NVLink·InfiniBand = 내부 패브릭 / DCI = 센터 간 · GPipe = 작업 내부 파이프라인 / GPU 스케줄링 = 작업별 자원 할당'
_ad['kb'] = _ad['kb'] + [
    ('흐름','학습 작업 → GPU 스케줄링 → GPU·HBM ↔ 고속 패브릭 ↔ 병렬 저장소','전력·냉각 지원'),
    ('기존 DC vs AI DC ①','연산 CPU 중심 → GPU·가속기·HBM·CXL · 통신 남북 중심 → 동서 트래픽 비중 증가·RDMA','저장 범용 → 병렬 파일시스템·고성능 I/O'),
    ('기존 DC vs AI DC ②','전력 일반 밀도 → 고밀도 · 냉각 공랭 중심 → 직접 액체냉각','운영 VM·서버 자원관리 → GPU 스케줄링·분산 학습'),
    ('HBM · DCI','대역폭 · 센터 간 광전송·고속 Ethernet',''),
    ('GPU 스케줄링','Device Plugin(GPU 자원 등록) → kube-scheduler(노드 선택) → kubelet(할당·실행 관리)','Kubernetes · Slurm'),
    ('PUE 주의','동일 기간 에너지 비율로도 산정','낮은 PUE가 총소비전력 감소를 보장하지 않음'),
    ('모델 병렬화 보충','Tensor = 계층 내부 행렬 연산 분할 · Pipeline = 계층 간 분할·중간 결과 전달','Pipeline Bubble → Micro-batch·GPipe → 유휴시간 감소')]

_ar = _get(TOPICS_D_NEW, 'kb_allreduce')
_ar['imp'] = '상'
_ar['en'] = '140회 컴시응 3교시'
_ar['defn'] = '분산 학습 시 각 노드의 연산 결과(기울기)를 집계하고 모든 노드에 동일한 집계 결과를 전달하는 집단 통신 연산'
_ar['related'] = list(dict.fromkeys((_ar.get('related') or []) + ['kb_aidc','kb_aisupercomp']))
_ar['mnem'] = '데·리·올 · 링·트·알 (데이터 병렬화·Reduce-Scatter·All-Gather / Ring·Tree·RDMA) · Ring = Reduce-Scatter → All-Gather'
_ar['kw'] += ' · Tree · RDMA · 통신 병목 · 확장성 · 장애 복구·체크포인트 · Tensor 병렬화 · Pipeline 병렬화'
_ar['pair'] += ' · Reduce-Scatter = 조각별 합산·분산 / All-Gather = 집계 결과 공유 (재합산 없음) · 모델 병렬화는 학습·추론 모두 가능'
_ar['kb'] = _ar['kb'] + [
    ('흐름','동일 모델 복제 → 데이터별 순전파·역전파 → 로컬 기울기 → Reduce-Scatter → All-Gather → 동일 가중치 갱신',''),
    ('통신 구조','Ring · Tree','인접 노드 순환 통신 · 계층적 집계·전파'),
    ('통신 가속','RDMA','저지연·고대역폭 전송 지원'),
    ('데이터 vs 모델 병렬 ①','배치 모델 전체 복제 vs 모델 분할 배치 · 목적 학습 가속 vs 거대 모델 크기 한계 극복','통신 기울기 vs 중간 연산 결과'),
    ('데이터 vs 모델 병렬 ②','대표 All-reduce vs Tensor·Pipeline 병렬화','병목 동기화 vs 연산 의존성·통신'),
    ('고려사항','통신 병목 · 확장성 · 장애 복구·체크포인트','')]

TOPICS_AA_UPD = [_ad, _ar]
TOPICS_AA_FIX = []
UPD_IDS = {t['id'] for t in TOPICS_AA_UPD + TOPICS_AA_FIX}
RELATED_ADD = {}
