# Traits implemented by `Assume`

## Operator traits

```rust
impl Add for Assume
impl Sub for Assume
```

## Comparison, cloning, hashing and marker traits

```rust
impl StructuralPartialEq for Assume
impl PartialEq for Assume
impl Eq for Assume
impl Clone for Assume
impl Copy for Assume
impl ConstParamTy_ for Assume
```

## Formatting and error traits

```rust
impl Debug for Assume
```

Source: [`transmutability.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/transmutability.rs#L151).
