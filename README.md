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