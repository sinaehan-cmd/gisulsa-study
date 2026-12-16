# 12/16 저녁 저장 — 오늘 공부(AI·통계 주 수): RAG 복습 · 벡터 DB · ANN · HNSW · IVF · Transformer · Self-Attention · MoE · Physical AI 복습
#   근거: 02_정리MD 2026-12-16_AI_RAG·벡터DB·ANN.md(+HTML) · 교재_20261216 (AI·통계)
#   학원토픽.csv: 트랜스포머와 MoE 137회 관리 1교시(상) · Self-Attention 138회 컴시응 1교시(상) · Physical AI와 생성형 AI 비교 140회 관리 1교시(상)
#   HNSW·IVF(137회 관리 4교시 2번)·벡터 DB는 학원토픽.csv에 없어 배지 없음
#   두음: 두음 탭 12/16 새 줄 수청임색저 · 군중선탐 · 임위어잔전잔 · 부메통(학생 저장 승인) 그대로 사용
#     AI 기본법 5묶음(총추기윤보벌 · 목정기 · 계위기 · 기표데활 · 윤투안고영)이 탭에 들어와 kb_aiact mnem의 [새로] 표시를 뗌 (권존삶국은 탭에 없어 [새로] 유지)
# 매일 보강: 보강할 v18 개념 카드 0장 · warn 옛 기록 0장 → 대상 없음

