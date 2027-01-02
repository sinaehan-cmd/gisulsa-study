# 카드 id → [(원본 MD, 제목 경로)]  제목 경로: 앞에서부터 상위 → 하위, 각 항목은 그 제목으로 "시작"하는 줄
DETAIL = {
 'w141_servicemodel': [('ds_1112.md', ['### A. 클라우드']), ('ds_1112.md', ['### 2. 클라우드 NIST']), ('2026-11-19_SW·DS_교재20261119_구글문서.md', ['## 4']), ('2026-11-19_디지털서비스_클라우드·에이전틱AI·AIDC.md', ['## Ⅲ.', '### 클라우드·에이전틱'])],
 'kb_agentic':  [('ds_1112.md', ['### B. 에이전틱']), ('ds_1112.md', ['### 3. 에이전틱']), ('2026-11-19_SW·DS_교재20261119_구글문서.md', ['## 5']), ('2026-11-19_디지털서비스_클라우드·에이전틱AI·AIDC.md', ['## Ⅲ.', '### 클라우드·에이전틱'])],
 'kb_mas':      [('ds_1112.md', ['### C. MAS']), ('ds_1112.md', ['### 4. MAS']), ('2026-11-19_SW·DS_교재20261119_구글문서.md', ['## 5'])],
 'kb_physical': [('ds_1112.md', ['### D. 피지컬']), ('ds_1112.md', ['### 5. 피지컬']), ('2026-11-19_SW·DS_교재20261119_구글문서.md', ['## 6']), ('2026-11-19_디지털서비스_클라우드·에이전틱AI·AIDC.md', ['## Ⅲ.', '### 피지컬'])],
 'kb_serverless': [('ds_1112.md', ['### E. 서버리스']), ('ds_1112.md', ['### 6. 서버리스']), ('2026-11-19_SW·DS_교재20261119_구글문서.md', ['## 7']), ('2026-11-20_전과목_교재20261120_구글문서.md', ['## 3\\.']), ('2026-11-19_디지털서비스_클라우드·에이전틱AI·AIDC.md', ['## Ⅲ.', '### 서버리스'])],
 'kb_aidc':     [('ds_1112.md', ['### F. AIDC']), ('ds_1112.md', ['### 7. AIDC']), ('ds_1112.md', ['### 9. AIDC']), ('2026-11-19_SW·DS_교재20261119_구글문서.md', ['## 8']), ('2026-11-20_전과목_교재20261120_구글문서.md', ['## 2\\.']), ('2026-11-19_디지털서비스_클라우드·에이전틱AI·AIDC.md', ['## Ⅲ.', '### AIDC'])],
 'kb_allreduce': [('ds_1112.md', ['### 8. 데이터/모델']), ('2026-11-19_SW·DS_교재20261119_구글문서.md', ['## 8']), ('2026-11-20_전과목_교재20261120_구글문서.md', ['## 2\\.']), ('2026-11-19_디지털서비스_클라우드·에이전틱AI·AIDC.md', ['## Ⅲ.', '### AIDC'])],
 'kb_pet':      [('pet_1115.md', ['## Ⅱ. 사람말']), ('pet_1115.md', ['### 1. PET 4대']), ('pet_1115.md', ['### 2. 기술별'])],
 'kb_he_dp_sdg': [('pet_1115.md', ['### 3. 138회형']), ('pet_1115.md', ['### 5. DP']), ('pet_1115.md', ['### 7. 실제 적용'])],
 'kb_he_type':  [('pet_1115.md', ['### 4. 동형암호'])],
 'kb_pet_abbr': [('pet_1115.md', ['### 6. MPC'])],
 'os_vm':       [('caos_all.md', ['# 1. 가상 메모리', '## 1) 사람말']), ('caos_all.md', ['# 1. 가상 메모리', '## 2) 정의']),
                 ('caos_all.md', ['# 1. 가상 메모리', '## 3) 역할']), ('caos_all.md', ['# 1. 가상 메모리', '## 4) 주소 변환']),
                 ('caos_all.md', ['# 1. 가상 메모리', '## 6) 언제'])],
 'os_pfault':   [('caos_all.md', ['# 1. 가상 메모리', '## 5) 페이지 아웃']), ('caos_all.md', ['# 전체 흐름'])],
 'kb_pagerepl': [('caos_all.md', ['# 1. 가상 메모리', '## 6) 언제', '### 교체'])],
 'os_thrash':   [('caos_all.md', ['# 1. 가상 메모리', '## 7) 지역성']), ('caos_all.md', ['# 1. 가상 메모리', '## 8) 스레싱'])],
 'os_pagedattn': [('caos_all.md', ['# 1. 가상 메모리', '## 9) AI 응용'])],
 'kb_pt3':      [('caos_all.md', ['# 2. 메모리를', '## 6) 페이지 테이블'])],
 'kb_paging_seg': [('caos_all.md', ['# 2. 메모리를', '## 1) 페이징']), ('caos_all.md', ['# 2. 메모리를', '## 2) 세그먼테이션']),
                   ('caos_all.md', ['# 2. 메모리를', '## 3) 페이징 vs']), ('caos_all.md', ['# 2. 메모리를', '## 4) 단편화']),
                   ('caos_all.md', ['# 2. 메모리를', '## 5) 페이지드'])],
 'os_leak':     [('caos_all.md', ['# 3. 프로그램', '## 1) 프로그램 메모리']), ('caos_all.md', ['# 3. 프로그램', '## 2) 메모리 누수'])],
 'os_segv':     [('caos_all.md', ['# 3. 프로그램', '## 3) 세그먼테이션 폴트'])],
 'ca_interrupt': [('caos_all.md', ['# 4. 인터럽트', '## 1) 정의']), ('caos_all.md', ['# 4. 인터럽트', '## 2) 종류']),
                  ('caos_all.md', ['# 4. 인터럽트', '## 4) 원인 식별'])],
 'ca_dma':      [('caos_all.md', ['# 5. 입출력'])],
 'ca_busarb':   [('caos_all.md', ['# 6. 버스 중재'])],
 'kb_zerotrust': [('sec_tb.md', ['# A. 제로트러스트'])],
 'kb_n2sf': [('sec_tb.md', ['# B. N2SF'])],
 'kb_pseudo_steps': [('sec_tb.md', ['# C. 가명정보', '## 가명정보 처리 5단계'])],
 'kb_pseudo_tech': [('sec_tb.md', ['# C. 가명정보', '## 가명처리 대상']), ('sec_tb.md', ['# C. 가명정보', '## 가명처리 기법'])],
 'kb_mpc': [('sec_tb.md', ['# D. MPC', '## MPC 종류'])],
 'kb_zkp': [('sec_tb.md', ['# D. MPC', '## 영지식증명'])],
 'kb_pbd': [('sec_tb.md', ['# E. PbD', '## PbD'])],
 'kb_safezone': [('sec_tb.md', ['# E. PbD', '## ⚠️ 개인정보 안심구역'])],
 'kb_leak_case': [('sec_tb.md', ['# F. 유출사고형'])],
 'kb_sbom': [('sec_tb.md', ['# G. SBOM', '## 쉽게 먼저']), ('sec_tb.md', ['# G. SBOM', '## 정의']), ('sec_tb.md', ['# G. SBOM', '## 등장 배경']),
             ('sec_tb.md', ['# G. SBOM', '## NTIA']), ('sec_tb.md', ['# G. SBOM', '## 표준 포맷']), ('sec_tb.md', ['# G. SBOM', '## 오픈소스']), ('sec_tb.md', ['# G. SBOM', '## SBOM 기반'])],
 'kb_supply': [('sec_tb.md', ['# G. SBOM', '## 공급망 보안']), ('sec_tb.md', ['# G. SBOM', '## 제로트러스트 기반'])],
 'sla': [('itsm_sla.md', ['## 5. SLA']), ('itsm_sla.md', ['## 6. SLA 위반']), ('itsm_sla.md', ['## 8. 문제 유형별'])],
 'kb_itsm': [('itsm_sla.md', ['## 1. ITSM'])],
 'kb_itil': [('itsm_sla.md', ['## 2. ITIL'])],
 'kb_iso20000': [('itsm_sla.md', ['## 3. ISO/IEC 20000'])],
 'kb_slm': [('itsm_sla.md', ['## 4. 서비스수준관리']), ('itsm_sla.md', ['## 5. SLA', '### 5-2'])],
 'kb_sla_metric': [('itsm_sla.md', ['## 5. SLA', '### 5-5'])],
 'kb_sla_pi': [('itsm_sla.md', ['## 6. SLA 위반'])],
 'kb_sla_public': [('itsm_sla.md', ['## 7. 분야별', '### 7-1'])],
 'kb_sla_cloud': [('itsm_sla.md', ['## 7. 분야별', '### 7-2'])],
 'kb_sla_fin': [('itsm_sla.md', ['## 7. 분야별', '### 7-3'])],
 # ---- 11/16 AI (GPT 보충 MD + 핵심교재 MD) ----
 'kb_ragft': [('2026-11-16_AI_FT·RAG·윤리·거버넌스_GPT보충.md', ['# Ⅰ. 전체 핵심']), ('2026-11-16_AI_RAG윤리LLM보안_핵심교재.md', ['## Ⅰ. RAG', '### 2. 기술사']), ('2026-11-16_AI_RAG윤리LLM보안_핵심교재.md', ['## Ⅰ. RAG', '### 3. RAG 기본']),
              ('2026-11-16_AI_FT·RAG·윤리·거버넌스_GPT보충.md', ['# Ⅲ. RAG', '## 3. 문서를']), ('2026-11-16_AI_FT·RAG·윤리·거버넌스_GPT보충.md', ['# Ⅲ. RAG', '## 4. 질문을']), ('2026-11-16_AI_RAG윤리LLM보안_핵심교재.md', ['## Ⅰ. RAG', '### 4. 비교표']),
              ('2026-11-16_AI_FT·RAG·윤리·거버넌스_GPT보충.md', ['# Ⅴ. Fine-tuning vs RAG']), ('2026-11-16_AI_FT·RAG·윤리·거버넌스_GPT보충.md', ['# Ⅲ. RAG', '## 6. RAG의 강점']), ('2026-11-16_AI_RAG윤리LLM보안_핵심교재.md', ['## 0. 1교시']), ('2026-11-16_AI_FT·RAG·윤리·거버넌스_GPT보충.md', ['# Ⅵ. 이번 대화'])],
 'kb_ftext': [('2026-11-16_AI_FT·RAG·윤리·거버넌스_GPT보충.md', ['# Ⅱ. Fine-tuning']), ('2026-11-16_AI_RAG윤리LLM보안_핵심교재.md', ['## Ⅰ. RAG', '### 5. 파인튜닝'])],
 'kb_ragadv': [('2026-11-16_AI_RAG윤리LLM보안_핵심교재.md', ['## Ⅱ. Advanced', '### 1. 사람말']), ('2026-11-16_AI_RAG윤리LLM보안_핵심교재.md', ['## Ⅱ. Advanced', '### 2. 기술사']), ('2026-11-16_AI_FT·RAG·윤리·거버넌스_GPT보충.md', ['# Ⅹ. 추가 학습']),
               ('2026-11-16_AI_FT·RAG·윤리·거버넌스_GPT보충.md', ['# Ⅺ. Modular']), ('2026-11-16_AI_FT·RAG·윤리·거버넌스_GPT보충.md', ['# Ⅻ. Agentic']), ('2026-11-16_AI_FT·RAG·윤리·거버넌스_GPT보충.md', ['# ⅩⅢ.']), ('2026-11-16_AI_RAG윤리LLM보안_핵심교재.md', ['## Ⅱ. Advanced', '### 3. 구성도']),
               ('2026-11-16_AI_RAG윤리LLM보안_핵심교재.md', ['## Ⅱ. Advanced', '### 4. 용어']), ('2026-11-16_AI_FT·RAG·윤리·거버넌스_GPT보충.md', ['# ⅩⅥ.', '## A. Advanced'])],
 'kb_aieth2020': [('2026-11-16_AI_RAG윤리LLM보안_핵심교재.md', ['## Ⅲ. 인공지능', '### 1. 사람말']), ('2026-11-16_AI_FT·RAG·윤리·거버넌스_GPT보충.md', ['# ⅩⅣ.', '## 1. 사람말']), ('2026-11-16_AI_FT·RAG·윤리·거버넌스_GPT보충.md', ['# ⅩⅣ.', '## 2. 2020']),
                  ('2026-11-16_AI_RAG윤리LLM보안_핵심교재.md', ['## Ⅲ. 인공지능', '### 4. 생성형']), ('2026-11-16_AI_FT·RAG·윤리·거버넌스_GPT보충.md', ['# ⅩⅣ.', '## 4. AI 윤리 위험']), ('2026-11-16_AI_FT·RAG·윤리·거버넌스_GPT보충.md', ['# ⅩⅣ.', '## 3. 2026', '### 2020 vs 2026']),
                  ('2026-11-16_AI_FT·RAG·윤리·거버넌스_GPT보충.md', ['# ⅩⅣ.', '## 5. 관련 암기송']), ('2026-11-16_AI_FT·RAG·윤리·거버넌스_GPT보충.md', ['# ⅩⅥ.', '## B. AI 윤리'])],
 'kb_aieth2026': [('2026-11-16_AI_FT·RAG·윤리·거버넌스_GPT보충.md', ['# ⅩⅣ.', '## 3. 2026']), ('2026-11-16_AI_FT·RAG·윤리·거버넌스_GPT보충.md', ['# ⅩⅣ.', '## 2. 2020'])],
 'kb_aigov': [('2026-11-16_AI_RAG윤리LLM보안_핵심교재.md', ['## Ⅲ. 인공지능', '### 1. 사람말']), ('2026-11-16_AI_FT·RAG·윤리·거버넌스_GPT보충.md', ['# ⅩⅤ.']), ('2026-11-16_AI_RAG윤리LLM보안_핵심교재.md', ['## Ⅲ. 인공지능', '### 3. AI 거버넌스'])],
 # ---- 11/16 자세히 보강 (드라이브 02_정리MD/네트워크) ----
 'net_tcpcong': [('net_weekly_0107.md', ['# ⑤ TCP 혼잡제어'])],
 # ---- 11/17 최상·상 정식 변환: 교재 링크 ----
 'net2_protocol': [('net_weekly_0107.md', ['# ① 네트워크 프로토콜'])],
 'net2_dv': [('net_weekly_0107.md', ['# ② 거리벡터'])],
 'net2_handshake': [('net_weekly_0107.md', ['# ③ TCP 4-way']), ('net_weekly_0107.md', ['# ④ TCP 3-way'])],
 'net2_slidewin': [('net_weekly_0107.md', ['# ⑦ Sliding'])],
 'net2_oran': [('net_weekly_0107.md', ['# ⑧ Open RAN'])],
 'sec_cmp_isms': [('sec_tb.md', ['# F. 유출사고형'])],
 'sec_ismsp_criteria': [('sec_tb.md', ['# F. 유출사고형'])],
 # ---- 11/17 AI LLM 보안·운영 (드라이브 02_정리MD/AI) ----
 'kb_llmsec': [('2026-11-17_AI_LLM보안.md', ['## Ⅰ. 이해']), ('2026-11-17_AI_LLM보안.md', ['## Ⅱ. LLM 주요']), ('2026-11-17_AI_LLM보안.md', ['## Ⅲ. RAG']), ('2026-11-17_AI_LLM보안.md', ['## Ⅳ. LLM 보안 대응']), ('2026-11-17_AI_LLM보안·운영문제.md', ['## Ⅰ. LLM 보안 및 운영 개요'])],
 'kb_llmops_res': [('2026-11-17_AI_LLM운영·시스템자원.md', ['## Ⅰ. 이해']), ('2026-11-17_AI_LLM운영·시스템자원.md', ['## Ⅱ. 원인']), ('2026-11-17_AI_LLM운영·시스템자원.md', ['## Ⅲ. 문제별']), ('2026-11-17_AI_LLM운영·시스템자원.md', ['## Ⅳ. 성능']), ('2026-11-17_AI_LLM운영·시스템자원.md', ['## Ⅴ. 보안과의']), ('2026-11-17_AI_LLM보안·운영문제.md', ['## Ⅴ. 운영 문제'])],
 'kb_owasp_llm': [('2026-11-17_AI_LLM보안.md', ['## Ⅱ. LLM 주요', '### 1. OWASP'])],
 'kb_promptinj': [('2026-11-17_AI_LLM보안.md', ['## Ⅱ. LLM 주요', '### 3. 프롬프트']), ('2026-11-17_AI_LLM보안.md', ['## Ⅱ. LLM 주요', '### 4. 포이즈닝'])],
 'kb_mcpsec': [('2026-11-17_AI_LLM보안.md', ['## Ⅲ. RAG', '### 3. MCP'])],
 'sec_ddos': [('2026-11-17_AI_LLM운영·시스템자원.md', ['## Ⅴ. 보안과의'])],
 'kb_rag': [('2026-11-16_AI_RAG윤리LLM보안_핵심교재.md', ['## Ⅰ. RAG'])],
 'kb_ft': [('2026-11-16_AI_RAG윤리LLM보안_핵심교재.md', ['## Ⅰ. RAG'])],
 'kb_advrag': [('2026-11-16_AI_RAG윤리LLM보안_핵심교재.md', ['## Ⅱ. Advanced'])],
 'kb_modrag': [('2026-11-16_AI_RAG윤리LLM보안_핵심교재.md', ['## Ⅱ. Advanced'])],
 'kb_agenticrag': [('2026-11-16_AI_FT·RAG·윤리·거버넌스_GPT보충.md', ['# Ⅻ. Agentic RAG'])],
 'w141db_dgov': [('2026-11-18_DB_데이터거버넌스·마스터데이터·MDM.md', ['## Ⅲ.', '### 1. 정의']), ('2026-11-18_DB_데이터거버넌스·마스터데이터·MDM.md', ['## Ⅲ.', '### 3. 데이터 거버넌스'])],
 'w141db_masterdata': [('2026-11-18_DB_데이터거버넌스·마스터데이터·MDM.md', ['## Ⅲ.', '### 4. 마스터 데이터'])],
 'w141db_mdm': [('2026-11-18_DB_데이터거버넌스·마스터데이터·MDM.md', ['## Ⅲ.', '### 5. MDM']), ('2026-11-18_DB_데이터거버넌스·마스터데이터·MDM.md', ['## Ⅲ.', '### 6. 대표적인']), ('2026-11-18_DB_데이터거버넌스·마스터데이터·MDM.md', ['## Ⅲ.', '### 7. MDM']), ('2026-11-18_DB_데이터거버넌스·마스터데이터·MDM.md', ['## Ⅲ.', '### 8. MDM'])],
 'w141db_cmp_gov_mdm': [('2026-11-18_DB_데이터거버넌스·마스터데이터·MDM.md', ['## Ⅲ.', '### 2. 세 개념']), ('2026-11-18_DB_데이터거버넌스·마스터데이터·MDM.md', ['## Ⅲ.', '### 9. 3개'])],
 'w141db_cmp_master_tx': [('2026-11-18_DB_데이터거버넌스·마스터데이터·MDM.md', ['## Ⅲ.', '### 4. 마스터 데이터'])],
 # ---- 11/19 PM 위험관리·EVM (02_정리MD/PM) · SW·DS 교재_20261119 (01_교재) ----
 'kb_riskmgmt': [('2026-11-18_PM_EVM·프로젝트위험관리.md', ['### 2. 프로젝트 위험관리'])],
 'kb_riskresp': [('2026-11-18_PM_EVM·프로젝트위험관리.md', ['### 3. 부정적 위험']), ('2026-11-20_전과목_교재20261120_구글문서.md', ['## 6\\.'])],
 'c1787726288822': [('2026-11-18_PM_EVM·프로젝트위험관리.md', ['### 4. 정량 위험분석'])],
 'c1787712839230': [('2026-11-18_PM_EVM·프로젝트위험관리.md', ['### 1. EVM'])],
 'kb_techdebt': [('2026-11-19_SW·DS_교재20261119_구글문서.md', ['## 3']), ('2026-11-20_전과목_교재20261120_구글문서.md', ['## 4\\.'])],
 'kb_test7': [('2026-11-19_SW·DS_교재20261119_구글문서.md', ['## 1'])],
 'kb_scm': [('2026-11-19_SW·DS_교재20261119_구글문서.md', ['## 2']), ('2026-11-20_전과목_교재20261120_구글문서.md', ['## 1\\.'])],
 # ---- 11/20 교재_20261120 (01_교재) · DS 11/19 GPT MD (02_정리MD/디지털서비스) · CAOS 통합 노트 ----
 'os_locality': [('caos_all.md', ['# 1. 가상 메모리', '## 7) 지역성'])],
 'os_workset': [('caos_all.md', ['# 1. 가상 메모리', '## 8) 스레싱'])],
 'w141db_cc': [('2026-11-20_전과목_교재20261120_구글문서.md', ['## 5\\.'])],
 'w141db_2pl': [('2026-11-20_전과목_교재20261120_구글문서.md', ['## 5\\.'])],
 'w141_cmp_cloudmodel': [('2026-11-19_디지털서비스_클라우드·에이전틱AI·AIDC.md', ['## Ⅲ.', '### 클라우드'])],
 # ---- 11/22 IT경영 핵심암기 모음(05_암기노트) · 경영환경분석 MD (02_정리MD/IT경영) ----
 'isp': [('2026-11-22_IT경영_핵심암기모음_ISP·ISMP_구글문서.md', ['## 1. ISP']), ('2026-11-22_IT경영_핵심암기모음_ISP·ISMP_구글문서.md', ['## 2. ISP'])],
 'ismp': [('2026-11-22_IT경영_핵심암기모음_ISP·ISMP_구글문서.md', ['## 3. ISMP']), ('2026-11-22_IT경영_핵심암기모음_ISP·ISMP_구글문서.md', ['## 4. ISMP'])],
 'kb_cmp_isp_ismp': [('2026-11-22_IT경영_핵심암기모음_ISP·ISMP_구글문서.md', ['## 5.'])],
 'kb_ispguide': [('2026-11-22_IT경영_핵심암기모음_ISP·ISMP_구글문서.md', ['## 6.'])],
 'kb_pest': [('2026-11-22_IT경영_경영환경분석·PEST·SWOT.md', ['# Ⅰ.', '## 2. PEST'])],
 'kb_3c': [('2026-11-22_IT경영_경영환경분석·PEST·SWOT.md', ['# Ⅰ.', '## 3. 3C'])],
 'kb_swot': [('2026-11-22_IT경영_경영환경분석·PEST·SWOT.md', ['# Ⅰ.', '## 4. SWOT'])],
 'kb_cmp_pest_3c_swot': [('2026-11-22_IT경영_경영환경분석·PEST·SWOT.md', ['# Ⅰ.', '## 5.'])],
 'kb_valuechain': [('2026-11-22_IT경영_경영환경분석·PEST·SWOT.md', ['# Ⅱ.', '## 2.']), ('2026-11-22_IT경영_경영환경분석·PEST·SWOT.md', ['# Ⅱ.', '## 3.']), ('2026-11-22_IT경영_경영환경분석·PEST·SWOT.md', ['# Ⅱ.', '## 4.'])],
 'kb_cmp_vc_firm_industry': [('2026-11-22_IT경영_경영환경분석·PEST·SWOT.md', ['# Ⅱ.', '## 5.'])],
 # ---- 11/23 가트너 2027 MD (02_정리MD/IT경영) · 교재_20261123 (경영) ----
 'kb_gartner27': [('2026-11-23_IT경영_가트너2027·AI에이전트통제·지속가능민첩성.md', ['## Ⅰ.'])],
 'kb_cmp_isp_bpr': [('2026-11-23_IT경영_교재20261123_구글문서.md', []), ('2026-11-24_IT경영_IT거버넌스·ISP와BPR·아웃소싱.md', ['## Ⅱ.', '### 1.'])],
 'kb_bpr': [('2026-11-23_IT경영_교재20261123_구글문서.md', [])],
 # ---- 11/24 IT경영 MD (02_정리MD) · 핵심암기 모음 PM·BCP 구역 ----
 'kb_outsourcing': [('2026-11-24_IT경영_IT거버넌스·ISP와BPR·아웃소싱.md', ['## Ⅱ.', '### 3.'])],
 'kb_cmp_itgov_itsm': [('2026-11-24_IT경영_IT거버넌스·ISP와BPR·아웃소싱.md', ['## Ⅱ.', '### 2.'])],
 'kb_itinvest': [('2026-11-24_IT경영_IT거버넌스·ISP와BPR·아웃소싱.md', ['## Ⅷ.'])],
 'itroi': [('2026-11-24_IT경영_IT거버넌스·ISP와BPR·아웃소싱.md', ['## Ⅷ.'])],
 'kb_pm_framework': [('2026-11-23_IT경영_핵심암기모음_PM체계·WBS·ScopeCreep·BCP_구글문서.md', ['## PM 전체 체계'])],
 'kb_wbs': [('2026-11-23_IT경영_핵심암기모음_PM체계·WBS·ScopeCreep·BCP_구글문서.md', ['## WBS'])],
 'kb_cmp_scope_gold': [('2026-11-23_IT경영_핵심암기모음_PM체계·WBS·ScopeCreep·BCP_구글문서.md', ['## Scope Creep'])],
 'kb_bcp': [('2026-11-23_IT경영_핵심암기모음_PM체계·WBS·ScopeCreep·BCP_구글문서.md', ['## BCP'])],
 'kb_drs': [('2026-11-23_IT경영_핵심암기모음_PM체계·WBS·ScopeCreep·BCP_구글문서.md', ['## BCP'])],
 # ---- 11/25 BSC MD (02_정리MD) · 핵심암기 모음 IT경영 구역 · 교재_20261125 (경영) ----
 'bsc': [('2026-11-25_IT경영_BSC.md', ['## 4.']), ('2026-11-25_IT경영_핵심암기모음_BSC·투자분석·투자평가_구글문서.md', ['## BSC']), ('2026-11-25_IT경영_교재20261125_구글문서.md', ['## A. BSC'])],
 'kb_itinvest_proc': [('2026-11-25_IT경영_핵심암기모음_BSC·투자분석·투자평가_구글문서.md', ['## IT 투자분석']), ('2026-11-25_IT경영_교재20261125_구글문서.md', ['## B. IT-ROI'])],
 'kb_itinveval': [('2026-11-25_IT경영_핵심암기모음_BSC·투자분석·투자평가_구글문서.md', ['## IT 투자평가']), ('2026-11-25_IT경영_교재20261125_구글문서.md', ['## C. IT투자평가'])],
 # ---- 11/25 매일 보강 (caos_all) · 누수·세그폴트는 위에 이미 연결 ----
 'os_syscall': [('caos_all.md', ['# 4. 인터럽트', '## 2) 종류'])],
}

