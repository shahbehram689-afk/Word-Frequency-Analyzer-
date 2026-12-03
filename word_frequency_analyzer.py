# --- STEP 1: Get the Text ---
text = """Artificial intelligence is changing the world. Artificial intelligence
learns from data, and data helps intelligence grow. The world of data is
growing fast, and the future of the world depends on intelligence."""

choice = input("Do you want to type your own text? (yes/no): ")
if choice.lower() == "yes":
    text = input("Type your text here: ")

print("\n--- Text to analyze ---")
print(text)

# --- STEP 2: Function to clean the text ---
def clean_text(text_to_clean):
    cleaned = text_to_clean.lower()
    punctuation = ".,!?;:\"()-"
    for symbol in punctuation:
        cleaned = cleaned.replace(symbol, "")
    return cleaned.split()

words = clean_text(text)

# --- STEP 3: Show basic statistics ---
def get_stats(word_list):
    total = len(word_list)
    unique = len(set(word_list))
    return total, unique

total_words, unique_words = get_stats(words)
print(f"\nTotal words  : {total_words}")
print(f"Unique words : {unique_words}")

# --- STEP 4: Remove common words (stop words) ---
remove_common = True
stop_words = {"the", "a", "an", "and", "of", "is", "in", "to", "from", "on"}

if remove_common:
    words = [word for word in words if word not in stop_words]

# --- STEP 5: Count the words ---
def count_words(word_list):
    counts = {}
    for word in word_list:
        if word in counts:
            counts[word] = counts[word] + 1
        else:
            counts[word] = 1
    return counts

word_count = count_words(words)

# --- STEP 6: Sort the words ---
word_list_2d = []
for word in word_count:
    word_list_2d.append([word, word_count[word]])

n = len(word_list_2d)
for i in range(n):
    for j in range(n - i - 1):
        if word_list_2d[j][1] < word_list_2d[j + 1][1]:
            temp = word_list_2d[j]
            word_list_2d[j] = word_list_2d[j + 1]
            word_list_2d[j + 1] = temp

# --- STEP 7: Show the results ---
top_n = 10
if top_n > len(word_list_2d):
    top_n = len(word_list_2d)

print("\nRank  Word             Count")
print("-" * 40)
for i in range(top_n):
    word = word_list_2d[i][0]
    count = word_list_2d[i][1]
    label = "time" if count == 1 else "times"
    bar = "*" * count
    print(f"{i + 1:<6}{word:<17}{count} {label:<6} {bar}")

# --- STEP 8: Save results to file ---
try:
    with open("results.txt", "w") as file:
        for item in word_list_2d:
            file.write(f"{item[0]}: {item[1]}\n")
    print("\nResults saved successfully to results.txt.")
except Exception as e:
    print(f"\nSomething went wrong with the file: {e}")

# --- STEP 9: Search for a word ---
search = input("\nEnter a word to search: ").lower()
try:
    print(f"'{search}' appears {word_count[search]} time(s).")
except KeyError:
    print(f"'{search}' was not found in the text.")
