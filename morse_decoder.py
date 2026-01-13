import sys

# Morse code mapping from the problem statement
MORSE_CODE = {
    'A': '._',
    'B': '_...',
    'C': '_._.',
    'D': '_..',
    'E': '.',
    'F': '.._.',
    'G': '__.',
    'H': '....',
    'I': '..',
    'J': '.___',
    'K': '_._',
    'L': '._..',
    'M': '__',
    'N': '_.',
    'O': '___',
    'P': '.__.',
    'Q': '__._',
    'R': '._.',
    'S': '...',
    'T': '_',
    'U': '.._',
    'V': '..._',
    'W': '.__',
    'X': '_.._',
    'Y': '_.__',
    'Z': '__..'
}

def decode_morse(cipher_text):
    results = []
    n = len(cipher_text)
    
    # Memoization to speed up if needed, though raw backtracking is requested for "all possibilities" 
    # and typically string length isn't huge in these problems. 
    # For printing ALL permutations, simple backtracking is best.
    
    def backtrack(index, current_path):
        if index == n:
            results.append("".join(current_path))
            return
        
        for char, code in MORSE_CODE.items():
            if cipher_text.startswith(code, index):
                current_path.append(char)
                backtrack(index + len(code), current_path)
                current_path.pop()
    
    backtrack(0, [])
    return sorted(results)

def main():
    # Reading from STDIN as per "Example STDIN"
    # It might handle multiple lines or just one. The example shows one line.
    # Let's read all lines and process them.
    input_data = sys.stdin.read().strip()
    
    if not input_data:
        return

    # In case there are multiple lines of input, split structure isn't fully clear 
    # but usually it's one test case per line or just one string. 
    # The example shows just one string. Let's treat the whole input as one string 
    # or handle splitlines if it contains newlines.
    
    lines = input_data.split()
    for line in lines:
        if not line:
            continue
        possibilities = decode_morse(line)
        for p in possibilities:
            print(p)

if __name__ == "__main__":
    main()