DETAIL['itroi'] = DETAIL.get('itroi', []) + [('2026-11-25_IT경영_핵심암기모음_BSC·투자분석·투자평가_구글문서.md', ['## IT-ROI']), ('2026-11-25_IT경영_교재20261125_구글문서.md', ['## B. IT-ROI'])]

# ---- 11/26 매일 보강 (caos_all · 메모리 벽 공부노트 11/6 · ds_1112) ----
DETAIL['ca_mmu'] = DETAIL.get('ca_mmu', []) + [('caos_all.md', ['# 1. 가상 메모리', '## 3)'])]
DETAIL['ca_tlb'] = DETAIL.get('ca_tlb', []) + [('caos_all.md', ['# 1. 가상 메모리', '## 3)'])]
DETAIL['ca_busarb'] = DETAIL.get('ca_busarb', []) + [('caos_all.md', ['# 6. 버스 중재'])]
DETAIL['ca_memwall'] = DETAIL.get('ca_memwall', []) + [('caos_memwall_1106.md', ['# PART 2.', '## 2-1.'])]
DETAIL['ca_cxl'] = DETAIL.get('ca_cxl', []) + [('caos_memwall_1106.md', ['# PART 2.', '## 2-4.']), ('ds_1112.md', ['## Ⅲ.', '### 7.'])]

