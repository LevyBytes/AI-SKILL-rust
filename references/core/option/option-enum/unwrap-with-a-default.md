# `Option`: `unwrap_or`, `unwrap_or_else` and `unwrap_or_default`

## `unwrap_or`

```rust
pub fn unwrap_or(self, default: T) -> T
```

`impl<T> Option<T>`. Stable since 1.0.0; const is nightly-only: `const_option_ops`.

Returns the contained [`Some`](option-enum.md) value or a provided default.

Arguments passed to `unwrap_or` are eagerly evaluated; if you are passing
the result of a function call, it is recommended to use [`unwrap_or_else`](#unwrap_or_else),
which is lazily evaluated.

### Examples

```rust
assert_eq!(Some("car").unwrap_or("bike"), "car");
assert_eq!(None.unwrap_or("bike"), "bike");
```

## `unwrap_or_else`

```rust
pub fn unwrap_or_else<F>(self, f: F) -> T
where
    F: FnOnce() -> T,
```

`impl<T> Option<T>`. Stable since 1.0.0; const is nightly-only: `const_option_ops`.

Returns the contained [`Some`](option-enum.md) value or computes it from a closure.

### Examples

```rust
let k = 10;
assert_eq!(Some(4).unwrap_or_else(|| 2 * k), 4);
assert_eq!(None.unwrap_or_else(|| 2 * k), 20);
```

## `unwrap_or_default`

```rust
pub fn unwrap_or_default(self) -> T
where
    T: Default,
```

`impl<T> Option<T>`. Stable since 1.0.0; const is nightly-only: `const_option_ops`.

Returns the contained [`Some`](option-enum.md) value or a default.

Consumes the `self` argument then, if [`Some`](option-enum.md), returns the contained
value, otherwise if [`None`](option-enum.md), returns the [default value](../../default-trait/implementing-default.md#default) for that
type.

### Examples

```rust
let x: Option<u32> = None;
let y: Option<u32> = Some(12);

assert_eq!(x.unwrap_or_default(), 0);
assert_eq!(y.unwrap_or_default(), 12);
```

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs#L1038).
