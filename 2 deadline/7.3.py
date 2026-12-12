def calc_avg(num: list[float]) -> float:
    if not num:
        return 0.0
    return sum(num) / len(num)

def fmt_fio(fi: list[str], capitalize : bool = True) -> str:
    fio= ' '.join(fi)
    return fio.title() if capitalize else fio

def filter_scores (data_dict: dict[str, float], min_value: float) -> dict[str, float]:
    result: dict[str, float] = {}
    for k, v in data_dict.items():
        if min_value >= min_value:
            result[k] = min_value
    return result