# ---- 11/27 매일 보강 (금요일 공부노트 11/6 · 칩·메모리 비교표 11/7 · 메모리 7축 11/2 발췌) ----
DETAIL['ca_pim'] = DETAIL.get('ca_pim', []) + [('caos_chip_1107.md', ['# PART 2.', '## 2-3.']), ('caos_memwall_1106.md', ['## 2-5.'])]
DETAIL['ca_pnm'] = DETAIL.get('ca_pnm', []) + [('caos_chip_1107.md', ['# PART 2.', '## 2-3.']), ('caos_memwall_1106.md', ['## 2-5.'])]
DETAIL['ca_gpu'] = DETAIL.get('ca_gpu', []) + [('caos_hw_1106.md', ['# PART 3.', '## 3-2.']), ('caos_chip_1107.md', ['# PART 1.', '## 1-1.'])]
DETAIL['ca_tpu'] = DETAIL.get('ca_tpu', []) + [('caos_hw_1106.md', ['# PART 3.', '## 3-2.']), ('caos_chip_1107.md', ['# PART 1.', '## 1-1.'])]
DETAIL['ca_xpu'] = DETAIL.get('ca_xpu', []) + [('caos_chip_1107.md', ['# PART 1.', '## 1-1.']), ('caos_hw_1106.md', ['# PART 3.', '## 3-2.'])]
DETAIL['ca_asic'] = DETAIL.get('ca_asic', []) + [('caos_chip_1107.md', ['# PART 1.', '## 1-2.'])]
DETAIL['ca_fivenines'] = DETAIL.get('ca_fivenines', []) + [('caos_hw_1106.md', ['# PART 1.', '## 1-4.'])]
DETAIL['ca_tpm'] = DETAIL.get('ca_tpm', []) + [('caos_hw_1106.md', ['# PART 3.', '## 3-5.'])]
DETAIL['ca_raid'] = DETAIL.get('ca_raid', []) + [('caos_storage_1102.md', ['## 저장장치 이름표'])]
DETAIL['ca_riscv'] = DETAIL.get('ca_riscv', []) + [('caos_hw_1106.md', ['# PART 4.']), ('caos_chip_1107.md', ['# PART 1.', '## 1-4.'])]

