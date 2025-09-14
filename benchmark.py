import timeit
from functools import partial
from string_search_algorithms import boyer_moore_search, kmp_search, rabin_karp_search

def read_file_content(filepath, encoding):
    with open(filepath, 'r', encoding=encoding, errors='ignore') as f:
        return f.read()

# Read text files
text1 = read_file_content('article_1.txt', 'cp1251')
text2 = read_file_content('article_2.txt', 'utf-8')

existing_substring1 = "алгоритми"
non_existing_substring1 = "вигаданий_текст_1"

existing_substring2 = "бази даних"
non_existing_substring2 = "вигаданий_текст_2"

algorithms = {
    "Boyer-Moore": boyer_moore_search,
    "KMP": kmp_search,
    "Rabin-Karp": rabin_karp_search
}

def benchmark_algorithm(algorithm, text, pattern, number=1000):
    setup_code = "pass"
    stmt = f"algorithm(text, pattern)"
    
    timer = timeit.Timer(stmt, setup=setup_code, globals={'algorithm': algorithm, 'text': text, 'pattern': pattern})
    times = timer.repeat(number=number, repeat=3)
    return min(times)

print("Benchmarking Algorithms:")
print("------------------------")

results = {}

print("\nText 1 (стаття 1.txt):")
results['text1'] = {}

print("  Existing Substring: '" + existing_substring1 + "'")
results['text1']['existing'] = {}
for name, algo in algorithms.items():
    time = benchmark_algorithm(algo, text1, existing_substring1)
    results['text1']['existing'][name] = time
    print(f"    {name}: {time:.6f} seconds")

print("  Non-Existing Substring: '" + non_existing_substring1 + "'")
results['text1']['non_existing'] = {}
for name, algo in algorithms.items():
    time = benchmark_algorithm(algo, text1, non_existing_substring1)
    results['text1']['non_existing'][name] = time
    print(f"    {name}: {time:.6f} seconds")

print("\nText 2 (стаття 2.txt):")
results['text2'] = {}

print("  Existing Substring: '" + existing_substring2 + "'")
results['text2']['existing'] = {}
for name, algo in algorithms.items():
    time = benchmark_algorithm(algo, text2, existing_substring2)
    results['text2']['existing'][name] = time
    print(f"    {name}: {time:.6f} seconds")

print("  Non-Existing Substring: '" + non_existing_substring2 + "'")
results['text2']['non_existing'] = {}
for name, algo in algorithms.items():
    time = benchmark_algorithm(algo, text2, non_existing_substring2)
    results['text2']['non_existing'][name] = time
    print(f"    {name}: {time:.6f} seconds")

print("\nSummary:")
fastest_existing_t1 = min(results['text1']['existing'], key=results['text1']['existing'].get)
fastest_non_existing_t1 = min(results['text1']['non_existing'], key=results['text1']['non_existing'].get)
print(f"For Text 1 (existing substring): Fastest is {fastest_existing_t1}")
print(f"For Text 1 (non-existing substring): Fastest is {fastest_non_existing_t1}")

fastest_existing_t2 = min(results['text2']['existing'], key=results['text2']['existing'].get)
fastest_non_existing_t2 = min(results['text2']['non_existing'], key=results['text2']['non_existing'].get)
print(f"For Text 2 (existing substring): Fastest is {fastest_existing_t2}")
print(f"For Text 2 (non-existing substring): Fastest is {fastest_non_existing_t2}")

overall_results = {}
for text_key in results:
    for subtype_key in results[text_key]:
        for algo_name, time_val in results[text_key][subtype_key].items():
            if algo_name not in overall_results:
                overall_results[algo_name] = 0
            overall_results[algo_name] += time_val

overall_fastest_algo = min(overall_results, key=overall_results.get)
print(f"Overall fastest algorithm: {overall_fastest_algo}") 