TOPICS_AH_NEW = [
dict(id='kb_vectordb', new=True, related=['kb_rag','kb_ann','kb_hnsw','kb_ivf'],
  subject='AI', fmt=3, title='벡터 데이터베이스 (Vector DB)', en='137회 정보관리 4교시 2번 (HNSW·IVF) 배경',
  defn='고차원 벡터를 저장·색인하고 유사도 기반 검색을 지원하는 데이터베이스',
  kw='고차원 벡터 · 저장 · 색인(인덱스) · 유사도 검색 · 임베딩 · 원문·참조 · 메타데이터 · 질의 벡터 · 거리·유사도 비교 · 후보 축소 · 전수 비교 가능 · RAG 대표 검색 수단(필수 아님)',
  pair='임베딩 모델 = 의미를 벡터로 바꿈 / 벡터 DB = 만들어진 벡터를 저장·비교 (DB가 문장을 이해하는 게 아님) · RAG = 답변 생성 방식 / 벡터 DB = 검색·저장 수단',
  kb=[('표현','임베딩','의미·특징을 숫자 벡터로 변환'),
      ('저장','벡터','임베딩 결과 저장'),
      ('연결','원문·참조','검색 결과의 원본 텍스트나 원본 참조 관리'),
      ('관리','메타데이터','날짜·문서 속성 등 필터링'),
      ('가속','인덱스','비교 후보를 줄여 검색 속도 개선'),
      ('검색','유사도','질의 벡터와 저장 벡터의 거리·유사도 비교'),
      ('검색 방식','정확한 kNN · ANN','전수 비교 정확 탐색 / 근사 탐색(HNSW·IVF)'),
      ('인덱스 필요 이유','대규모 벡터 전수 비교 비용','후보를 줄여 속도↑ (인덱스 없이 전수 비교도 가능)')]),

dict(id='kb_ann', new=True, related=['kb_vectordb','kb_hnsw','kb_ivf','kb_cmp_knn_ann'],
  subject='AI', fmt=3, title='ANN (근사 최근접 이웃 탐색)', en='Approximate Nearest Neighbor · 137회 정보관리 4교시 2번 배경',
  defn='고차원 벡터 공간에서 정확한 최근접 이웃 탐색을 근사하여 유사 벡터를 빠르게 검색하는 기법',
  kw='Approximate Nearest Neighbor · 고차원 벡터 공간 · 정확 탐색 근사 · 빠른 유사 벡터 검색 · 후보 축소 · 속도 ↔ 재현율 절충 · 일부 최근접 결과 누락 가능 · HNSW · IVF',
  pair='ANN(근사 최근접 이웃) ≠ 인공신경망(Artificial Neural Network) — 약어만 같음 · 정확한 kNN = 전수 비교 정확 / ANN = 근사·빠름 → 비교 카드',
  kb=[('목적','빠른 유사 벡터 검색','대규모 전수 비교 비용 회피'),
      ('방식','후보 축소 · 근사 탐색','정확한 최근접 이웃을 근사'),
      ('절충','속도 ↔ 재현율','빠른 대신 일부 결과 누락 가능'),
      ('대표 기법','HNSW','계층형 그래프 · 상위층 → 하위층'),
      ('대표 기법','IVF','군집화 · 중심점 비교 · 군집 내부 탐색')]),

dict(id='kb_cmp_knn_ann', new=True, cmp=['정확한 kNN','ANN'], related=['kb_ann','kb_vectordb'],
  subject='AI', fmt=3, title='정확한 kNN vs ANN', en='벡터 검색 방식 비교',
  defn='정확한 kNN은 정확한 최근접 이웃을 반환하고, ANN은 후보를 줄여 근사적으로 빠르게 유사 벡터를 찾는다',
  kw='정확 ↔ 근사 · 전수 비교 ↔ 후보 축소 · 느림(대규모) ↔ 빠름 · Flat ↔ HNSW·IVF · 누락 없음 ↔ 일부 누락 가능',
  pair='IVF-Flat에서 모든 군집을 비교하면 정확 탐색이 됨',
  kb=[('목적','정확한 최근접 이웃 반환','빠른 유사 벡터 검색'),
      ('방식','정확 탐색(예: 전수 비교)','후보 축소·근사 탐색'),
      ('정확성','정확한 결과','일부 최근접 결과 누락 가능'),
      ('속도','대규모 전수 비교 시 느림','일반적으로 빠름'),
      ('대표 방식','Flat 전수 탐색','HNSW · IVF')]),

dict(id='kb_hnsw', new=True, related=['kb_ann','kb_vectordb','kb_cmp_hnsw_ivf'],
  subject='AI', fmt=3, title='HNSW (Hierarchical Navigable Small World)', en='137회 정보관리 4교시 2번 「HNSW와 IVF의 동작 원리」',
  defn='다층의 근접 그래프를 구성하고 상위층에서 하위층으로 탐색하여 유사 벡터를 빠르게 검색하는 ANN 인덱싱 기법',
  kw='ANN 인덱싱 · 다층 근접 그래프 · 계층형 그래프 · 상위층 일부 노드 · 진입 노드 · 근접 노드 이동 · 하위층 이동 · 최하위층 정밀 탐색 · Top-K · efSearch · 속도·재현율 절충 · 고속도로 → 국도 → 골목길 · 빠른 탐색 · 높은 재현율 · 메모리·구축 비용 · 점진적 삽입',
  pair='HNSW 간선 = 벡터 공간의 근접 관계 / 지식그래프 간선 = 명시적 의미 관계 · HNSW efSearch / IVF nprobe → 비교 카드',
  kb=[('구축','계층형 그래프','가까운 벡터 간 연결, 상위층은 일부 노드'),
      ('검색','진입 노드','상위층부터 질의 벡터와 거리 비교'),
      ('검색','근접 노드 이동','연결된 더 가까운 노드로 이동'),
      ('검색','하위층 이동','더 가까운 이웃이 없으면 아래층 탐색'),
      ('결과','정밀 탐색 · Top-K','최하위층 후보 검색 후 Top-K 반환'),
      ('조절','efSearch','검색 후보 폭 조절 · 속도·재현율 절충'),
      ('비유','고속도로 → 국도 → 골목길','상위 빠르게 · 하위 정밀하게'),
      ('장점','빠른 탐색 · 높은 재현율',''),
      ('단점','그래프 연결 정보 메모리 · 구축 비용','점진적 삽입 가능하나 변화에 항상 강하진 않음')]),

dict(id='kb_ivf', new=True, related=['kb_ann','kb_vectordb','kb_cmp_hnsw_ivf'],
  subject='AI', fmt=3, title='IVF (Inverted File Index)', en='137회 정보관리 4교시 2번 「HNSW와 IVF의 동작 원리」',
  defn='벡터를 사전에 군집화하고 질의 벡터와 군집 중심점의 유사도를 비교하여 가까운 군집 내부를 탐색하는 ANN 인덱싱 기법',
  kw='ANN 인덱싱 · 사전 군집화(K-means 등) · 중심점(Centroid) · 역색인(군집별 목록) · 중심점 비교 · 가까운 군집 선택 · nprobe · 군집 내부 탐색 · Top-K · 미선택 군집 정답 누락 가능 · nprobe↑ = 재현율↑·속도↓ · IVF-Flat · 분포 변화 → 재학습·재색인',
  mnem='군중선탐 = 군집화 · 중심점 비교 · 가까운 군집 선택 · 내부 탐색',
  pair='IVF 중심점 ≠ Self-Attention의 K(Key) · nprobe(IVF) / efSearch(HNSW) — 둘 다 속도·재현율 조절 변수',
  kb=[('구축','군집화','유사 벡터를 여러 그룹으로 구분 (K-means 등)'),
      ('구축','중심점 · 역색인','중심 벡터와 군집별 벡터 목록 관리'),
      ('검색','중심점 비교','질의 벡터와 중심점 거리·유사도 비교'),
      ('검색','군집 선택 (nprobe)','nprobe 개수만큼 가까운 군집 선택'),
      ('검색','내부 탐색','선택한 군집의 벡터를 상세 비교'),
      ('결과','Top-K','가까운 후보 반환 · 미선택 군집의 정답 누락 가능'),
      ('조절','nprobe','늘리면 재현율↑ · 검색 속도↓ (IVF-Flat 전 군집 비교 = 정확 탐색)'),
      ('비유','경기도·충청도처럼 지역 나누기','가까운 지역만 조사'),
      ('운영','데이터 분포 변화','중심점 대표성↓ · 군집 불균형 · 재현율↓ → 재학습·재색인')]),

dict(id='kb_cmp_hnsw_ivf', new=True, cmp=['HNSW','IVF'], related=['kb_hnsw','kb_ivf','kb_ann'],
  subject='AI', fmt=3, title='HNSW vs IVF', en='137회 정보관리 4교시 2번',
  defn='HNSW는 계층형 근접 그래프를 위에서 아래로 탐색하고, IVF는 군집 중심점을 비교해 가까운 군집 안만 탐색하는 ANN 인덱싱 기법',
  kw='그래프 ↔ 군집 · 상위층 → 하위층 ↔ 중심점 → 군집 내부 · efSearch ↔ nprobe · 높은 재현율 ↔ 후보 범위 축소 · 메모리·구축 비용 ↔ 미선택 군집 누락',
  pair='공통: ANN · 속도 ↔ 재현율 절충',
  kb=[('구조','계층형 근접 그래프','군집·역색인 목록'),
      ('구축','유사 벡터 간 연결','군집화·중심점 계산'),
      ('검색','상위층 → 하위층','중심점 비교 → 군집 내부 탐색'),
      ('장점','빠른 검색·높은 재현율','대규모 후보 범위 축소'),
      ('단점','메모리·인덱스 구축 비용','미선택 군집의 결과 누락 가능'),
      ('조절 변수','efSearch','nprobe'),
      ('비유','고속도로 → 국도 → 골목길','지역(도) 나눠 가까운 곳만')]),

dict(id='kb_transformer', new=True, imp='상', related=['kb_selfattn','kb_moe','kb_mllm'],
  subject='AI', fmt=3, title='트랜스포머 (Transformer)', en='137회 정보관리 1교시 7번 「트랜스포머와 MoE」',
  defn='RNN의 장기 의존성 문제와 순차 연산에 따른 병렬처리 한계를 개선하기 위해 Self-Attention을 중심으로 구성한 신경망 아키텍처',
  kw='RNN 장기 의존성 · 순차 연산 병렬처리 한계 개선 · Self-Attention 중심 · 임베딩 · 위치 인코딩 · Multi-Head Self-Attention · FFN · 잔차 연결(Residual) · 층 정규화(LayerNorm) · 블록 반복 · 출력층 다음 토큰 예측 · Encoder-only(BERT) · Decoder-only(GPT·causal mask) · Encoder-decoder(T5·Cross-Attention) · 학습·prefill 병렬 · 자기회귀 디코딩 순차',
  mnem='임위어잔전잔 = 임베딩 · 위치정보 · 어텐션(MHSA) · 잔차 연결/층 정규화 · 전방향 신경망(FFN) · 잔차 연결/층 정규화 (기본 Post-Norm 예시, 모델별 정규화 위치 다름)',
  pair='Attention = 토큰 간 관계 정보 모으기 / FFN = 토큰별 받은 정보 가공 · 잔차 연결 = 원래 입력 더하기 / 층 정규화 = 특징 값 분포 정규화 (공통: 학습 안정화) · RNN = 이전 상태 의존 / Transformer = 학습 시 병렬화 쉬움(생성은 순차)',
  kb=[('입력','임베딩','토큰을 벡터로 변환'),
      ('순서','위치 인코딩','토큰 위치·순서 정보 반영'),
      ('관계','Multi-Head Self-Attention','동일 시퀀스 토큰 관계를 여러 관점에서 분석'),
      ('변환','FFN','토큰별 비선형 특징 변환 (정보 가공)'),
      ('안정','Residual Connection','원래 입력을 연산 결과에 더해 기울기 전달 개선'),
      ('안정','Layer Normalization','토큰별 특징 차원 값 정규화, 학습 안정화'),
      ('출력','출력층','다음 토큰 예측 (출력 Softmax = 어휘별 생성 확률)'),
      ('형태','Encoder-only','양방향 문맥 이해 · BERT'),
      ('형태','Decoder-only','causal mask로 미래 토큰 참조 방지 · 다음 토큰 생성 · GPT'),
      ('형태','Encoder-decoder','입력 인코딩 후 Cross-Attention으로 생성 · T5'),
      ('병렬성','학습·prefill 병렬 / 자기회귀 디코딩 순차','이전 생성 토큰에 의존'),
      ('MoE 결합','FFN 자리 → Router + Expert FFN','MoE 카드')]),

dict(id='kb_selfattn', new=True, imp='상', related=['kb_transformer'],
  subject='AI', fmt=3, title='Self-Attention 메커니즘', en='138회 컴퓨터시스템응용 1교시 5번',
  defn='동일 입력 시퀀스의 토큰 간 관련도를 가중치로 계산하고 정보의 가중합을 통해 문맥을 반영한 표현을 생성하는 기법',
  kw='동일 입력 시퀀스 · 토큰 간 관련도 · 가중치 · 가중합 · 문맥 벡터 · Q=XWq · K=XWk · V=XWv · Scaled Dot Product · QKᵀ/√dk · Mask · Softmax · V 가중합 · softmax(QKᵀ/√dk)V · Softmax 포화 완화 · Multi-Head · Cross-Attention · O(n²)',
  pair='Self = Q/K/V가 같은 입력에서 유래 / Multi-Head = 여러 투영 관점 (대체 관계 아님, Multi-Head Self-Attention 가능) · Cross-Attention = Q와 K/V가 다른 시퀀스 · Attention Softmax = 토큰 관련도 가중치 / 출력 Softmax = 어휘별 생성 확률 · 가장 가까운 V 하나 검색이 아니라 여러 V 가중합',
  kb=[('투영','Q (Query)','찾으려는 정보의 표현'),
      ('투영','K (Key)','비교할 정보의 표현 (군집 중심점 아님)'),
      ('투영','V (Value)','실제로 결합할 정보의 표현'),
      ('점수','Scaled Dot Product','Q·K 관련도 계산, √dk로 나눠 Softmax 포화 완화'),
      ('정규화','Mask · Softmax','허용 토큰의 반영 비율 산출'),
      ('결합','Weighted Sum','각 V를 비율대로 합쳐 문맥 벡터 생성'),
      ('수식','softmax(QKᵀ/√dk)V','마스크 생략'),
      ('핵심','Q·K = 중요도 · V = 실제 정보 · 결과 = 문맥 벡터',''),
      ('예','‘배’ + 먹다 / 타다','주변 문맥으로 의미가 달라짐'),
      ('복잡도','O(n²)','토큰 길이 n에 대한 전체 Attention 점수 계산')]),

dict(id='kb_moe', new=True, imp='상', related=['kb_transformer','kb_cmp_dense_moe','kb_allreduce','kb_ensemble'],
  subject='AI', fmt=3, title='MoE (Mixture of Experts)', en='137회 정보관리 1교시 7번 「트랜스포머와 MoE」',
  defn='입력 토큰에 따라 일부 전문가 신경망을 선택적으로 활성화하여 연산 효율성을 높이고 모델 용량을 확장하는 아키텍처',
  kw='입력 토큰별 · 일부 전문가 선택 활성화 · 연산 효율 · 모델 용량 확장 · Router · Top-k · Sparse Activation(희소 활성화) · 전체 파라미터 ↔ 활성 파라미터 · Expert FFN · 가중합 · Load Balancing Loss · 효율성·확장성·전문성 · 부하 불균형 · 메모리 부담 · 통신 병목 · Expert Parallelism · All-to-All · 적은 연산으로 큰 모델',
  mnem='부메통 = 부하 불균형 · 메모리 부담 · 통신 병목 (한계)',
  pair='Multi-Head = 모든 Head 결과 연결·투영 / MoE = 일부 FFN 전문가 결과 가중합 · MoE = 모델 내부 토큰별 라우팅 / 앙상블 = 여러 모델 예측 결합 · MoE = 조건부 연산 구조 / 병렬화 = 연산 분산 실행 방법(함께 적용 가능) · All-to-All = 전문가 토큰 전달 / All-Reduce = 기울기 집계 · 전문가는 사람이 역할 지정 X (학습 중 분화)',
  kb=[('선택','Router · Top-k','토큰별 적합도에 따라 상위 k개 전문가 선택'),
      ('실행','Sparse Activation','일부 전문가만 연산 · 전체 파라미터와 활성 파라미터 분리'),
      ('통합','Expert FFN · 가중합','전문가 결과를 라우팅 가중치로 결합'),
      ('균형','Load Balancing Loss','특정 전문가로 토큰 집중 완화 (과도하면 품질·효율 절충)'),
      ('장점','효율성','일부 전문가 활성화로 토큰당 연산량 절감'),
      ('장점','확장성','활성 연산량 증가 억제하며 모델 용량 확장'),
      ('장점','전문성','전문가별 독립 가중치로 특성 분화 가능'),
      ('한계→개선','부하 불균형','특정 전문가로 토큰 집중 → 부하 균형 손실·용량 제어'),
      ('한계→개선','메모리 부담','비활성 전문가 가중치도 보관 → 양자화·분산 배치·오프로딩'),
      ('한계→개선','통신 병목','GPU 간 토큰 전달·결과 회수 → 전문가 배치 최적화·고속 인터커넥트'),
      ('분산','Expert Parallelism · All-to-All','토큰이 전문가 있는 GPU로 이동 후 결과 반환'),
      ('위치','Transformer FFN 자리','Attention 출력 → Router → Expert FFN → 가중합 → 다음 층')]),

dict(id='kb_cmp_dense_moe', new=True, cmp=['Dense','MoE'], related=['kb_moe'],
  subject='AI', fmt=3, title='Dense vs MoE', en='137회 정보관리 1교시 7번 보충 (FFN 부분 비교)',
  defn='Dense는 모든 토큰이 해당 층 FFN 전체 파라미터를 연산에 쓰고, MoE는 Router가 고른 일부 전문가 FFN만 활성화한다',
  kw='전체 FFN 공유 ↔ 일부 전문가 선택 · 전체 = 활성 ↔ 전체 ≫ 활성 · 연산량 ∝ 파라미터 ↔ 적은 연산으로 큰 모델 · 같은 활성 파라미터면 MoE 저장 부담 큼',
  pair='같은 전체 파라미터·정밀도면 가중치 저장 공간은 비슷 · 같은 활성 파라미터면 MoE 저장 부담이 큼',
  kb=[('FFN 사용','모든 토큰이 전체 FFN 공유','Router가 고른 Top-k 전문가만'),
      ('파라미터','전체 = 활성','전체 ≫ 활성'),
      ('예: 전체 FFN','큰 Dense 800억','800억 (8 experts)'),
      ('예: 토큰당 활성','큰 Dense 800억','100억 (Top-1)'),
      ('예: FP16 저장','160GB','160GB'),
      ('예: 상대 연산량','8','약 1 (라우팅 등 제외)'),
      ('핵심','큰 모델 = 큰 연산','적은 연산으로 큰 모델')]),

dict(id='kb_cmp_physical_genai', new=True, imp='상', cmp=['Physical AI','생성형 AI'], related=['kb_physical','kb_worldmodel'],
  subject='AI', fmt=3, title='Physical AI vs 생성형 AI', en='140회 정보관리 1교시 9번 「Physical AI와 생성형 AI 비교」',
  defn='Physical AI는 물리 환경을 인지·판단·제어해 물리적 행동을 만들고, 생성형 AI는 텍스트·이미지 등 콘텐츠를 생성한다',
  kw='물리 환경 목표 달성 ↔ 콘텐츠 생성 · 센서·영상·상태 ↔ 텍스트·이미지 · 월드모델·VLA·PID ↔ LLM·Transformer·Diffusion · 물리적 행동·제어 명령 ↔ 텍스트·이미지·영상 · 직접 물리 변화 ↔ 간접 영향 · 충돌 방지·E-Stop ↔ 환각·편향·저작권',
  mnem='인판제행피 = 인지 · 판단/계획 · 저수준 제어 · 행동 · 피드백 (Physical AI 쪽)',
  pair='두 범주는 배타적이지 않음 — 생성 모델이 물리 행동 계획에 쓰일 수 있음',
  kb=[('목적','물리 환경 목표 달성','콘텐츠 생성'),
      ('입력','센서·영상·상태','텍스트·이미지 등'),
      ('핵심 기술','월드모델·VLA·PID','LLM·Transformer·Diffusion'),
      ('산출물','물리적 행동·제어 명령','텍스트·이미지·영상'),
      ('물리세계 영향','직접적 물리 변화','주로 간접적 영향'),
      ('안전','충돌 방지·E-Stop·실시간 제어','환각·편향·저작권'),
      ('적용','로봇·자율주행·스마트팩토리','챗봇·콘텐츠 생성')]),
]


