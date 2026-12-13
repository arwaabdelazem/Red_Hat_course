digit_map = {
    '0': 'zero',
    '1': 'one',
    '2': 'two',
    '3': 'three',
    '4': 'four',        
    '5': 'five',
    '6': 'six',
    '7': 'seven',
    '8': 'eight',
    '9': 'nine' 
}
num_str = input().strip()
result = [digit_map[ch] for ch in num_str if ch in digit_map]
print(" ".join(result))