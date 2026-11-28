from ..wash_fingerprint.contracts import Prepared
from .contracts import Disposition, Draft


def interpret(resolved: Prepared, value: float, uncertainty: float) -> Draft:
    probe = resolved.record

    def block(reason: str) -> Draft:
        return Draft(resolved,Disposition.MANUAL,0,0,1,0,0,reason,'')

    def normal(reason: str) -> Draft:
        return Draft(resolved,Disposition.NORMAL,0,0,1,0,0,reason,'')

    def proposal(qty: int, priority: float, minutes: int, reason: str, resource: str,
                 *, minimum: int | None = None, unit: int = 1) -> Draft:
        return Draft(resolved,Disposition.BOOKED,qty,qty if minimum is None else minimum,
                     unit,priority,minutes,reason,resource)

    load, water, spin, vibration, cycles, rinse = resolved.raw
    if (water > 92 and spin < 540) or (rinse >= 4 and probe.window < 42):
        return block('疑似残水或重漂期间缺维护隔离窗')
    if value < .48 and vibration < 11:
        return normal('洗涤指纹未进门店停机复测区')
    booked = 2 if cycles >= 170 and vibration >= 12 else 1
    urgency = value * 62 + max(0, vibration-9) * 2.6 + rinse * 2
    return proposal(booked, urgency, 20 + booked*7, '安排门店轮休复测并回读排水票', '门店停机')
