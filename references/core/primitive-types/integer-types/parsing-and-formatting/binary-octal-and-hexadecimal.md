# Integer types: `Binary`, `Octal`, `LowerHex` and `UpperHex` formatting

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `Binary`

```rust
impl Binary for i64 {
    fn fmt(&self, f: &mut Formatter<'_>) -> Result;
}
```

Stable since 1.0.0.

For the signed types:

Format signed integers in the two’s-complement form.

For the unsigned types:

Format unsigned integers in the radix.

## `Octal`

```rust
impl Octal for i64 {
    fn fmt(&self, f: &mut Formatter<'_>) -> Result;
}
```

Stable since 1.0.0.

For the signed types:

Format signed integers in the two’s-complement form.

For the unsigned types:

Format unsigned integers in the radix.

## `LowerHex`

```rust
impl LowerHex for i64 {
    fn fmt(&self, f: &mut Formatter<'_>) -> Result;
}
```

Stable since 1.0.0.

For the signed types:

Format signed integers in the two’s-complement form.

For the unsigned types:

Format unsigned integers in the radix.

## `UpperHex`

```rust
impl UpperHex for i64 {
    fn fmt(&self, f: &mut Formatter<'_>) -> Result;
}
```

Stable since 1.0.0.

For the signed types:

Format signed integers in the two’s-complement form.

For the unsigned types:

Format unsigned integers in the radix.

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/num.rs#L73).
