# `PartialOrd`: why `a <= a` can be false

## Strict and non-strict partial orders

The `<` and `>` operators behave according to a *strict* partial order. However, `<=` and `>=`
do **not** behave according to a *non-strict* partial order. That is because mathematically, a
non-strict partial order would require reflexivity, i.e. `a <= a` would need to be true for
every `a`. This isn't always the case for types that implement `PartialOrd`, for example:

```rust
let a = f64::NAN;
assert_eq!(a <= a, false);
```

Source: [`cmp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cmp.rs#L1458).
