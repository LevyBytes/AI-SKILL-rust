# `Default`: implementing it by hand with the `default` method

## How can I implement `Default`?

Provide an implementation for the `default()` method that returns the value of
your type that should be the default:

```rust
# #![allow(dead_code)]
enum Kind {
    A,
    B,
    C,
}

impl Default for Kind {
    fn default() -> Self { Kind::A }
}
```

## `default`

```rust
fn default() -> Self
```

Required. Stable since 1.0.0; const is nightly-only: `const_default`.

Returns the "default value" for a type.

Default values are often some kind of initial value, identity value, or anything else that
may make sense as a default.

### Examples

Using built-in default values:

```rust
let i: i8 = Default::default();
let (x, y): (Option<String>, f64) = Default::default();
let (a, b, (c, d)): (i32, u32, (bool, bool)) = Default::default();
```

Making your own:

```rust
# #[allow(dead_code)]
enum Kind {
    A,
    B,
    C,
}

impl Default for Kind {
    fn default() -> Self { Kind::A }
}
```

Source: [`default.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/default.rs#L107).
