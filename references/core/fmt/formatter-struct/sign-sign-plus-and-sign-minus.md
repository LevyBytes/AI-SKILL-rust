# `Formatter`: `sign`, `sign_plus` and `sign_minus`

## `sign_plus`

```rust
#[must_use]
pub fn sign_plus(&self) -> bool
```

`impl<'a> Formatter<'a>`. Stable since 1.5.0.

Determines if the `+` flag was specified.

### Examples

```rust
use std::fmt;

struct Foo(i32);

impl fmt::Display for Foo {
    fn fmt(&self, formatter: &mut fmt::Formatter<'_>) -> fmt::Result {
        if formatter.sign_plus() {
            write!(formatter,
                   "Foo({}{})",
                   if self.0 < 0 { '-' } else { '+' },
                   self.0.abs())
        } else {
            write!(formatter, "Foo({})", self.0)
        }
    }
}

assert_eq!(format!("{:+}", Foo(23)), "Foo(+23)");
assert_eq!(format!("{:+}", Foo(-23)), "Foo(-23)");
assert_eq!(format!("{}", Foo(23)), "Foo(23)");
```

## `sign_minus`

```rust
#[must_use]
pub fn sign_minus(&self) -> bool
```

`impl<'a> Formatter<'a>`. Stable since 1.5.0.

Determines if the `-` flag was specified.

### Examples

```rust
use std::fmt;

struct Foo(i32);

impl fmt::Display for Foo {
    fn fmt(&self, formatter: &mut fmt::Formatter<'_>) -> fmt::Result {
        if formatter.sign_minus() {
            // You want a minus sign? Have one!
            write!(formatter, "-Foo({})", self.0)
        } else {
            write!(formatter, "Foo({})", self.0)
        }
    }
}

assert_eq!(format!("{:-}", Foo(23)), "-Foo(23)");
assert_eq!(format!("{}", Foo(23)), "Foo(23)");
```

## `sign`

```rust
pub const fn sign(&self) -> Option<Sign>
```

`impl<'a> Formatter<'a>`. Nightly-only: `formatting_options`.

Returns the sign of this formatter (`+` or `-`).

Source: [`fmt`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/mod.rs#L2315).
