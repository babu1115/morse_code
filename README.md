# Morse Code Decoder

This project implements a Morse code decoder that translates ambiguous Morse code strings (using `.` and `_`) into all possible valid English letter sequences.

## Problem Description
Alice wants to send a message to Bob encrypted in Morse code. However, the Morse code string is ambiguous because it lacks spaces between letter codes. This tool finds every possible valid interpretation of a given sequence of dots and dashes.

**Morse Mapping used:**
- `.` represents a dot
- `_` represents a dash (note: this differs from standard `-`)

## Features
- **Ambiguity Resolution**: Uses backtracking to find *all* valid partitions of the input string.
- **Alphabetical Output**: Results are sorted alphabetically for consistent and easy reading.
- **Standard Input Support**: Designed to work with Unix-style pipes.

## Requirements
- Python 3.x

## File Structure
- `morse_decoder.py`: The main script containing the decoding logic.
- `tests.py`: Unit tests ensuring correctness.
- `input.txt`: Sample input file.
- `README.md`: This documentation.

## Usage

### Command Line
You can pipe a string directly into the script:

```bash
# Windows PowerShell
echo "_.__." | python morse_decoder.py

# Expected Output:
# KN
# KTE
# NG
# ...
# YE
```

Or read from a file:

```bash
# Windows PowerShell
Get-Content input.txt | python morse_decoder.py
```

### Input Format
The input should be a string consisting solely of `.` and `_`.
Example: `_.__.`

### Output Format
The script prints each valid decoding on a new line, sorted alphabetically.

## Testing
This project includes a unit test suite `tests.py` covering example cases and edge cases.

To run the tests:
```bash
python tests.py
```
