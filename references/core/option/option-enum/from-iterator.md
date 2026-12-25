# `Option`: collecting with `FromIterator`

```rust
impl<T, V: FromIterator<T>> FromIterator<Option<T>> for Option<V> {
    fn from_iter<I: IntoIterator<Item = Option<T>>>(iter: I) -> Option<V>;
}
```

Stable since 1.0.0.

Takes each element in the [`Iterator`](../../iter/iterator-trait/iterator-trait-and-item.md): if it is [`None`](option-enum.md),
no further elements are taken, and the [`None`](option-enum.md) is
returned. Should no [`None`](option-enum.md) occur, a container of type
`V` containing the values of each [`Option`](option-enum.md) is returned.

## Examples

Here is an example which increments every integer in a vector.
We use the checked variant of `add` that returns `None` when the
calculation would result in an overflow.

```rust
let items = vec![0_u16, 1, 2];

let res: Option<Vec<u16>> = items
    .iter()
    .map(|x| x.checked_add(1))
    .collect();

assert_eq!(res, Some(vec![1, 2, 3]));
```

As you can see, this will return the expected, valid items.

Here is another example that tries to subtract one from another list
of integers, this time checking for underflow:

```rust
let items = vec![2_u16, 1, 0];

let res: Option<Vec<u16>> = items
    .iter()
    .map(|x| x.checked_sub(1))
    .collect();

assert_eq!(res, None);
```

Since the last element is zero, it would underflow. Thus, the resulting
value is `None`.

Here is a variation on the previous example, showing that no
further elements are taken from `iter` after the first `None`.

```rust
let items = vec![3_u16, 2, 1, 10];

let mut shared = 0;

let res: Option<Vec<u16>> = items
    .iter()
    .map(|x| { shared += x; x.checked_sub(2) })
    .collect();

assert_eq!(res, None);
assert_eq!(shared, 6);
```

Since the third element caused an underflow, no further elements were taken,
so the final value of `shared` is 6 (= `3 + 2 + 1`), not 16.

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs#L2796).
