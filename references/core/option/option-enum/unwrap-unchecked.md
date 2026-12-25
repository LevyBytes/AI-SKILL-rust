# `Option`: `unwrap_unchecked`

```rust
pub const unsafe fn unwrap_unchecked(self) -> T
```

`impl<T> Option<T>`. Stable since 1.58.0; const since 1.83.0.

Returns the contained [`Some`](option-enum.md) value, consuming the `self` value,
without checking that the value is not [`None`](option-enum.md).

## Safety

Calling this method on [`None`](option-enum.md) is *[undefined behavior](../../../language/unsafety/behavior-considered-undefined.md)*.

## Examples

```rust
let x = Some("air");
assert_eq!(unsafe { x.unwrap_unchecked() }, "air");
```

```rust,no_run
let x: Option<&str> = None;
assert_eq!(unsafe { x.unwrap_unchecked() }, "air"); // Undefined behavior!
```

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs#L1128).
