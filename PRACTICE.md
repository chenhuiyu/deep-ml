# Practice guide

[Back to the problem log](README.md) · [Interactive catalog](https://chenhuiyu.github.io/deep-ml/)

![Practice path](docs/workflow-overview.svg)

| Exercise | Try this before reading the solution |
| --- | --- |
| [Vector operations](math/0007-vector-operations) | Predict whether the result is a scalar or a vector. |
| [Matrix–vector product](problems/0001-matrix-vector-dot-product) | Multiply a 2 × 3 matrix by a length-3 vector. How many outputs do you need? |
| [Stretch](intuition/how-much-stretch-how-much-does-it-stretch) | Test a unit vector and then reverse its direction. |
| [Merge the most common pair](intuition/merge-common-pair-merge-the-most-common-pair) | For four identical tokens, there are three adjacent pairs but only two disjoint merges. Try a tie between two pairs next. |

## Three tiny tests for a pair merger

| Input | Expected output | Bug exposed |
| --- | --- | --- |
| `["a"]` | `["a"]` | Calling max on an empty counter |
| `["a","a","a"]` | `["aa","a"]` | Reusing the middle symbol |
| `["b","a","b"]` | `["ba","b"]` | Breaking a tie by alphabetical order |

Track the last **accepted** end index for each pair separately. During the rewrite, a match consumes two symbols and a miss consumes one. A merged symbol is a string, so concatenate the two tokens instead of appending a slice.

## Check your implementation

Work through `["a", "a", "a", "b", "a", "b"]` from left to right. The pair `aa` has one usable match and `ab` has two. The expected output is `["a", "a", "ab", "ab"]`. Verify that your code advances by two positions only when it merges a pair.

The [machine-readable progress file](progress.json) tracks completed exercises. The [catalog](docs/catalog.json) drives the published portfolio.
