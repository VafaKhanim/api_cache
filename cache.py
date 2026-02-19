#uvicorn main:app --reload --> terminal

import time


def cache_with_ttl(ttl):
    def decorator(func):
        cache = {}

        def wrapper(*args, **kwargs):
            cache_key = str(args) + str(kwargs)
            current_time = time.time()

            if cache_key in cache:
                result, expires_at = cache[cache_key]
                if current_time < expires_at:
                    print(f"[CACHE HIT] {func.__name__}")
                    return result
                else:
                    print(f"[CACHE EXPIRED] {func.__name__}")

            print(f"[RUNNING FUNCTION] {func.__name__}")
            result = func(*args, **kwargs)
            cache[cache_key] = (result, current_time + ttl)
            return result

        wrapper.clear_cache = lambda: cache.clear()
        return wrapper
    return decorator