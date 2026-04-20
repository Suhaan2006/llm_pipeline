from tenacity import retry, wait_exponential, stop_after_attempt

@retry(wait=wait_exponential(min=1, max=10), stop=stop_after_attempt(3))
def robust_llm_call(func, *args, **kwargs):
    return func(*args, **kwargs)