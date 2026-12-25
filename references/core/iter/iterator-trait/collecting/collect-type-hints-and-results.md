# `Iterator::collect`: type hints, strings and collecting into `Result`

## Examples

Basic usage:

```rust
let a = [1, 2, 3];

let doubled: Vec<i32> = a.iter()
                         .map(|x| x * 2)
                         .collect();

assert_eq!(vec![2, 4, 6], doubled);
```

Note that we needed the `: Vec<i32>` on the left-hand side. This is because
we could collect into, for example, a [`VecDeque<T>`](../../../../alloc/collections/vec-deque/vec-deque-struct/vec-deque-struct.md) instead:

```rust
use std::collections::VecDeque;

let a = [1, 2, 3];

let doubled: VecDeque<i32> = a.iter().map(|x| x * 2).collect();

assert_eq!(2, doubled[0]);
assert_eq!(4, doubled[1]);
assert_eq!(6, doubled[2]);
```

Using the 'turbofish' instead of annotating `doubled`:

```rust
let a = [1, 2, 3];

let doubled = a.iter().map(|x| x * 2).collect::<Vec<i32>>();

assert_eq!(vec![2, 4, 6], doubled);
```

Because `collect()` only cares about what you're collecting into, you can
still use a partial type hint, `_`, with the turbofish:

```rust
let a = [1, 2, 3];

let doubled = a.iter().map(|x| x * 2).collect::<Vec<_>>();

assert_eq!(vec![2, 4, 6], doubled);
```

Using `collect()` to make a [`String`](../../../../alloc/string/string-struct/string-struct.md):

```rust
let chars = ['g', 'd', 'k', 'k', 'n'];

let hello: String = chars.into_iter()
    .map(|x| x as u8)
    .map(|x| (x + 1) as char)
    .collect();

assert_eq!("hello", hello);
```

If you have a list of [`Result<T, E>`](../../../result/result-enum/result-enum.md)s, you can use `collect()` to
see if any of them failed:

```rust
let results = [Ok(1), Err("nope"), Ok(3), Err("bad")];

let result: Result<Vec<_>, &str> = results.into_iter().collect();

// gives us the first error
assert_eq!(Err("nope"), result);

let results = [Ok(1), Ok(3)];

let result: Result<Vec<_>, &str> = results.into_iter().collect();

// gives us the list of answers
assert_eq!(Ok(vec![1, 3]), result);
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L2073).