def _p_rag(c):
    c['kw'] += ' · 오프라인 지식 준비(수집 → 청킹 → 임베딩 → 색인·저장) · 온라인 질의 처리(질의 → 검색 → 증강 → 생성) · 벡터 DB 필수 아님(검색엔진·웹 검색·지식그래프) · Naive RAG'
    c['mnem'] = c.get('mnem', '') + ' / 수청임색저 = 수집 · 청킹 · 임베딩 · 색인 · 저장 (오프라인 구축, 색인·저장 순서는 구현에 따라 통합 가능)'
    c['kb'] = c['kb'] + [
        ('오프라인 지식 준비','수집 → 청킹 → 임베딩 → 벡터 DB 저장·색인','수청임색저'),
        ('온라인 질의 처리','질의 → 관련 지식 검색 → 프롬프트 증강 → LLM 답변 생성','질문도 임베딩해 저장 벡터와 비교'),
        ('검색 수단','벡터 DB · 검색엔진 · 웹 검색 · 지식그래프','벡터 DB는 대표 수단이지 필수 아님'),
        ('발전형','Advanced(최적화) · Modular(모듈화) · Agentic(자율화)','질메하재 / 라우터·선택·조합 / 판단·실행·검증·재검색')]
    c['pair'] = c['pair'] + ' · RAG = 답변 생성 방식 / 벡터 DB = 검색·저장 수단 / ANN = 근사 검색 방식 / HNSW·IVF = ANN 인덱싱 기법 · RAG 외부 검색 ≠ Self-Attention 내부 토큰 정보 결합'
    c['related'] = list(dict.fromkeys(list(c.get('related') or []) + ['kb_vectordb','kb_advrag','kb_modrag','kb_agenticrag','kb_ragadv']))


