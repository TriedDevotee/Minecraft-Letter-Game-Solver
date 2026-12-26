import json

input_file = "blocks.txt"
output_file = "blockCatalogue.json"

def find_letters(block):
    ignored_words = ["of", "the", "a", "an"]

    block_words = block.split()

    found_letters = []

    for word in block_words:
        if not (word in ignored_words) and not (word[0] in found_letters):
            found_letters.append(word[0])

    return found_letters

def check_with_user(msg):
    
    print(msg)

    user_input = input()
    return user_input == ""

blocks = []

with open (input_file) as f:
    for line in f:

        if "[BE only]" in line:
            continue

        name = line.strip()

        print(f"Current block: {name}")

        is_standable = check_with_user(f"Is {name} standable?")
        is_obtainable = check_with_user(f"Is {name} obtainable?")

        if not (is_standable and is_obtainable):
            continue

        blocks.append({
            "Name" : name,
            "Letters" : find_letters(name)
        })

with open (output_file, "w") as j:
    json.dump(blocks, j)

print("All converted :D")