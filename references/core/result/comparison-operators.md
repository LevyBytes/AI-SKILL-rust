# `Result`: comparison operators

## Comparison operators

If `T` and `E` both implement [`PartialOrd`](../cmp/partial-ord-trait/partial-ord-trait-and-corollaries.md) then [`Result<T, E>`](result-enum/result-enum.md) will
derive its [`PartialOrd`](../cmp/partial-ord-trait/partial-ord-trait-and-corollaries.md) implementation.  With this order, an [`Ok`](result-enum/result-enum.md)
compares as less than any [`Err`](result-enum/result-enum.md), while two [`Ok`](result-enum/result-enum.md) or two [`Err`](result-enum/result-enum.md)
compare as their contained values would in `T` or `E` respectively.  If `T`
and `E` both also implement [`Ord`](../cmp/ord-trait/ord-trait-and-corollaries.md), then so does [`Result<T, E>`](result-enum/result-enum.md).

```rust
assert!(Ok(1) < Err(0));
let x: Result<i32, ()> = Ok(0);
let y = Ok(1);
assert!(x < y);
let x: Result<(), i32> = Err(0);
let y = Err(1);
assert!(x < y);
```

Source: [`result.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/result.rs).