def _p_ragadv(c):
    c['kw'] += ' · 최적화 ↔ 모듈화 ↔ 자율화 · 검색 정확도 ↔ 재사용성 ↔ 복잡 질의 대응 · 상호 배타적 아님'
    c['kb'] = c['kb'] + [
        ('목적','검색·답변 품질 향상','유연성·확장성','자율적 검색·문제 해결'),
        ('장점','검색 정확도 향상','재사용성·관리 용이성','복잡한 질의 대응'),
        ('단점','단계 간 의존성·복잡성','라우팅 오류·연계 복잡성','실행 지연·비용 증가'),
        ('적용','전문 문서 검색','기업 통합 지식 검색','자율적 심층 리서치'),
        ('구성도','질의 → 재작성·필터링 → 검색 → 재순위화 → 증강·생성','질의 → 라우터 → [벡터/키워드/도구/메모리] → 결과 통합 → 생성·검증','질의 → 에이전트 판단 → 도구 선택·검색 → 결과 평가 → 부족하면 재검색 / 충분하면 답변')]
    c['related'] = list(dict.fromkeys(list(c.get('related') or []) + ['kb_rag','kb_advrag','kb_modrag','kb_agenticrag']))


def _p_advrag(c):
    c['kb'] = c['kb'] + [('질메하재 위치','검색 전 질의 재작성 · 검색 전·중 메타데이터 필터링 · 검색 하이브리드(BM25+벡터) · 검색 후 재순위화','대표 기술 묶음이지 고정 실행 순서 아님')]
    c['related'] = list(dict.fromkeys(list(c.get('related') or []) + ['kb_rag','kb_ragadv']))


