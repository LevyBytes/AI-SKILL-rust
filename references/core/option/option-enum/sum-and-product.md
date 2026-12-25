# `Option`: `Sum` and `Product` implementations

## `Sum<Option<U>>` for `Option<T>`

```rust
impl<T, U> Sum<Option<U>> for Option<T> where T: Sum<U> {
    fn sum<I>(iter: I) -> Option<T>
    where
        I: Iterator<Item = Option<U>>,;
}
```

Stable since 1.37.0.

Takes each element in the [`Iterator`](../../iter/iterator-trait/iterator-trait-and-item.md): if it is a [`None`](option-enum.md), no further
elements are taken, and the [`None`](option-enum.md) is returned. Should no [`None`](option-enum.md)
occur, the sum of all elements is returned.

### Examples

This sums up the position of the character 'a' in a vector of strings,
if a word did not have the character 'a' the operation returns `None`:

```rust
let words = vec!["have", "a", "great", "day"];
let total: Option<usize> = words.iter().map(|w| w.find('a')).sum();
assert_eq!(total, Some(5));
let words = vec!["have", "a", "good", "day"];
let total: Option<usize> = words.iter().map(|w| w.find('a')).sum();
assert_eq!(total, None);
```

## `Product<Option<U>>` for `Option<T>`

```rust
impl<T, U> Product<Option<U>> for Option<T> where T: Product<U> {
    fn product<I>(iter: I) -> Option<T>
    where
        I: Iterator<Item = Option<U>>,;
}
```

Stable since 1.37.0.

Takes each element in the [`Iterator`](../../iter/iterator-trait/iterator-trait-and-item.md): if it is a [`None`](option-enum.md), no further
elements are taken, and the [`None`](option-enum.md) is returned. Should no [`None`](option-enum.md)
occur, the product of all elements is returned.

### Examples

This multiplies each number in a vector of strings,
if a string could not be parsed the operation returns `None`:

```rust
let nums = vec!["5", "10", "1", "2"];
let total: Option<usize> = nums.iter().map(|w| w.parse::<usize>().ok()).product();
assert_eq!(total, Some(100));
let nums = vec!["5", "10", "one", "2"];
let total: Option<usize> = nums.iter().map(|w| w.parse::<usize>().ok()).product();
assert_eq!(total, None);
```

Source: [`accum.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/accum.rs#L272).
