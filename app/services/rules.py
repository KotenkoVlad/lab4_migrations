# 10 м/с = 36 км/год; пориви допускаємо до 15 м/с = 54 км/год
MAX_WIND_KPH = 36.0
MAX_GUST_KPH = 54.0


def is_safe_to_go_out(wind_kph: float | None, gust_kph: float | None) -> bool:
    """True, якщо вітер і пориви в межах норми. Немає даних про вітер -> False."""
    if wind_kph is None or wind_kph > MAX_WIND_KPH:
        return False
    if gust_kph is not None and gust_kph > MAX_GUST_KPH:
        return False
    return True