from amount_check import check_money
from collections import Counter



def test_matching_amounts_pass():
    rep = []
    label = "label"
    krw = 3000000000
    korean = '금삼십억원'
    check_money(rep, label, krw, korean)
    c = Counter(result.validation_result for result in rep)
    assert c == Counter({"pass": 1, "warn": 0, "fail": 0})


def test_korean_with_blank_passed():
    rep = []
    label = "label"
    krw = 3000000000
    korean = '금 삼십억 원'
    check_money(rep, label, krw, korean)
    c = Counter(result.validation_result for result in rep)
    assert c == Counter({"pass": 1, "warn": 0, "fail": 0})


def test_different_amounts_fail():
    rep = []
    label = "label"
    krw = 3500000000
    korean = '금삼십억원'
    check_money(rep, label, krw, korean)
    c = Counter(result.validation_result for result in rep)
    assert c == Counter({"pass": 0, "warn": 0, "fail": 1})

def test_korean_None_warning():
    rep = []
    label = "label"
    krw = 3000000000
    korean = None
    check_money(rep, label, krw, korean)
    c = Counter(result.validation_result for result in rep)
    assert c == Counter({"pass": 0, "warn": 1, "fail": 0})

def test_korean_empty_warning():
    rep = []
    label = "label"
    krw = 3000000000
    korean = ''
    check_money(rep, label, krw, korean)
    c = Counter(result.validation_result for result in rep)
    assert c == Counter({"pass": 0, "warn": 1, "fail": 0})

def test_whitespace_only_korean_warning():
    rep = []
    label = "label"
    krw = 3000000000
    korean = ' '
    check_money(rep, label, krw, korean)
    c = Counter(result.validation_result for result in rep)
    assert c == Counter({"pass": 0, "warn": 1, "fail": 0})

def test_krw_zero_and_korean_None_double_warning():
    rep = []
    label = "label"
    krw = 0
    korean = None
    check_money(rep, label, krw, korean)
    c = Counter(result.validation_result for result in rep)
    assert c == Counter({"pass": 0, "warn": 2, "fail": 0})

def test_krw_zero_and_korean_empty_double_warning():
    rep = []
    label = "label"
    krw = 0
    korean = ''
    check_money(rep, label, krw, korean)
    c = Counter(result.validation_result for result in rep)
    assert c == Counter({"pass": 0, "warn": 2, "fail": 0})

def test_krw_zero_warning():
    rep = []
    label = "label"
    krw = 0
    korean = '금삼십억원'
    check_money(rep, label, krw, korean)
    c = Counter(result.validation_result for result in rep)
    assert c == Counter({"pass": 0, "warn": 1, "fail": 0})

def test_krw_zero_and_equal_korean_warning():
    rep = []
    label = "label"
    krw = 0
    korean = '금영원'
    check_money(rep, label, krw, korean)
    c = Counter(result.validation_result for result in rep)
    assert c == Counter({"pass": 0, "warn": 1, "fail": 0})