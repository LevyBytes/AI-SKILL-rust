# `Option`: `or` and `or_else`

## `or`

```rust
pub fn or(self, optb: Option<T>) -> Option<T>
```

`impl<T> Option<T>`. Stable since 1.0.0; const is nightly-only: `const_option_ops`.

Returns the option if it contains a value, otherwise returns `optb`.

Arguments passed to `or` are eagerly evaluated; if you are passing the
result of a function call, it is recommended to use [`or_else`](#or_else), which is
lazily evaluated.

### Examples

```rust
let x = Some(2);
let y = None;
assert_eq!(x.or(y), Some(2));

let x = None;
let y = Some(100);
assert_eq!(x.or(y), Some(100));

let x = Some(2);
let y = Some(100);
assert_eq!(x.or(y), Some(2));

let x: Option<u32> = None;
let y = None;
assert_eq!(x.or(y), None);
```

## `or_else`

```rust
pub fn or_else<F>(self, f: F) -> Option<T>
where
    F: FnOnce() -> Option<T>,
```

`impl<T> Option<T>`. Stable since 1.0.0; const is nightly-only: `const_option_ops`.

Returns the option if it contains a value, otherwise calls `f` and
returns the result.

### Examples

```rust
fn nobody() -> Option<&'static str> { None }
fn vikings() -> Option<&'static str> { Some("vikings") }

assert_eq!(Some("barbarians").or_else(vikings), Some("barbarians"));
assert_eq!(None.or_else(vikings), Some("vikings"));
assert_eq!(None.or_else(nobody), None);
```

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs#L1619).
