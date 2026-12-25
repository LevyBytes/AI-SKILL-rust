# Traits implemented by `std::ascii::Char`

## Conversion traits

```rust
impl From<AsciiChar> for u8
impl From<AsciiChar> for u16
impl From<AsciiChar> for u32
impl From<AsciiChar> for u64
impl From<AsciiChar> for u128
impl From<AsciiChar> for char
```

## Comparison, cloning, hashing and marker traits

```rust
impl Default for Char
impl Clone for AsciiChar
impl Eq for AsciiChar
impl StructuralPartialEq for AsciiChar
impl PartialEq for AsciiChar
impl Ord for AsciiChar
impl PartialOrd for AsciiChar
impl Copy for AsciiChar
impl Hash for AsciiChar
```

## Formatting and error traits

```rust
impl Display for AsciiChar
impl Debug for AsciiChar
```

## Iterator traits

```rust
impl TrustedStep for Char
impl Step for Char
```

Source: [`ascii_char.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ascii/ascii_char.rs#L61).
