import json
import random

def get_blocks():
    with open("blockCatalogue.json", "r") as j:
        blocks = json.load(j)
    return blocks

def letter_to_blocks(blocks, letter):
    new_blocks = []
    for block in blocks:
        if "Infested" in block["Name"]:
            continue
        if block["Name"] == "Dragon Egg":
            continue

        if letter in block["Letters"]:
            new_blocks.append(block)
    return new_blocks

def find_best_candidate(letter_blocks, uncovered, covered):
    best_block = None
    best_block_score = -1
    for block in letter_blocks:
        block_score = 0
        letters = block["Letters"]
        for letter in letters:
            if letter in uncovered:
                block_score += 1
        if block_score > best_block_score:
            best_block_score = block_score
            best_block = block
        elif block_score == best_block_score:
            if random.choice([True, False]):
                best_block = block
        # NOTE: This adds some variety to the algorithm, allowing for epochs to be ran, to find the shortest path through iterattion
    best_letters = best_block["Letters"]
    for letter in best_letters:
        if letter in uncovered:
            covered.append(letter)
            uncovered.remove(letter)
    return best_block["Name"]

def rank_letters(blocks, uncovered):
    letter_dict = {}
    for block in blocks:
        letters = block["Letters"]
        for letter in letters:
            if letter in uncovered:
                if letter in letter_dict:
                    letter_dict[letter] += 1
                else:
                    letter_dict[letter] = 1
    letter_dict = {k: v for k, v in sorted(letter_dict.items(), key=lambda item: item[1])}
    return next(iter(letter_dict))

EPOCH_COUNT = 1000

def main_loop():
    shortest_list = ["FILLER" for i in range(1000)]
    blocks = get_blocks()

    for i in range(EPOCH_COUNT):

        covered = []
        uncovered = ["A", "B", "C", "D", "E", "F",
                     "G", "H", "I", "J", "L", "M",
                     "N", "O", "P", "Q", "R", "S",
                     "T", "V", "W", "Y", "Z"]
        # NOTE: K, U and X have no corresponding blocks, so we shall not scan for them

        block_list = []

        while len(uncovered) > 0:
            best_next_letter = rank_letters(blocks, uncovered)

            covered.append(best_next_letter)
            uncovered.remove(best_next_letter)

            letter_blocks = letter_to_blocks(blocks, best_next_letter)

            block_list.append(find_best_candidate(letter_blocks, uncovered, covered))

        if len(block_list) < len(shortest_list):
            shortest_list = block_list.copy()

    for item in shortest_list:
        print(item)

for i in range (10):
    main_loop()

    