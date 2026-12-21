# 12/21 저녁 저장 — 12/20 밤 22시 감리가 올린 02_정리MD '2026-12-20_AI_셀프어텐션.md' 반영(일지 380: 공부방에서 셀프 어텐션과 잔차 연결 구분)
#   기존 카드 kb_selfattn(12/16) 보강: 흐름 한 줄 · 잔차 연결 구분 · 트랜스포머 관계
#   오늘(12/21 월) 일지 줄 381~383은 아침 지시·교재 준비라 공부 기록 아님 → 오늘 공부 카드 없음
#   두음: 새 확정 두음 없음(MD '별도 추가 없음')

TOPICS_AL_NEW = []


def _p_selfattn(c):
    c['kw'] += ' · 흐름: 동일 입력 → Q·K·V 생성 → QKᵀ/√dk → Softmax → V 가중합'
    c['pair'] = c['pair'] + ' · Self-Attention ≠ 잔차 연결(트랜스포머 블록의 별도 구성요소, 입력을 더하는 것)'
    c['kb'] = c['kb'] + [
        ('흐름','동일 입력 → Q·K·V 생성 → QKᵀ/√dk → Softmax → V 가중합','5단계 순서'),
        ('구분','잔차 연결 (Residual)','Self-Attention이 아니라 트랜스포머 블록의 별도 구성요소')]
    c['related'] = list(dict.fromkeys(list(c.get('related') or []) + ['kb_transformer']))


PATCH_AL = {'kb_selfattn': _p_selfattn}
