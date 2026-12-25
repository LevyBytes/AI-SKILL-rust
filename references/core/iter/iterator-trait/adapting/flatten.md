# `Iterator`: `flatten`

```rust
fn flatten(self) -> Flatten<Self>
where
    Self: Sized,
    Self::Item: IntoIterator,
```

Provided. Stable since 1.29.0; const is nightly-only: `const_iter`.

Creates an iterator that flattens nested structure.

This is useful when you have an iterator of iterators or an iterator of
things that can be turned into iterators and you want to remove one
level of indirection.

## Examples

Basic usage:

```rust
let data = vec![vec![1, 2, 3, 4], vec![5, 6]];
let flattened: Vec<_> = data.into_iter().flatten().collect();
assert_eq!(flattened, [1, 2, 3, 4, 5, 6]);
```

Mapping and then flattening:

```rust
let words = ["alpha", "beta", "gamma"];

// chars() returns an iterator
let merged: String = words.iter()
                          .map(|s| s.chars())
                          .flatten()
                          .collect();
assert_eq!(merged, "alphabetagamma");
```

You can also rewrite this in terms of [`flat_map()`](flat-map.md), which is preferable
in this case since it conveys intent more clearly:

```rust
let words = ["alpha", "beta", "gamma"];

// chars() returns an iterator
let merged: String = words.iter()
                          .flat_map(|s| s.chars())
                          .collect();
assert_eq!(merged, "alphabetagamma");
```

Flattening works on any `IntoIterator` type, including `Option` and `Result`:

```rust
let options = vec![Some(123), Some(321), None, Some(231)];
let flattened_options: Vec<_> = options.into_iter().flatten().collect();
assert_eq!(flattened_options, [123, 321, 231]);

let results = vec![Ok(123), Ok(321), Err(456), Ok(231)];
let flattened_results: Vec<_> = results.into_iter().flatten().collect();
assert_eq!(flattened_results, [123, 321, 231]);
```

Flattening only removes one level of nesting at a time:

```rust
let d3 = [[[1, 2], [3, 4]], [[5, 6], [7, 8]]];

let d2: Vec<_> = d3.into_iter().flatten().collect();
assert_eq!(d2, [[1, 2], [3, 4], [5, 6], [7, 8]]);

let d1: Vec<_> = d3.into_iter().flatten().flatten().collect();
assert_eq!(d1, [1, 2, 3, 4, 5, 6, 7, 8]);
```

Here we see that `flatten()` does not perform a "deep" flatten.
Instead, only one level of nesting is removed. That is, if you
`flatten()` a three-dimensional array, the result will be
two-dimensional and not one-dimensional. To get a one-dimensional
structure, you have to `flatten()` again.

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L1617).
