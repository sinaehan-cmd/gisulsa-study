# 12/11 낮 추가 (시내 요청) — 클라우드 네이티브 성숙도 모델만
#   근거: 교재 HTML 2026-12-07_디지털서비스_클라우드·멀티클라우드·쿠버네티스.html 'NIA 네이티브·성숙도 (12/11)' 구역
#         (행정안전부·NIA 「클라우드 네이티브 구축·운영 가이드」(2026.1) 18~19·29~33쪽, 표 1-7) · 두음 탭 105행(기시활·도최혁, 12/11 확정)
#   추가: 클라우드 네이티브 성숙도 모델 · 다른 토픽은 그대로 (클라우드 네이티브 카드에 관련 링크만)

TOPICS_AB_NEW = [
dict(id='kb_cn_maturity', new=True, imp='상', related=['kb_cloudnative','kb_cmp_lift_native'],
  subject='디지털서비스', fmt=3, title='클라우드 네이티브 성숙도 모델',
  en='Cloud Native Maturity Model · NIA 클라우드 네이티브 구축·운영 가이드(2026.1) · 학원 모의 2교시 4번 다.',
  defn='클라우드 네이티브 도입의 현재 수준을 진단하고 목표 수준 및 전환 방향을 설정하기 위한 단계별 평가 모델',
  kw='Level 0~5 (6단계) · 기존(Initial) · 시작(Entry) · 활용(Operate) · 도입(Scale) · 최적화(Optimize) · 혁신(Innovate) · 온프레미스·모놀리식 · IaaS·VM · PaaS·CI/CD 부분 자동화 · 비핵심 MSA · 핵심 MSA · DevOps 조직문화 · MLOps·AIOps · AS-IS 현황 진단 · TO-BE 요구수준 평가 · 차이 분석 · 단계별 전환 계획',
  mnem='기시활·도최혁 = 기존·시작·활용 / 도입·최적화·혁신',
  pair='3 도입 = 비핵심 MSA + 기술 / 4 최적화 = 핵심 MSA + 문화 · 모든 시스템의 목표가 Level 5일 필요는 없음 · CMMI 5단계(초관정정최)와 혼동 X',
  kb=[('Lv.0 기존 (Initial)','온프레미스 · 모놀리식',''),
      ('Lv.1 시작 (Entry)','IaaS 전환 · VM 기반 환경','인프라 전환'),
      ('Lv.2 활용 (Operate)','PaaS 또는 VM 환경 · CI/CD 부분 자동화','부분 자동화'),
      ('Lv.3 도입 (Scale)','비핵심 시스템 MSA · 컨테이너·CI/CD·DevOps 기술','애플리케이션 현대화'),
      ('Lv.4 최적화 (Optimize)','핵심 시스템 MSA · DevOps 조직문화 정착','조직문화 정착'),
      ('Lv.5 혁신 (Innovate)','MLOps·AIOps 등 신기술 융복합','신기술 융합'),
      ('평가·전환 흐름','현황 진단(AS-IS) + 요구수준 평가(TO-BE) → 차이 분석·전환 목표 → 단계별 전환 계획','목표가 꼭 Lv.5는 아님'),
      ('답안 차별화','핵심 시스템 전환 시 안정성·확장성·신속성 적합성 평가 · 보안 위험 · 운영 역량','')]),
]
TOPICS_AB_UPD = []
TOPICS_AB_FIX = []
UPD_IDS = set()
RELATED_ADD = {'kb_cloudnative': ['kb_cn_maturity']}