# ---- 11/28 BCM·BCP·BIA·DRS 통합 MD (02_정리MD/IT경영) — 학생 요청: 네 토픽 교재 연결을 이 MD로 교체 ----
_BCX = '2026-11-28_IT경영_BCP·BCM·BIA.md'
DETAIL['bcm'] = [(_BCX, ['## 2. BCM'])]
DETAIL['bia'] = [(_BCX, ['## 3. BIA'])]
DETAIL['kb_bcp'] = [(_BCX, ['## 4. BCP'])]
DETAIL['kb_drs'] = [(_BCX, ['## 5. DRS'])]
DETAIL['kb_cmp_bcm_bcp'] = [(_BCX, ['## 6. BCM과 BCP'])]
DETAIL['kb_cmp_bia_ra'] = [(_BCX, ['## 3. BIA', '### 라.'])]
DETAIL['kb_cmp_drs_type'] = [(_BCX, ['## 5. DRS', '### 라.'])]
DETAIL['kb_cmp_sync_async'] = [(_BCX, ['## 5. DRS', '### 마.'])]

# ---- 11/28 매일 보강 ----
DETAIL['ca_pollack'] = DETAIL.get('ca_pollack', []) + [('caos_hw_1106.md', ['# PART 4.']), ('caos_chip_1107.md', ['# PART 1.', '## 1-4.'])]