def _p_physical(c):
    c['kw'] += ' · VLM'
    c['kb'] = c['kb'] + [
        ('핵심 기술','월드모델','현재 상태 + 행동 → 상태 전이 → 미래 상태 예측, 계획 지원'),
        ('핵심 기술','VLM / VLA','시각·언어 이해·추론 / 시각·언어·상태 → 행동 명령 출력')]
    c['related'] = list(dict.fromkeys(list(c.get('related') or []) + ['kb_cmp_physical_genai']))


def _p_aiact(c):
    c['mnem'] = ('총추기윤보벌 = 총칙 · 추진체계 · 기술개발·산업육성 · 윤리·신뢰성 · 보칙 · 벌칙 / '
                 '목정기 · 계위기 · 기표데활 · 윤투안고영 = 목적·정의·기본원칙 / 기본계획·전략위원회·전문기관 / 기술개발·표준화·학습용데이터·도입활용 / 윤리·투명성·안전성·고영향·영향평가 / '
                 '권존삶국 = 권익·존엄성 보호 · 삶의 질·국가경쟁력 향상 [새로]')


PATCH_AH = {'kb_rag': _p_rag, 'kb_ragadv': _p_ragadv, 'kb_advrag': _p_advrag, 'kb_physical': _p_physical, 'kb_aiact': _p_aiact}
