from dataclasses import dataclass
from amount_parser import parse_korean_amount
from typing import Literal

@dataclass
class AmountInfo:
    label: str
    validation_result: Literal["pass", "fail", "warn"]
    description: str


def check_money(result: list[AmountInfo], label: str, krw: int, korean: str | None):
    wrong = False
    if not krw:
        result.append(AmountInfo(label,
                                "warn",
                                (f'확인 필요: 계약서 숫자 금액이 "0" 입니다. ')))
        wrong = True     

    if not korean or not korean.strip():         
        result.append(AmountInfo(label, 
                                "warn",
                                (f"확인 필요: 계약서 한글 금액을 확인해주세요.")))
        wrong = True

    if wrong:
        return
    
    korean_to_krw = parse_korean_amount(korean)

    if krw == korean_to_krw:
        result.append(AmountInfo(label, 
                                "pass",
                                (f"맞음: 한글 '{korean}' → 산출 {korean_to_krw:,} == 기재 {krw:,}")))
    
    else:
        result.append(AmountInfo(label, 
                                "fail",
                                (f"틀림: 한글 '{korean}' → 산출 {korean_to_krw:,} vs 기재 {krw:,}")))