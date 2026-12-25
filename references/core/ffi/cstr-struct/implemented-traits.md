# Traits implemented by `CStr`

## Operator traits

```rust
impl Index<RangeFrom<usize>> for CStr
```

## Conversion traits

```rust
impl AsRef<CStr> for CStr
```

## Comparison, cloning, hashing and marker traits

```rust
impl CloneToUninit for CStr
impl StructuralPartialEq for CStr
impl PartialEq for CStr
impl Eq for CStr
impl Hash for CStr
impl Default for &CStr
impl PartialEq<&CStr> for CStr
impl PartialOrd for CStr
impl Ord for CStr
```

## Formatting and error traits

```rust
impl Debug for CStr
```

Source: [`c_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ffi/c_str.rs#L104).
