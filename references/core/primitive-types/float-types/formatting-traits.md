# Float types: formatting traits

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

## Formatting and error traits

For `f16`:

```rust
impl Debug for f16
impl Display for f16
impl LowerExp for f16
impl UpperExp for f16
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1141).