# ---- 11/30 저녁 저장 — 오늘 공부 (02_정리MD 11/30) ----
_SCM = '2026-11-30_IT경영_SCM·납기지연·CCM.md'
_COST = '2026-11-30_SW_대가산정가이드.md'
_MCX = '2026-11-30_디지털서비스_멀티클라우드·IaC·CMP.md'
_OPS = '2026-11-30_디지털서비스_Ops통합비교.md'
_REV = '2026-11-30_전과목_복습암기정리_141회형2회독.md'
DETAIL['kb_supplychain'] = [(_SCM, ['# SCM'])]
DETAIL['kb_ai_inventory'] = [(_SCM, ['# SCM', '### AI 기반'])]
DETAIL['kb_cmp_safety_optimal'] = [(_SCM, ['# SCM', '## 6.'])]
DETAIL['kb_delaylaw'] = [(_SCM, ['# 납기 지연'])]
DETAIL['kb_ccm'] = [(_SCM, ['# 납기 지연'])]
DETAIL['kb_cmp_cpm_ccm'] = [(_SCM, ['# 납기 지연', '## 4.'])]
DETAIL['kb_swcost'] = [(_COST, ['# SW사업'])]
DETAIL['kb_ismpcost'] = [(_COST, ['# SW사업', '### ISMP 수립비 산정 절차'])]
DETAIL['kb_cmp_costmethod'] = [(_COST, ['# SW사업', '### 산정 방식'])]
DETAIL['kb_cloudagnostic'] = [(_MCX, ['# 멀티클라우드'])]
DETAIL['kb_iac'] = [(_MCX, ['# 멀티클라우드', '### Terraform'])]
DETAIL['kb_cloudmgmt'] = [(_MCX, ['# 멀티클라우드', '### CMP'])]
DETAIL['kb_clouddr'] = [(_MCX, ['# 멀티클라우드', '### HA·DR'])]
DETAIL['kb_cmp_as_aa'] = [(_MCX, ['# 멀티클라우드', '### DB 구성'])]
DETAIL['kb_finops'] = [(_OPS, ['# Ops', '### FinOps']), (_MCX, ['# 멀티클라우드'])]
DETAIL['kb_ops'] = [(_OPS, ['# Ops'])]
DETAIL['kb_stp'] = [(_REV, ['## E.'])]
DETAIL['w141_multicloud'] = DETAIL.get('w141_multicloud', []) + [(_MCX, ['# 멀티클라우드'])]
DETAIL['c1788317660742'] = DETAIL.get('c1788317660742', []) + [(_OPS, ['# Ops'])]
# 12/01 저녁 저장 — SW 요구공학
_REQ = '2026-12-01_SW_요구공학.md'
_TB1201 = '2026-12-01_SW_교재20261201_구글문서.md'
DETAIL['c1787810039684'] = DETAIL.get('c1787810039684', []) + [(_REQ, ['## 2. 요구사항과 요구공학']), (_REQ, ['## 4. 요구사항 개발 프로세스']), (_TB1201, ['# A. 깊게 ① 소프트웨어 요구공학'])]
DETAIL['kb_srs'] = [(_REQ, ['## 5. 요구사항 명세서']), (_TB1201, ['# A. 깊게 ① 소프트웨어 요구공학'])]
DETAIL['kb_rtm'] = [(_REQ, ['## 8. RTM']), (_TB1201, ['# B. 깊게 ② 요구사항 추적표 RTM'])]
DETAIL['kb_cmp_trace_dir'] = [(_REQ, ['## 8. RTM', '### 8-1.']), (_TB1201, ['# B. 깊게 ② 요구사항 추적표 RTM'])]
DETAIL['kb_reqmgmt'] = [(_REQ, ['## 7. 요구사항 관리']), (_TB1201, ['# A. 깊게 ① 소프트웨어 요구공학'])]
DETAIL['kb_req_elicit'] = [(_REQ, ['## 3. 요구사항 수집기법'])]
DETAIL['kb_iso25010'] = [(_REQ, ['## 6. 요구사항 품질속성', '### 6-1.'])]
DETAIL['kb_perfreq'] = [(_REQ, ['## 6. 요구사항 품질속성', '### 6-3.'])]
DETAIL['kb_ai_req'] = [(_REQ, ['## 9. AI 프로젝트 요구사항 관리'])]
DETAIL['kb_drift_cmp'] = [(_REQ, ['## 9. AI 프로젝트 요구사항 관리', '### 드리프트 구분'])]
# 12/02: 그림 들어간 교재 HTML(구글 드라이브) 링크 — 맨 앞에 붙임 (links.json)
_REQH = '2026-12-01_SW_요구공학.html'
for _cid in ['c1787810039684','kb_srs','kb_rtm','kb_cmp_trace_dir','kb_reqmgmt','kb_req_elicit','kb_iso25010','kb_perfreq','kb_ai_req','kb_drift_cmp']:
    DETAIL[_cid] = [(_REQH, [])] + DETAIL.get(_cid, [])
_MCH = '2026-11-30_디지털서비스_멀티클라우드_통합_아키텍처.html'
for _cid in ['w141_multicloud','kb_cloudagnostic','kb_iac','kb_cloudmgmt','kb_clouddr','kb_cmp_as_aa']:
    DETAIL[_cid] = [(_MCH, [])] + DETAIL.get(_cid, [])
# 12/02 저녁 저장 — SW 형상관리 (그림 HTML 맨 앞)
_SCM = '2026-12-02_SW_형상관리.md'
_SCMH = '2026-12-02_SW_형상관리.html'
_TB1202 = '2026-12-02_SW_교재20261202_구글문서.md'
DETAIL['kb_scm'] = [(_SCMH, []), (_SCM, ['# 소프트웨어 형상관리']), (_TB1202, [])] + DETAIL.get('kb_scm', [])
DETAIL['kb_baseline'] = [(_SCMH, []), (_SCM, ['# 소프트웨어 형상관리', '## 4.']), (_TB1202, [])]
DETAIL['kb_cmp_baseline_ver'] = [(_SCMH, []), (_SCM, ['# 소프트웨어 형상관리', '## 4.', '### 기준선 vs 버전']), (_TB1202, [])]
DETAIL['kb_cmp_fca_pca'] = [(_SCMH, []), (_SCM, ['# 소프트웨어 형상관리', '## 5.'])]
DETAIL['kb_ftr'] = [(_SCMH, []), (_SCM, ['# 소프트웨어 형상관리', '## 6.']), (_TB1202, [])]
DETAIL['kb_cmp_ftr_audit'] = [(_SCMH, []), (_SCM, ['# 소프트웨어 형상관리', '## 6.', '### FTR vs 형상감사']), (_TB1202, [])]
# 12/03 저녁 저장 — SW 품질보증 묶음 (그림 HTML 맨 앞) · SW 생명주기 단계별 산출물·기준선
_QAH = '2026-12-03_SW_품질보증.html'
_LC = '2026-12-03_SW_생명주기산출물기준선.md'
for _cid in ['kb_sqa','kb_qm','kb_cmp_qa_qc','kb_cmp_vv','kb_cmp_proc_prod_q','kb_inspection','kb_cmp_insp_walk','kb_good_sw','kb_sec_quality','kb_q_metric']:
    DETAIL[_cid] = [(_QAH, [])] + DETAIL.get(_cid, [])
for _cid in ['kb_sqa','kb_cmp_qa_qc','kb_cmp_proc_prod_q']:
    DETAIL[_cid] = DETAIL[_cid] + [(_TB1202, [])]
DETAIL['kb_iso25010'] = [(_QAH, [])] + DETAIL.get('kb_iso25010', [])
DETAIL['c1787715347166'] = [(_QAH, [])] + DETAIL.get('c1787715347166', [])
DETAIL['kb_sdlc_artifacts'] = [(_LC, ['# SW 생명주기']), (_SCM, ['# 소프트웨어 형상관리', '## 4.'])]
DETAIL['kb_cmp_ftr_ccb'] = [(_LC, ['# SW 생명주기', '## 3.']), (_SCM, ['# 소프트웨어 형상관리'])]
DETAIL['kb_ftr'] = DETAIL.get('kb_ftr', []) + [(_LC, ['# SW 생명주기', '## 3.']), (_QAH, [])]
# 12/05 저녁 저장 — 12/04 무중단 배포·CI/CD (그림 HTML 맨 앞) · RTM 보강 · 12/03 품질보증 MD 링크
_ZDH = 'SW_플랫폼엔지니어링-무중단배포-Ops확장_학습교재_20261204_개정판.html'
_ZDM = '2026-12-04_SW_무중단배포·CICD.md'
_TB1203 = '교재_20261203 (SW공학)'
for _cid in ['kb_zdd','kb_cmp_deploy','kb_cmp_rproxy_lb','kb_cmp_canary_ab']:
    DETAIL[_cid] = [(_ZDH, []), (_ZDM, []), (_TB1203, [])]
for _cid in ['kb_cicd','kb_cmp_cicd']:
    DETAIL[_cid] = [(_ZDH, []), (_ZDM, [])]
DETAIL['kb_rtm'] = DETAIL.get('kb_rtm', []) + [(_ZDM, [])]
_QAM = '2026-12-03_SW_품질보증.md'
for _cid in ['kb_sqa','kb_qm','kb_cmp_qa_qc','kb_cmp_vv','kb_cmp_proc_prod_q','c1787715347166']:
    DETAIL[_cid] = DETAIL.get(_cid, []) + [(_QAM, [])]
# 12/06 저녁 저장 — 12/05 SW 아키텍처 분석 · 11/27 애자일 MD(감리 복원) → 스크럼 · 11/30 MD(STP 보완) → STP
_ARM = '2026-12-05_SW_아키텍처분석.md'
for _cid in ['kb_sw_arch','kb_41view','kb_atam','kb_cmp_view_style','kb_cmp_atam_cbam','kb_cmp_test_code_cov']:
    DETAIL[_cid] = [(_ARM, []), ('핵심암기 모음', [])]
