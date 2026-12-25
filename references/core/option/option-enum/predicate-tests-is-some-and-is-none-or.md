# `Option`: testing the value with `is_some_and` and `is_none_or`

## `is_some_and`

```rust
#[must_use]
pub fn is_some_and(self, f: impl FnOnce(T) -> bool) -> bool
```

`impl<T> Option<T>`. Stable since 1.70.0; const is nightly-only: `const_option_ops`.

Returns `true` if the option is a [`Some`](option-enum.md) and the value inside of it matches a predicate.

### Examples

```rust
let x: Option<u32> = Some(2);
assert_eq!(x.is_some_and(|x| x > 1), true);

let x: Option<u32> = Some(0);
assert_eq!(x.is_some_and(|x| x > 1), false);

let x: Option<u32> = None;
assert_eq!(x.is_some_and(|x| x > 1), false);

let x: Option<String> = Some("ownership".to_string());
assert_eq!(x.as_ref().is_some_and(|x| x.len() > 1), true);
println!("still alive {:?}", x);
```

## `is_none_or`

```rust
#[must_use]
pub fn is_none_or(self, f: impl FnOnce(T) -> bool) -> bool
```

`impl<T> Option<T>`. Stable since 1.82.0; const is nightly-only: `const_option_ops`.

Returns `true` if the option is a [`None`](option-enum.md) or the value inside of it matches a predicate.

### Examples

```rust
let x: Option<u32> = Some(2);
assert_eq!(x.is_none_or(|x| x > 1), true);

let x: Option<u32> = Some(0);
assert_eq!(x.is_none_or(|x| x > 1), false);

let x: Option<u32> = None;
assert_eq!(x.is_none_or(|x| x > 1), true);

let x: Option<String> = Some("ownership".to_string());
assert_eq!(x.as_ref().is_none_or(|x| x.len() > 1), true);
println!("still alive {:?}", x);
```

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs#L659).
