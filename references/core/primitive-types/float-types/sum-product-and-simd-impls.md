# Float types: `Sum`, `Product` and the traits listed beside them

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

## Formatting and error traits

For `f32` and `f64`:

```rust
impl Debug for f64
impl Display for f64
impl LowerExp for f64
impl UpperExp for f64
```

For `f128`:

```rust
impl Debug for f128
```

## Iterator traits

```rust
impl Sum for f64
impl Product for f64
impl<'a> Sum<&'a f64> for f64
impl<'a> Product<&'a f64> for f64
```

## Other traits

For `f16` and `f32`:

```rust
impl SimdCast for f32
impl SimdElement for f32
```

For `f64`:

```rust
impl VaArgSafe for f64
impl SimdCast for f64
impl SimdElement for f64
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1141).
