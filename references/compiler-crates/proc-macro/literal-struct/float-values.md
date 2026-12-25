# `Literal`: `f16_value`, `f32_value` and `f64_value`

## `f16_value`

```rust
pub fn f16_value(&self) -> Result<f16, ConversionErrorKind>
```

`impl Literal`. Nightly-only: `proc_macro_value`.

Returns the unescaped `f16` value if the literal is a `f16` or if it's an "unmarked" float which doesn't overflow.

## `f32_value`

```rust
pub fn f32_value(&self) -> Result<f32, ConversionErrorKind>
```

`impl Literal`. Nightly-only: `proc_macro_value`.

Returns the unescaped `f32` value if the literal is a `f32` or if it's an "unmarked" float which doesn't overflow.

## `f64_value`

```rust
pub fn f64_value(&self) -> Result<f64, ConversionErrorKind>
```

`impl Literal`. Nightly-only: `proc_macro_value`.

Returns the unescaped `f64` value if the literal is a `f64` or if it's an "unmarked" float which doesn't overflow.

Source: [`proc_macro`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/lib.rs#L1778).
