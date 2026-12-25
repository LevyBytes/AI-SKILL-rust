# `Option`: `replace`

```rust
pub const fn replace(&mut self, value: T) -> Option<T>
```

`impl<T> Option<T>`. Stable since 1.31.0; const since 1.83.0.

Replaces the actual value in the option by the value given in parameter,
returning the old value if present,
leaving a [`Some`](option-enum.md) in its place without deinitializing either one.

## Examples

```rust
let mut x = Some(2);
let old = x.replace(5);
assert_eq!(x, Some(5));
assert_eq!(old, Some(2));

let mut x = None;
let old = x.replace(3);
assert_eq!(x, Some(3));
assert_eq!(old, None);
```

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs#L1962).
