import concurrent.futures
import time

def cpu_bound_task(n):
    result = 0
    for i in range(n):
        result += i
    return result

def parallelize_cpu_bound_task(n, num_workers):
    with concurrent.futures.ThreadPoolExecutor(max_workers=num_workers) as executor:
        futures = [executor.submit(cpu_bound_task, n) for _ in range(num_workers)]
        results = [future.result() for future in futures]
    return results

def main():
    n = 10000000
    num_workers = 4
    start_time = time.time()
    results = parallelize_cpu_bound_task(n, num_workers)
    end_time = time.time()
    print(f"Results: {results}")
    print(f"Time taken: {end_time - start_time} seconds")

if __name__ == "__main__":
    main()
```

```python
import concurrent.futures
import time

def cpu_bound_task(n):
    result = 0
    for i in range(n):
        result += i
    return result

def parallelize_cpu_bound_task(n, num_workers):
    with concurrent.futures.ProcessPoolExecutor(max_workers=num_workers) as executor:
        futures = [executor.submit(cpu_bound_task, n) for _ in range(num_workers)]
        results = [future.result() for future in futures]
    return results

def main():
    n = 10000000
    num_workers = 4
    start_time = time.time()
    results = parallelize_cpu_bound_task(n, num_workers)
    end_time = time.time()
    print(f"Results: {results}")
    print(f"Time taken: {end_time - start_time} seconds")

if __name__ == "__main__":
    main()
```

```python
import concurrent.futures
import time

def cpu_bound_task(n):
    result = 0
    for i in range(n):
        result += i
    return result

def parallelize_cpu_bound_task(n, num_workers):
    with concurrent.futures.ProcessPoolExecutor(max_workers=num_workers) as executor:
        futures = [executor.submit(cpu_bound_task, n) for _ in range(num_workers)]
        results = [future.result() for future in futures]
    return results

def main():
    n = 10000000
    num_workers = 4
    start_time = time.time()
    results = parallelize_cpu_bound_task(n, num_workers)
    end_time = time.time()
    print(f"Results: {results}")
    print(f"Time taken: {end_time - start_time} seconds")

if __name__ == "__main__":
    main()
