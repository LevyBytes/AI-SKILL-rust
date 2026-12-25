# `Literal`: `i8_value`, `i16_value`, `i32_value`, `i64_value` and `i128_value`

## `i8_value`

```rust
pub fn i8_value(&self) -> Result<i8, ConversionErrorKind>
```

`impl Literal`. Nightly-only: `proc_macro_value`.

Returns the unescaped `i8` value if the literal is a `i8` or if it's an "unmarked" integer which doesn't overflow.

## `i16_value`

```rust
pub fn i16_value(&self) -> Result<i16, ConversionErrorKind>
```

`impl Literal`. Nightly-only: `proc_macro_value`.

Returns the unescaped `i16` value if the literal is a `i16` or if it's an "unmarked" integer which doesn't overflow.

## `i32_value`

```rust
pub fn i32_value(&self) -> Result<i32, ConversionErrorKind>
```

`impl Literal`. Nightly-only: `proc_macro_value`.

Returns the unescaped `i32` value if the literal is a `i32` or if it's an "unmarked" integer which doesn't overflow.

## `i64_value`

```rust
pub fn i64_value(&self) -> Result<i64, ConversionErrorKind>
```

`impl Literal`. Nightly-only: `proc_macro_value`.

Returns the unescaped `i64` value if the literal is a `i64` or if it's an "unmarked" integer which doesn't overflow.

## `i128_value`

```rust
pub fn i128_value(&self) -> Result<i128, ConversionErrorKind>
```

`impl Literal`. Nightly-only: `proc_macro_value`.

Returns the unescaped `i128` value if the literal is a `i128` or if it's an "unmarked" integer which doesn't overflow.

Source: [`proc_macro`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/lib.rs#L1765).
