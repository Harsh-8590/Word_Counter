# Word Counter

A Python program that finds the most frequently used words in a paragraph.

## Features

- Converts text to lowercase so "Apple" and "apple" count as one word
- Removes punctuation
- Ignores common stop words (the, is, a, and, ...)
- Counts words using a dictionary
- Shows the top 5 most repeated words
- Handles empty input

## Concepts Practiced

- Strings: `lower()`, `translate()`, `split()`
- Dictionaries and sets
- Loops and conditions
- Functions and `return`
- List comprehension
- `sorted()` with `lambda`
- `collections.Counter`
- `if __name__ == "__main__"`

## Requirements

- Python 3.8 or higher
- No external libraries needed

## How to Run

```
git clone https://github.com/Harsh-8590/Word_Counter.git
cd Word_Counter
python main.py
```

## Example

Input:

```
Enter a paragraph: Apple, ball and apple! The cat chased the ball. Apple is red.
```

Output:

```
Top 5 Most Repeated Words:
apple : 3
ball : 2
cat : 1
chased : 1
red : 1
```

## Project Structure

```
Word_Counter/
├── main.py
└── README.md
```

## Future Improvements

- Let the user choose how many top words to show
- Ignore words shorter than 3 letters
- Read text from a `.txt` file

## Author

Harsh Kuhikar
