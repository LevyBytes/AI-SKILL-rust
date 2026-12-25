# `Literal`: `u8_value`, `u16_value`, `u32_value`, `u64_value` and `u128_value`

## `u8_value`

```rust
pub fn u8_value(&self) -> Result<u8, ConversionErrorKind>
```

`impl Literal`. Nightly-only: `proc_macro_value`.

Returns the unescaped `u8` value if the literal is a `u8` or if it's an "unmarked" integer which doesn't overflow.

## `u16_value`

```rust
pub fn u16_value(&self) -> Result<u16, ConversionErrorKind>
```

`impl Literal`. Nightly-only: `proc_macro_value`.

Returns the unescaped `u16` value if the literal is a `u16` or if it's an "unmarked" integer which doesn't overflow.

## `u32_value`

```rust
pub fn u32_value(&self) -> Result<u32, ConversionErrorKind>
```

`impl Literal`. Nightly-only: `proc_macro_value`.

Returns the unescaped `u32` value if the literal is a `u32` or if it's an "unmarked" integer which doesn't overflow.

## `u64_value`

```rust
pub fn u64_value(&self) -> Result<u64, ConversionErrorKind>
```

`impl Literal`. Nightly-only: `proc_macro_value`.

Returns the unescaped `u64` value if the literal is a `u64` or if it's an "unmarked" integer which doesn't overflow.

## `u128_value`

```rust
pub fn u128_value(&self) -> Result<u128, ConversionErrorKind>
```

`impl Literal`. Nightly-only: `proc_macro_value`.

Returns the unescaped `u128` value if the literal is a `u128` or if it's an "unmarked" integer which doesn't overflow.

Source: [`proc_macro`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/lib.rs#L1765).
