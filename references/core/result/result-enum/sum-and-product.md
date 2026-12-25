# `Result`: `Sum` and `Product` implementations

## `Sum<Result<U, E>>` for `Result<T, E>`

```rust
impl<T, U, E> Sum<Result<U, E>> for Result<T, E> where T: Sum<U> {
    fn sum<I>(iter: I) -> Result<T, E>
    where
        I: Iterator<Item = Result<U, E>>,;
}
```

Stable since 1.16.0.

Takes each element in the [`Iterator`](../../iter/iterator-trait/iterator-trait-and-item.md): if it is an [`Err`](result-enum.md), no further
elements are taken, and the [`Err`](result-enum.md) is returned. Should no [`Err`](result-enum.md)
occur, the sum of all elements is returned.

### Examples

This sums up every integer in a vector, rejecting the sum if a negative
element is encountered:

```rust
let f = |&x: &i32| if x < 0 { Err("Negative element found") } else { Ok(x) };
let v = vec![1, 2];
let res: Result<i32, _> = v.iter().map(f).sum();
assert_eq!(res, Ok(3));
let v = vec![1, -2];
let res: Result<i32, _> = v.iter().map(f).sum();
assert_eq!(res, Err("Negative element found"));
```

## `Product<Result<U, E>>` for `Result<T, E>`

```rust
impl<T, U, E> Product<Result<U, E>> for Result<T, E> where T: Product<U> {
    fn product<I>(iter: I) -> Result<T, E>
    where
        I: Iterator<Item = Result<U, E>>,;
}
```

Stable since 1.16.0.

Takes each element in the [`Iterator`](../../iter/iterator-trait/iterator-trait-and-item.md): if it is an [`Err`](result-enum.md), no further
elements are taken, and the [`Err`](result-enum.md) is returned. Should no [`Err`](result-enum.md)
occur, the product of all elements is returned.

### Examples

This multiplies each number in a vector of strings,
if a string could not be parsed the operation returns `Err`:

```rust
let nums = vec!["5", "10", "1", "2"];
let total: Result<usize, _> = nums.iter().map(|w| w.parse::<usize>()).product();
assert_eq!(total, Ok(100));
let nums = vec!["5", "10", "one", "2"];
let total: Result<usize, _> = nums.iter().map(|w| w.parse::<usize>()).product();
assert!(total.is_err());
```

Source: [`accum.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/accum.rs#L211).
