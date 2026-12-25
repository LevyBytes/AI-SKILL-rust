# `Option`: `is_some` and `is_none`

## `is_some`

```rust
#[must_use = "if you intended to assert that this has a value, consider `.unwrap()` instead"]
pub const fn is_some(&self) -> bool
```

`impl<T> Option<T>`. Stable since 1.0.0; const since 1.48.0.

Returns `true` if the option is a [`Some`](option-enum.md) value.

### Examples

```rust
let x: Option<u32> = Some(2);
assert_eq!(x.is_some(), true);

let x: Option<u32> = None;
assert_eq!(x.is_some(), false);
```

## `is_none`

```rust
#[must_use = "if you intended to assert that this doesn't have a value, consider wrapping this in an `assert!()` instead"]
pub const fn is_none(&self) -> bool
```

`impl<T> Option<T>`. Stable since 1.0.0; const since 1.48.0.

Returns `true` if the option is a [`None`](option-enum.md) value.

### Examples

```rust
let x: Option<u32> = Some(2);
assert_eq!(x.is_none(), false);

let x: Option<u32> = None;
assert_eq!(x.is_none(), true);
```

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs#L633).
