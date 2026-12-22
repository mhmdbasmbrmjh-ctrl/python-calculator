import math


def calculate(a: float, op: str, b: float = 0.0) -> float:
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        if b == 0:
            raise ZeroDivisionError("لا يمكن القسمة على صفر.")
        return a / b
    if op == "**":
        return a ** b
    if op == "%":
        if b == 0:
            raise ZeroDivisionError("لا يمكن حساب الباقي على صفر.")
        return a % b
    if op == "sqrt":
        if a < 0:
            raise ValueError("لا يوجد جذر تربيعي لعدد سالب في الأعداد الحقيقية.")
        return math.sqrt(a)
    raise ValueError("عملية غير مدعومة.")