DETAIL['c1787726527324'] = DETAIL.get('c1787726527324', []) + [('2026-11-27_SW_애자일·스크럼.md', [])]
DETAIL['kb_stp'] = DETAIL.get('kb_stp', []) + [('2026-11-30_IT경영_SCM·납기지연·CCM.md', [])]
# 12/07 저녁 저장 — DS ① 클라우드 기초·가상화 · 12/06 품질보증·요구공학 복습 MD → SQA·QA vs QC·요구공학
_CLM = '2026-12-07_디지털서비스_클라우드·멀티클라우드·쿠버네티스.md'
_TB1207 = '교재_20261207 (디지털서비스)'
for _cid in ['kb_daas','kb_cmp_vdi_daas','kb_cmp_hypervisor','kb_cmp_vm_container','kb_storage_virt','kb_cmp_paas_faas','kb_cmp_multi_hybrid','kb_cmp_hpa_vpa_ca']:
    DETAIL[_cid] = [(_CLM, []), (_TB1207, [])]
for _cid in ['w141_servicemodel','w141_deploymodel','w141_k8s','w141_multicloud','w141_cmp_cloudmodel']:
    DETAIL[_cid] = [(_CLM, []), (_TB1207, [])] + DETAIL.get(_cid, [])
for _cid in ['kb_sqa','kb_cmp_qa_qc','c1787810039684']:
    DETAIL[_cid] = DETAIL.get(_cid, []) + [('2026-12-06_SW_품질보증·요구공학복습.md', [])]
# 12/07 밤 학생 요청 — 멀티클라우드 카드 📘 교재는 그림 HTML 두 개만 (12/07 · 11/30)
DETAIL['w141_multicloud'] = [('2026-12-07_디지털서비스_클라우드·멀티클라우드·쿠버네티스.html', []), (_MCH, [])]
# 12/08 저녁 저장 — DS ② 클라우드 네이티브·운영
_D08 = '2026-12-08_디지털서비스_쿠버네티스·오토스케일링·민첩성.md'
_TB1208 = '교재_20261208 (디지털서비스)'
DETAIL['kb_autoscaling'] = [(_D08, []), (_TB1208, [])]
DETAIL['kb_durable_agility'] = [(_D08, [])] + DETAIL.get('kb_gartner27', [])
for _cid in ['kb_cloudnative','kb_cn_security','kb_cmp_lift_native']:
    DETAIL[_cid] = [(_TB1208, [])]
DETAIL['kb_serverless'] = [(_TB1208, [])] + DETAIL.get('kb_serverless', [])
DETAIL['w141_k8s'] = [(_D08, [])] + DETAIL.get('w141_k8s', [])
# 12/08 밤 — 블록체인 1시간 정리 (Claude, 깃 링크)
_BCM = '2026-12-08_디지털서비스_블록체인_1시간정리.md'
for _cid in ['kb_bc_storage_cmp','kb_cbdc','kb_nft','kb_smart_contract','kb_defi','kb_stablecoin','kb_sto']:
    DETAIL[_cid] = [(_BCM, [])]
for _cid in ['w141_blockchain','w141_consensus','w141_cmp_blockchain']:
    DETAIL[_cid] = DETAIL.get(_cid, []) + [(_BCM, [])]
# 12/09 저녁 저장 — DS ③ AI 서비스 + 12/8 22시 이후 MD(IaC·스토리지·ISO 27017:2026)
_D09 = '2026-12-09_디지털서비스_에이전틱AI·다중에이전트·피지컬AI.md'
_TB1209 = '교재_20261209 (디지털서비스)'
for _cid in ['kb_agentic','kb_mas','kb_physical']:
    DETAIL[_cid] = [(_D09, []), (_TB1209, [])] + DETAIL.get(_cid, [])
DETAIL['kb_cmp_single_multi_agent'] = [(_D09, []), (_TB1209, [])]
for _cid in ['kb_mllm','kb_ontology','kb_cmp_onto_rdb']:
    DETAIL[_cid] = [(_D09, []), (_TB1209, [])]
DETAIL['kb_iac'] = DETAIL.get('kb_iac', []) + [(_D08, []), (_TB1208, [])]
DETAIL['kb_cmp_storage3'] = [(_D08, []), (_TB1208, [])]
DETAIL['w141_iso27017'] = [(_D08, []), (_TB1208, [])] + DETAIL.get('w141_iso27017', [])
# 12/09 밤 다시 저장 — 그림 HTML 맨 앞 · 퍼듀 · 디지털 트윈
_D09H = '2026-12-09_디지털서비스_에이전틱AI·다중에이전트·피지컬AI.html'
DETAIL['kb_purdue'] = [(_D09, [])]
DETAIL['w141_digitaltwin'] = [(_D09, [])] + DETAIL.get('w141_digitaltwin', [])
DETAIL['w141_cmp_dtmeta'] = [(_D09, [])] + DETAIL.get('w141_cmp_dtmeta', [])
for _cid in ['kb_agentic','kb_mas','kb_physical','kb_cmp_single_multi_agent','kb_mllm','kb_ontology','kb_cmp_onto_rdb','kb_purdue','w141_digitaltwin','w141_cmp_dtmeta']:
    DETAIL[_cid] = [(_D09H, [])] + DETAIL.get(_cid, [])
# 12/10 저녁 저장 — DS ④ AI 인프라·엣지 (그림 HTML 맨 앞)
_D10 = '2026-12-10_디지털서비스_All-reduce·AI데이터센터·AI슈퍼컴퓨팅.md'
_D10H = '2026-12-10_디지털서비스_All-reduce·AI데이터센터·AI슈퍼컴퓨팅.html'
_TB1210 = '교재_20261210 (디지털서비스)'
for _cid in ['kb_aidc','kb_allreduce']:
    DETAIL[_cid] = [(_D10H, []), (_D10, []), (_TB1210, [])] + DETAIL.get(_cid, [])
for _cid in ['kb_aisupercomp','kb_cmp_hpc_cloud_aisc','kb_qml','kb_edge','kb_mec']:
    DETAIL[_cid] = [(_D10H, []), (_D10, []), (_TB1210, [])]
# 12/11 낮 — 클라우드 네이티브 성숙도 모델 (교재 HTML의 'NIA 네이티브·성숙도' 구역)
DETAIL['kb_cn_maturity'] = [('2026-12-07_디지털서비스_클라우드·멀티클라우드·쿠버네티스.html', [])]
# 12/11 저녁 저장 — DS ⑤ API·웹 서비스 + 12/10 MD 새 판
_D11 = '2026-12-11_디지털서비스_클라우드네이티브·SOAP·REST API.md'
_TB1211 = '교재_20261211 (디지털서비스)'
DETAIL['kb_cn_maturity'] = DETAIL.get('kb_cn_maturity', []) + [(_D11, [])]
for _cid in ['w141_soap','w141_rest','w141_cmp_api']:
    DETAIL[_cid] = [(_D11, []), (_TB1211, [])] + DETAIL.get(_cid, [])
for _cid in ['kb_oas','kb_apigw','kb_jwt','kb_apim','kb_cmp_apim_gw','kb_openapi','kb_tam']:
    DETAIL[_cid] = [(_D11, []), (_TB1211, [])]
DETAIL['kb_cmp_edge_cloud'] = [(_D10H, []), (_D10, [])]
# 12/12 — 디지털 역기능 (12/11 MD 새 판)
DETAIL['kb_digital_dysfunction'] = [(_D11, [])]
# 12/13 — 가트너 2027 복습 MD(12/12)
DETAIL['kb_gartner27'] = [('2026-12-12_디지털서비스_가트너2027·월드모델·에이전트신원.md', [])] + DETAIL.get('kb_gartner27', [])
# 12/14 — AI 학습데이터 품질관리·앙상블·PR-ROC (HTML 먼저) · 12/13 월드모델·SLAM·지오패트리에이션 MD
_D14 = '2026-12-14_AI_학습데이터품질관리·앙상블·PR-ROC곡선.md'
_D14H = '2026-12-14_AI_학습데이터품질관리·앙상블·PR-ROC곡선.html'
_TB1214 = '교재_20261214 (AI·통계)'
for _k in ['kb_aidq','kb_cmp_aidq_dq','kb_ensemble','kb_bagging','kb_randomforest','kb_boosting','kb_stacking','kb_cmp_ensemble3','kb_cmp_pr_roc']:
    DETAIL[_k] = [(_D14H, []), (_D14, []), (_TB1214, [])]
_D13 = '2026-12-13_디지털서비스_월드모델·SLAM·지오패트리에이션.md'
for _k in ['kb_worldmodel','kb_slam','kb_geopatriation']:
    DETAIL[_k] = [(_D13, [])]
