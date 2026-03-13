#!/usr/bin/python3

import sys
from collections import Counter
import math
from functools import reduce

#taken from Wikipedia
letter_freqs = {
    'A': 0.08167,
    'B': 0.01492,
    'C': 0.02782,
    'D': 0.04253,
    'E': 0.12702,
    'F': 0.02228,
    'G': 0.02015,
    'H': 0.06094,
    'I': 0.06966,
    'J': 0.00153,
    'K': 0.00772,
    'L': 0.04025,
    'M': 0.02406,
    'N': 0.06749,
    'O': 0.07507,
    'P': 0.01929,
    'Q': 0.00095,
    'R': 0.05987,
    'S': 0.06327,
    'T': 0.09056,
    'U': 0.02758,
    'V': 0.00978,
    'W': 0.02361,
    'X': 0.00150,
    'Y': 0.01974,
    'Z': 0.00074
}

alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
	

def pop_var(s):
    """Calculate the population variance of letter frequencies in given string."""
    freqs = Counter(s)
    mean = sum(float(v)/len(s) for v in freqs.values())/len(freqs)  
    return sum((float(freqs[c])/len(s)-mean)**2 for c in freqs)/len(freqs)

def shift_left(arr, n):
    """Shift each letter in an array to the left by 1 letter"""
    return [chr((ord(char)-65-n) % 26 + 65) for char in arr]

def letter_freq(arr):
    """Calculate the letter frequency of a given array"""
    counts = Counter(arr)
    length = len(arr)
    return {ch: round(counts.get(ch, 0) / length, 5) for ch in alphabet}

def compare(arr):
    """
    Compare column frequencies to English frequencies 
    Returns a single score (lower is better)
    """
    return sum(((arr.get(letter, 0) - letter_freqs[letter])**2) / letter_freqs[letter] 
        for letter in letter_freqs if letter_freqs[letter] > 0)


if __name__ == "__main__":
	# Read ciphertext from stdin
	# Ignore line breaks and spaces, convert to all upper case
    cipher = sys.stdin.read().replace("\n", "").replace(" ", "").upper()

	# find the key length using kasiski examination
    occurence_dict = {}
	
    for substr_len in [3,4,5,6]: # assume 3,4,5,6 for substring lengths
        for i in range(len(cipher) - substr_len +1): 
            substring = cipher[i:i+substr_len]
            if substring in occurence_dict:
                occurence_dict[substring].append(i)
            else:
                occurence_dict[substring] = [i]
         
    # find gcd of distance between gaps    
    distance_list = []
    
    for key, positions in occurence_dict.items():
        if len(positions) >= 2:
            #print(f"{key}: {positions}")
            #print(positions)
            for i in range (len(positions)):
                for j in range(i+1, len(positions)):
                    val = positions[j] - positions[i]
                    if val <= 80: # no need to check extreme values
                        distance_list.append(val)
    
    distance_list.sort()
    filtered_distance_list = [x for x in distance_list if distance_list.count(x) > 3]
    #print(filtered_distance_list)
          
    if filtered_distance_list:
        key_length = reduce(math.gcd, filtered_distance_list)
    else:
        exit()
    #print(key_length)

    # split ciphertext into columns based on key length
    group_dict = {}
    for i in range(0, key_length):
         group_dict[i] = []
         for x in range(i, len(cipher), key_length):
             group_dict[i].append(cipher[x])

    key = []
    for group, values in group_dict.items():
        # find the letter frequency of the column
        letter_freq_org = letter_freq(group_dict[group])
        # compare the letter frequency of the column to standard English frequency to establish a baseline
        best_score = float('inf')

        best_shift = 0
        for shift in range(0, len(alphabet)):
            shifted_arr = shift_left(group_dict[group], shift) # shift each letter in array left by 1
            letter_freq_shifted = letter_freq(shifted_arr) # find letter frequency in the shifted array
            score_shifted = compare(letter_freq_shifted) # score the letter frequency

            if score_shifted < best_score: 
                best_score = score_shifted # update best score
                best_shift = shift # set the amount of shifts done

        letter = alphabet[best_shift]
        key.append(letter)

    print(''.join(key))