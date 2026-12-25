# Traits implemented by `char`

## Conversion traits

```rust
impl From<AsciiChar> for char
impl From<char> for u32
impl From<char> for u64
impl From<char> for u128
impl TryFrom<char> for u8
impl TryFrom<char> for u16
impl TryFrom<char> for usize
impl From<u8> for char
impl FromStr for char
impl TryFrom<u32> for char
impl Pattern for char
```

## Comparison, cloning, hashing and marker traits

```rust
impl UseCloned for char
impl Clone for char
impl PartialEq for char
impl Eq for char
impl PartialOrd for char
impl Ord for char
impl Default for char
impl StructuralPartialEq for char
impl Copy for char
impl ConstParamTy_ for char
impl Hash for char
```

## Formatting and error traits

```rust
impl Debug for char
impl Display for char
```

## Iterator traits

```rust
impl TrustedStep for char
impl Step for char
```

## Other traits

```rust
impl ZeroablePrimitive for char
impl RangePattern for char
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L422).