DETAIL['kb_finops'] = DETAIL.get('kb_finops', []) + [(_D13, [])]
# 12/15 — AI 기본법·윤리·거버넌스·XAI (HTML 먼저) · 12/14 MD 새 판(과적합·과소적합·L1/L2·기초 용어 4개)
_D15 = '2026-12-15_AI_기본법·윤리·거버넌스.md'
_D15H = '2026-12-15_AI_기본법·윤리·거버넌스.html'
_TB1215 = '교재_20261215 (AI·통계)'
for _k in ['kb_aiact','kb_highimpact_ai','kb_cmp_kr_eu_aiact','kb_xai']:
    DETAIL[_k] = [(_D15H, []), (_D15, []), (_TB1215, [])]
for _k in ['kb_aigov','kb_aieth2026','kb_aieth2020']:
    DETAIL[_k] = [(_D15H, []), (_D15, []), (_TB1215, [])] + DETAIL.get(_k, [])
for _k in ['kb_overfitting','kb_underfitting','kb_cmp_overfit_underfit','kb_regularization','kb_cmp_l1_l2','kb_cmp_bias_variance']:
    DETAIL[_k] = [(_D14H, []), (_D14, []), (_TB1214, [])]
# 12/16 — RAG·벡터 DB·ANN·HNSW·IVF·Transformer·Self-Attention·MoE·Physical AI vs 생성형 (HTML 먼저)
_D16 = '2026-12-16_AI_RAG·벡터DB·ANN.md'
_D16H = '2026-12-16_AI_RAG·벡터DB·ANN.html'
_TB1216 = '교재_20261216 (AI·통계)'
for _k in ['kb_vectordb','kb_ann','kb_cmp_knn_ann','kb_hnsw','kb_ivf','kb_cmp_hnsw_ivf','kb_transformer','kb_selfattn','kb_moe','kb_cmp_dense_moe','kb_cmp_physical_genai']:
    DETAIL[_k] = [(_D16H, []), (_D16, []), (_TB1216, [])]
for _k in ['kb_rag','kb_ragadv','kb_advrag','kb_physical']:
    DETAIL[_k] = [(_D16H, []), (_D16, []), (_TB1216, [])] + DETAIL.get(_k, [])
# 12/17 — AI 프라이버시 리스크·TRiSM(12/17 MD) · 거버넌스 보완(12/16 MD 22시 판 'AI 거버넌스·위험관리·플랫폼' 절)
_D17 = '2026-12-17_AI_LLM보안·프라이버시·PET.md'
_TB1217 = '교재_20261217 (AI·통계)'
DETAIL['kb_aipriv_risk'] = [(_D17, []), (_TB1217, [])]
DETAIL['kb_aitrism'] = [(_D17, []), (_D16, [])]
for _k in ['kb_nist_airmf','kb_iso42001','kb_cmp_42001_23894_rmf']:
    DETAIL[_k] = [(_D16, []), (_D17, [])]
# 12/17 추가 저장 — OWASP 2026 · 인젝션 · MCP · PET 보강 (12/17 MD 2~4·6절)
DETAIL['kb_owasp_llm26'] = [(_D17, []), (_TB1217, [])]
for _k in ['kb_promptinj', 'kb_mcpsec', 'kb_pet', 'kb_owasp_llm']:
    DETAIL[_k] = [(_D17, []), (_TB1217, [])] + list(DETAIL.get(_k, []))
# 12/18 — AI 감리 · 통계 (12/18 MD 1~17절)
_D18 = '2026-12-18_AI_AI감리·통계.md'
_TB1218 = '교재_20261218 (AI·통계)'
for _k in ['kb_ai_audit','kb_cmp_desc_infer','kb_sampling','kb_estimation','kb_clt','kb_hyptest','kb_ttest','kb_cmp_ttest_ind_paired','kb_regression','kb_cmp_mlr_logistic','kb_multicol','kb_homosced','kb_cmp_multicol_hetero','kb_corr','kb_chisq','kb_anova','kb_cmp_ttest_anova','kb_cmp_anova_1way_2way','kb_bayes']:
    DETAIL[_k] = [(_D18, []), (_TB1218, [])]
DETAIL['sw_audit'] = [(_D18, [])] + list(DETAIL.get('sw_audit', []))
# 12/20 밤 — 셀프 어텐션 MD (12/21 저녁 저장)
_D20 = '2026-12-20_AI_셀프어텐션.md'
_sa = list(DETAIL.get('kb_selfattn', []))
DETAIL['kb_selfattn'] = _sa[:1] + [(_D20, [])] + _sa[1:]  # 그림 HTML(12/16) 맨 앞 유지
# 12/21 밤 — 정보보안 제로트러스트·N2SF·접근통제 MD (12/21 다시 저장)
_D21 = '2026-12-21_정보보안_제로트러스트·N2SF·접근통제.md'
_TB1221 = '교재_20261221 (보안)'
for _k in ['kb_zerotrust','kb_n2sf','sec_access']:
    DETAIL[_k] = [(_D21, []), (_TB1221, [])] + list(DETAIL.get(_k, []))
for _k in ['kb_cmp_perim_zt','kb_cmp_netsep_n2sf','kb_cmp_rbac_abac']:
    DETAIL[_k] = [(_D21, []), (_TB1221, [])]
# MD 4절 '자기 전 읽기용'(아직 안 본 범위) — 기존 카드에 읽기 링크만
for _k in ['w141_iso27017','sec_cmp_idsips','kb_cn_security']:
    DETAIL[_k] = list(DETAIL.get(_k, [])) + [(_D21, [])]
# 12/22 — AI 보안 안내서·OWASP Agentic·AI 자율방어 MD
_D22 = '2026-12-22_정보보안_AI보안안내서·OWASP Agentic·AI자율방어.md'
_TB1222 = '교재_20261222 (보안·AI)'
for _k in ['kb_owasp_asi26','kb_cmp_llm_agentic','kb_kisa_aisec','kb_cmp_secfor_secby','kb_agent_control','kb_cmp_hitl_hotl','kb_ai_autodef','kb_ai_pentest','kb_cmp_pentest']:
    DETAIL[_k] = [(_D22, []), (_TB1222, [])]
DETAIL['kb_zerotrust'] = [(_D22, [])] + list(DETAIL.get('kb_zerotrust', []))
# 12/23 — 비인간 신원관리·PET MD
_D23 = '2026-12-23_정보보안_비인간신원관리·PET.md'
_TB1223 = '교재_20261223 (보안·개인정보)'
for _k in ['kb_nhi','kb_dp','kb_sdg','kb_fl','kb_confcomp']:
    DETAIL[_k] = [(_D23, []), (_TB1223, [])]
DETAIL['kb_cmp_enclave_cvm'] = [(_D23, [])]
for _k in ['kb_pet','kb_he_type','kb_mpc','kb_zkp','kb_pseudo_tech','kb_he_dp_sdg','kb_pet_abbr']:
    DETAIL[_k] = [(_D23, []), (_TB1223, [])] + list(DETAIL.get(_k, []))
# 12/24 — PET 복습·랜섬웨어·APT·DDoS·포렌식·PIA·관제 MD
_D24 = '2026-12-24_정보보안_PET·랜섬웨어APT_DDoS·디지털포렌식.md'
_TB1224 = '교재_20261224 (정보보안)'
for _k in ['kb_killchain','kb_attck','kb_pia','kb_cmp_airisk_pia','kb_cmp_siem_soar','kb_ctem','kb_asm']:
    DETAIL[_k] = [(_D24, []), (_TB1224, [])]
for _k in ['sec_ransom','sec_apt','sec_ddos','sec_forensic','kb_aipriv_risk','kb_dp','kb_fl','kb_he_type']:
    DETAIL[_k] = [(_D24, []), (_TB1224, [])] + list(DETAIL.get(_k) or [])
for _k in ['kb_pet','kb_sdg','kb_mpc','kb_zkp','kb_confcomp']:
    DETAIL[_k] = [(_D24, [])] + list(DETAIL.get(_k) or [])
# 12/25 — ISMS-P·망법·PQC·암호 민첩성 MD + 복습(연합학습·파인튜닝·ASI)
_D25 = '2026-12-25_정보보안_ISMS-P·PQC·암호민첩성.md'
_TB1225 = '교재_20261225 (보안)'
for _k in ['kb_isms_operate','kb_isms_cert','kb_cmp_isms_simple','kb_netact26','kb_crypto_agility']:
    DETAIL[_k] = [(_D25, []), (_TB1225, [])]
for _k in ['sec_cmp_isms','sec_ismsp_criteria','sec_isms_target','kb_leak_case','sec_pqc','sec_cmp_qkdpqc']:
    DETAIL[_k] = [(_D25, []), (_TB1225, [])] + list(DETAIL.get(_k) or [])
