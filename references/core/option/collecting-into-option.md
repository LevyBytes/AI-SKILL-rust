# `Option`: collecting, summing and multiplying iterators of options

## Collecting into `Option`

[`Option`](option-enum/option-enum.md) implements the [`FromIterator`](option-enum/option-enum.md) trait,
which allows an iterator over [`Option`](option-enum/option-enum.md) values to be collected into an
[`Option`](option-enum/option-enum.md) of a collection of each contained value of the original
[`Option`](option-enum/option-enum.md) values, or [`None`](option-enum/option-enum.md) if any of the elements was [`None`](option-enum/option-enum.md).

```rust
let v = [Some(2), Some(4), None, Some(8)];
let res: Option<Vec<_>> = v.into_iter().collect();
assert_eq!(res, None);
let v = [Some(2), Some(4), Some(8)];
let res: Option<Vec<_>> = v.into_iter().collect();
assert_eq!(res, Some(vec![2, 4, 8]));
```

[`Option`](option-enum/option-enum.md) also implements the [`Product`](option-enum/option-enum.md) and
[`Sum`](option-enum/option-enum.md) traits, allowing an iterator over [`Option`](option-enum/option-enum.md) values
to provide the [`product`](../iter/iterator-trait/folding/sum-and-product.md#product) and
[`sum`](../iter/iterator-trait/folding/sum-and-product.md#sum) methods.

```rust
let v = [None, Some(1), Some(2), Some(3)];
let res: Option<i32> = v.into_iter().sum();
assert_eq!(res, None);
let v = [Some(1), Some(2), Some(21)];
let res: Option<i32> = v.into_iter().product();
assert_eq!(res, Some(42));
```

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs).
