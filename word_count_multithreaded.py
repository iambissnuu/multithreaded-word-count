import threading
import re

# Global list to store results from each thread
thread_results = []

# Function that each thread will run
def word_count(segment_id, lines):
    local_count = {}

    for line in lines:
        # Convert text to lowercase and remove punctuation
        words = re.findall(r'\b\w+\b', line.lower())
        for word in words:
            if word in local_count:
                local_count[word] += 1
            else:
                local_count[word] = 1

    # Store this thread's result
    thread_results.append((segment_id, local_count))

def main():
    # Input values (hardcoded for simplicity)
    filename = "sample.txt"
    num_segments = 4

    # Read file
    with open(filename, "r") as file:
        lines = file.readlines()

    total_lines = len(lines)

    # Prevent creating more segments than lines
    if num_segments > total_lines:
        num_segments = total_lines

    segment_size = total_lines // num_segments

    threads = []

    # Create threads
    for i in range(num_segments):
        start = i * segment_size
        end = total_lines if i == num_segments - 1 else (i + 1) * segment_size
        segment_lines = lines[start:end]

        t = threading.Thread(target=word_count, args=(i, segment_lines))
        threads.append(t)
        t.start()

    # Wait for all threads to finish
    for t in threads:
        t.join()
        
    # Sort results by thread ID for clean output
    thread_results.sort(key=lambda x: x[0])
    
    print("\n=== Intermediate Word Frequencies ===")
    for segment_id, result in thread_results:
        print(f"\n--- Thread {segment_id} ---")
        if not result:
            print("(No words in this segment)")
        else:
            for word, count in result.items():
                print(f"{word}: {count}")
    
    # Combine results
    final_count = {}

    for _, result in thread_results:
        for word, count in result.items():
            if word in final_count:
                final_count[word] += count
            else:
                final_count[word] = count

    print("\n=== Final Consolidated Word Frequency ===")
    for word, count in final_count.items():
        print(f"{word}: {count}")

if __name__ == "__main__":
    main()
