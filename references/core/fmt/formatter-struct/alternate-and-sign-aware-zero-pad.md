# `Formatter`: the `#` and `0` flags with `alternate`, `sign_aware_zero_pad` and deprecated `flags`

## `flags`

```rust
#[must_use]
pub fn flags(&self) -> u32
```

`impl<'a> Formatter<'a>`. Stable since 1.0.0. Deprecated since 1.24.0: use the `sign_plus`, `sign_minus`, `alternate`, or `sign_aware_zero_pad` methods instead.

Returns flags for formatting.

## `alternate`

```rust
#[must_use]
pub fn alternate(&self) -> bool
```

`impl<'a> Formatter<'a>`. Stable since 1.5.0.

Determines if the `#` flag was specified.

### Examples

```rust
use std::fmt;

struct Foo(i32);

impl fmt::Display for Foo {
    fn fmt(&self, formatter: &mut fmt::Formatter<'_>) -> fmt::Result {
        if formatter.alternate() {
            write!(formatter, "Foo({})", self.0)
        } else {
            write!(formatter, "{}", self.0)
        }
    }
}

assert_eq!(format!("{:#}", Foo(23)), "Foo(23)");
assert_eq!(format!("{}", Foo(23)), "23");
```

## `sign_aware_zero_pad`

```rust
#[must_use]
pub fn sign_aware_zero_pad(&self) -> bool
```

`impl<'a> Formatter<'a>`. Stable since 1.5.0.

Determines if the `0` flag was specified.

### Examples

```rust
use std::fmt;

struct Foo(i32);

impl fmt::Display for Foo {
    fn fmt(&self, formatter: &mut fmt::Formatter<'_>) -> fmt::Result {
        assert!(formatter.sign_aware_zero_pad());
        assert_eq!(formatter.width(), Some(4));
        // We ignore the formatter's options.
        write!(formatter, "{}", self.0)
    }
}

assert_eq!(format!("{:04}", Foo(23)), "23");
```

Source: [`fmt`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/mod.rs#L2144).
