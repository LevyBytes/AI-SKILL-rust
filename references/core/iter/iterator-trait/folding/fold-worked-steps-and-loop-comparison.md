# `Iterator::fold`: step by step and compared with a `for` loop

## Examples

Basic usage:

```rust
let a = [1, 2, 3];

// the sum of all of the elements of the array
let sum = a.iter().fold(0, |acc, x| acc + x);

assert_eq!(sum, 6);
```

Let's walk through each step of the iteration here:

| element | acc | x | result |
|---------|-----|---|--------|
|         | 0   |   |        |
| 1       | 0   | 1 | 1      |
| 2       | 1   | 2 | 3      |
| 3       | 3   | 3 | 6      |

And so, our final result, `6`.

This example demonstrates the left-associative nature of `fold()`:
it builds a string, starting with an initial value
and continuing with each element from the front until the back:

```rust
let numbers = [1, 2, 3, 4, 5];

let zero = "0".to_string();

let result = numbers.iter().fold(zero, |acc, &x| {
    format!("({acc} + {x})")
});

assert_eq!(result, "(((((0 + 1) + 2) + 3) + 4) + 5)");
```

It's common for people who haven't used iterators a lot to
use a `for` loop with a list of things to build up a result. Those
can be turned into `fold()`s:

```rust
let numbers = [1, 2, 3, 4, 5];

let mut result = 0;

// for loop:
for i in &numbers {
    result = result + i;
}

// fold:
let result2 = numbers.iter().fold(0, |acc, &x| acc + x);

// they're the same
assert_eq!(result, result2);
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L2660).