for _k in ['kb_fl','kb_ft','kb_ftext','kb_owasp_asi26']:
    DETAIL[_k] = [(_D25, [])] + list(DETAIL.get(_k) or [])
# 12/24 수업 복습 HTML(12/24 저장 뒤에 올라옴) — 12/24 카드 맨 앞
_H24 = '2026-12-24_정보보안_수업복습.html'
for _k in ['kb_killchain','kb_attck','kb_pia','kb_cmp_airisk_pia','kb_cmp_siem_soar','kb_ctem','kb_asm','sec_ransom','sec_apt','sec_ddos','sec_forensic',
           'kb_aipriv_risk','kb_dp','kb_fl','kb_he_type','kb_pet','kb_sdg','kb_mpc','kb_zkp','kb_confcomp']:
    DETAIL[_k] = [(_H24, [])] + list(DETAIL.get(_k) or [])
# 12/26 — 보안 주간 복습 MD
_D26 = '2026-12-26_정보보안_제로트러스트·PET·ISMS-P.md'
_D25H = '2026-12-25_정보보안_ISMS-P·PQC·암호민첩성.md'
DETAIL['kb_cmp_modfab'] = [(_D26, [])]
DETAIL['kb_hndl'] = [(_D26, []), (_D25H, [])]
for _k in ['kb_nhi','kb_asm','kb_ctem','kb_cmp_secfor_secby','sec_access','kb_dp','kb_mpc','kb_fl','kb_attck','sec_ransom','kb_owasp_asi26',
           'kb_zerotrust','kb_n2sf','kb_cmp_rbac_abac','sec_cmp_blpbiba','kb_pet','kb_he_type','kb_zkp','kb_confcomp','kb_sdg',
           'sec_apt','kb_killchain','sec_ddos','sec_forensic','kb_cmp_siem_soar','sec_pqc','sec_ismsp_criteria','kb_isms_operate','kb_isms_cert','sec_isms_target']:
    DETAIL[_k] = [(_D26, [])] + list(DETAIL.get(_k) or [])
# 12/27 — 학원 보안 모의 복기 MD
_D27 = '2026-12-27_정보보안_ASI·접근통제·SIEM-SOAR.md'
for _k in ['kb_aer','kb_ai_purple','kb_cmp_ecc_rsa','kb_safemeasure']:
    DETAIL[_k] = [(_D27, [])]
for _k in ['kb_cmp_siem_soar','kb_nhi','sec_cmp_blpbiba','sec_access','kb_owasp_asi26','kb_ai_pentest','kb_ai_autodef',
           'sec_vpn','sec_cmp_ipsecssl','kb_pseudo_tech','kb_asm','kb_cmp_pentest']:
    DETAIL[_k] = [(_D27, [])] + list(DETAIL.get(_k) or [])
# 12/28 — DB 정규화·무결성·반정규화·모델링·CRUD MD + 교재
_D28 = '2026-12-28_DB_정규화·무결성·데이터모델링.md'
_TB1228 = '교재_20261228 (DB·보안)'
for _k in ['kb_fd','kb_integrity','kb_dmodel','kb_cmp_identrel','kb_crud']:
    DETAIL[_k] = [(_D28, []), (_TB1228, [])]
DETAIL['kb_entity'] = [(_D28, [])]
for _k in ['w141db_norm','w141db_denorm','w141db_cmp_norm']:
    DETAIL[_k] = [(_D28, []), (_TB1228, [])] + list(DETAIL.get(_k) or [])
# 12/29 — DB 트랜잭션·격리수준·병행제어·회복 MD + 교재
_D29 = '2026-12-29_DB_트랜잭션·병행제어·회복.md'
_TB1229 = '교재_20261229 (DB)'
for _k in ['kb_mvcc','kb_tso','kb_occ','w141db_tx','w141db_txstate','w141db_isolation','w141db_cc','w141db_2pl','w141db_recovery','w141db_cmp_update','os_deadlock']:
    DETAIL[_k] = [(_D29, []), (_TB1229, [])] + list(DETAIL.get(_k) or [])
# 12/30 — DB 인덱스·튜닝·분산 DB·NoSQL·CAP·지식그래프 MD + 교재
_D30 = '2026-12-30_DB_인덱스·해싱.md'
_TB1230 = '교재_20261230 (DB)'
for _k in ['kb_index','kb_cmp_btree_hash','kb_cmp_cluster','kb_exthash','kb_dbtune','kb_optimizer','kb_hint','kb_ddb','kb_cmp_hvpart','kb_sharding',
           'kb_cmp_part_shard','kb_ddb_transp','kb_base','kb_kg','kb_cmp_onto_kg','kb_graphrag',
           'w141db_nosql','w141db_nosqlmodel','w141db_cmp_rdb_nosql','w141db_cap','kb_ontology','kb_cmp_onto_rdb']:
    DETAIL[_k] = [(_D30, []), (_TB1230, [])] + list(DETAIL.get(_k) or [])
# 12/31 — DB 인덱스·해싱·옵티마이저 복습 MD · XGBoost MD + 교재
_D31 = '2026-12-31_DB_인덱스·해싱·옵티마이저.md'
_X31 = '2026-12-31_AI_XGBoost.md'
_TB1231 = '교재_20261231 (DB)'
DETAIL['kb_xgboost'] = [(_X31, [])] + list(DETAIL.get('kb_boosting') or [])
DETAIL['kb_boosting'] = [(_X31, [])] + list(DETAIL.get('kb_boosting') or [])
DETAIL['kb_cmp_rbo_cbo'] = [(_D31, []), (_D30, []), (_TB1230, [])]
for _k in ['kb_index','kb_cmp_cluster','kb_exthash','kb_optimizer','kb_hint','w141db_denorm','kb_ontology','kb_kg']:
    DETAIL[_k] = [(_D31, [])] + list(DETAIL.get(_k) or [])
for _k in ['kb_vectordb','kb_hnsw','kb_ivf','kb_cmp_hnsw_ivf','kb_ann']:
    DETAIL[_k] = [(_TB1231, [])] + list(DETAIL.get(_k) or [])
for _k in ['kb_datalake','kb_cmp_lake_dw','w141db_dgov','w141db_mdm']:
    DETAIL[_k] = [(_TB1231, [])] + list(DETAIL.get(_k) or [])
# 1/1 — 벡터DB·NoSQL·데이터 거버넌스 MD
_D0101 = '2027-01-01_DB_벡터DB·NoSQL·데이터거버넌스.md'
DETAIL['kb_pq'] = [(_D0101, []), (_TB1231, [])]
for _k in ['kb_vectordb','kb_hnsw','kb_ivf','kb_cmp_hnsw_ivf','kb_ann','w141db_nosql','w141db_nosqlmodel','w141db_dgov','w141db_mdm','w141db_masterdata',
           'w141db_cmp_gov_mdm','kb_cmp_cluster','kb_ddb_transp']:
    DETAIL[_k] = [(_D0101, [])] + list(DETAIL.get(_k) or [])

# 1/2 — 해싱·하이브리드 검색 / 데이터 레이크 / 가치평가·자산화 / 벡터 검색·지식그래프 복습 MD
_H0102 = '2027-01-02_DB_해싱·하이브리드검색.md'
_L0102 = '2027-01-02_DB_데이터레이크·스웜프.md'
_V0102 = '2027-01-02_DB_데이터가치평가·자산화.md'
_G0102 = '2027-01-02_DB_벡터검색·지식그래프_복습.md'
DETAIL['kb_datavalue'] = [(_V0102, [])]
DETAIL['kb_dataasset'] = [(_V0102, [])]
DETAIL['kb_hybridsearch'] = [(_H0102, [])]
DETAIL['kb_hashing'] = [(_H0102, []), (_D30, [])]
DETAIL['kb_cmp_hashing'] = [(_H0102, []), (_D30, [])]
DETAIL['kb_cmp_vdb_kg'] = [(_G0102, [])]
for _k in ['kb_exthash','kb_cmp_btree_hash','kb_index']:
    DETAIL[_k] = [(_H0102, [])] + list(DETAIL.get(_k) or [])
for _k in ['kb_datalake','kb_cmp_lake_dw']:
    DETAIL[_k] = [(_L0102, [])] + list(DETAIL.get(_k) or [])
for _k in ['kb_vectordb','kb_pq','kb_cmp_hnsw_ivf','kb_hnsw','kb_ivf','kb_ontology','kb_kg','kb_cmp_onto_kg']:
    DETAIL[_k] = [(_G0102, [])] + list(DETAIL.get(_k) or [])
