# `Option`: `filter`

```rust
pub fn filter<P>(self, predicate: P) -> Self
where
    P: FnOnce(&T) -> bool,
```

`impl<T> Option<T>`. Stable since 1.27.0; const is nightly-only: `const_option_ops`.

Returns [`None`](option-enum.md) if the option is [`None`](option-enum.md), otherwise calls `predicate`
with the wrapped value and returns:

- [`Some(t)`](option-enum.md) if `predicate` returns `true` (where `t` is the wrapped
  value), and
- [`None`](option-enum.md) if `predicate` returns `false`.

This function works similar to [`Iterator::filter()`](../../iter/iterator-trait/adapting/filter.md). You can imagine
the `Option<T>` being an iterator over one or zero elements. `filter()`
lets you decide which elements to keep.

## Examples

```rust
fn is_even(n: &i32) -> bool {
    n % 2 == 0
}

assert_eq!(None.filter(is_even), None);
assert_eq!(Some(3).filter(is_even), None);
assert_eq!(Some(4).filter(is_even), Some(4));
```

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs#L1576).
