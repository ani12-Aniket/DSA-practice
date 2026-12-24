# DSA Practice

## LeetCode 14: Longest Common Prefix

Find the longest prefix shared by every string in an array. Return an empty
string if there is no common prefix.

### Approach: Horizontal Scanning

Start with the first word as the candidate prefix. For each remaining word,
shorten the candidate from the end until that word starts with it. If the
candidate becomes empty, there is no common prefix.

### Python Concepts

- Classes and objects
- Functions, `for` loops, and `while` loops
- String slicing and `startswith()`
- Conditional statements

### Examples

| Input | Output |
| --- | --- |
| `flower flow flight` | `fl` |
| `ani anirud anand` | `an` |
| `dog racecar car` | `""` |

### Complexity

- **Time:** O(n × m), where *n* is the number of words and *m* is the length
  of the first word.
- **Auxiliary space:** O(1), excluding the input.

### Run

Run [`prifix,py`](./prifix,py) with Python 3 and enter words separated by
spaces when prompted.

## LeetCode 27: Remove Element

Remove every occurrence of a given value from an array in place. Return the
number of elements that remain; the first `k` elements contain the result.

### Approach: In-Place Overwrite

Use one index to scan the array and another to track where the next value
that should be kept belongs. Copy each value that differs from the target
into the next available position, then return the number of kept values.

### Python Concepts

- Functions and `for` loops
- Array indexing and in-place updates
- Conditional statements

### Example

| Input | Output |
| --- | --- |
| `nums = [3, 2, 2, 3]`, `val = 3` | `k = 2`, first `k` values: `[2, 2]` |

### Complexity

- **Time:** O(n), where *n* is the number of elements.
- **Auxiliary space:** O(1).

### Run

Run [`remove element.py`](./remove%20element.py) with Python 3.