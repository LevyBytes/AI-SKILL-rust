# `bool`: `ok_or` and `ok_or_else`

## `ok_or`

```rust
pub fn ok_or<E>(self, err: E) -> Result<(), E>
```

`impl bool`. Stable since 1.98.0; const is nightly-only: `const_bool`.

Returns `Ok(())` if the `bool` is [`true`](../../../std/keywords/true-and-false.md),
or `Err(err)` otherwise.

Arguments passed to `ok_or` are eagerly evaluated; if you are
passing the result of a function call, it is recommended to use
[`ok_or_else`](#ok_or_else), which is lazily evaluated.

### Examples

```rust
assert_eq!(false.ok_or(0), Err(0));
assert_eq!(true.ok_or(0), Ok(()));
```

```rust
let mut a = 0;
let mut function_with_side_effects = || { a += 1; };

assert!(true.ok_or(function_with_side_effects()).is_ok());
assert!(false.ok_or(function_with_side_effects()).is_err());

// `a` is incremented twice because the value passed to `ok_or` is
// evaluated eagerly.
assert_eq!(a, 2);
```

## `ok_or_else`

```rust
pub fn ok_or_else<E, F: FnOnce() -> E>(self, f: F) -> Result<(), E>
```

`impl bool`. Stable since 1.98.0; const is nightly-only: `const_bool`.

Returns `Ok(())` if the `bool` is [`true`](../../../std/keywords/true-and-false.md),
or `Err(f())` otherwise.

### Examples

```rust
assert_eq!(false.ok_or_else(|| 0), Err(0));
assert_eq!(true.ok_or_else(|| 0), Ok(()));
```

```rust
let mut a = 0;

assert!(true.ok_or_else(|| { a += 1; }).is_ok());
assert!(false.ok_or_else(|| { a += 1; }).is_err());

// `a` is incremented once because the closure is evaluated lazily by
// `ok_or_else`.
assert_eq!(a, 1);
```

Source: [`bool.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/bool.rs#L99).
