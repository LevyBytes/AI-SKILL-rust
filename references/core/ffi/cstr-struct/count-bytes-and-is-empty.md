# `CStr`: `count_bytes` and `is_empty`

## `count_bytes`

```rust
#[must_use]
pub const fn count_bytes(&self) -> usize
```

`impl CStr`. Stable since 1.79.0; const since 1.81.0.

Returns the length of `self`. Like C's `strlen`, this does not include the nul terminator.

> **Note**: This method is currently implemented as a constant-time
> cast, but it is planned to alter its definition in the future to
> perform the length calculation whenever this method is called.

### Examples

```rust
assert_eq!(c"foo".count_bytes(), 3);
assert_eq!(c"".count_bytes(), 0);
```

## `is_empty`

```rust
pub const fn is_empty(&self) -> bool
```

`impl CStr`. Stable since 1.71.0; const since 1.71.0.

Returns `true` if `self.to_bytes()` has a length of 0.

### Examples

```rust
assert!(!c"foo".is_empty());
assert!(c"".is_empty());
```

Source: [`c_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ffi/c_str.rs#L522).
