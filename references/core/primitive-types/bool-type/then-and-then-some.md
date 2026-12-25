# `bool`: `then` and `then_some`

## `then_some`

```rust
pub fn then_some<T>(self, t: T) -> Option<T>
```

`impl bool`. Stable since 1.62.0; const is nightly-only: `const_bool`.

Returns `Some(t)` if the `bool` is [`true`](../../../std/keywords/true-and-false.md),
or `None` otherwise.

Arguments passed to `then_some` are eagerly evaluated; if you are
passing the result of a function call, it is recommended to use
[`then`](#then), which is lazily evaluated.

### Examples

```rust
assert_eq!(false.then_some(0), None);
assert_eq!(true.then_some(0), Some(0));
```

```rust
let mut a = 0;
let mut function_with_side_effects = || { a += 1; };

true.then_some(function_with_side_effects());
false.then_some(function_with_side_effects());

// `a` is incremented twice because the value passed to `then_some` is
// evaluated eagerly.
assert_eq!(a, 2);
```

## `then`

```rust
pub fn then<T, F: FnOnce() -> T>(self, f: F) -> Option<T>
```

`impl bool`. Stable since 1.50.0; const is nightly-only: `const_bool`.

Returns `Some(f())` if the `bool` is [`true`](../../../std/keywords/true-and-false.md),
or `None` otherwise.

### Examples

```rust
assert_eq!(false.then(|| 0), None);
assert_eq!(true.then(|| 0), Some(0));
```

```rust
let mut a = 0;

true.then(|| { a += 1; });
false.then(|| { a += 1; });

// `a` is incremented once because the closure is evaluated lazily by
// `then`.
assert_eq!(a, 1);
```

Source: [`bool.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/bool.rs#L36).
