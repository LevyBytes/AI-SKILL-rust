# `Formatter`: padding with `pad` and `pad_integral`

## `pad_integral`

```rust
pub fn pad_integral(&mut self, is_nonnegative: bool, prefix: &str, buf: &str) -> Result
```

`impl<'a> Formatter<'a>`. Stable since 1.0.0.

Performs the correct padding for an integer which has already been
emitted into a str. The str should *not* contain the sign for the
integer, that will be added by this method.

### Arguments

* is_nonnegative - whether the original integer was either positive or zero.
* prefix - if the '#' character (Alternate) is provided, this
  is the prefix to put in front of the number.
* buf - the byte array that the number has been formatted into

This function will correctly account for the flags provided as well as
the minimum width. It will not take precision into account.

### Examples

```rust
use std::fmt;

struct Foo { nb: i32 }

impl Foo {
    fn new(nb: i32) -> Foo {
        Foo {
            nb,
        }
    }
}

impl fmt::Display for Foo {
    fn fmt(&self, formatter: &mut fmt::Formatter<'_>) -> fmt::Result {
        // We need to remove "-" from the number output.
        let tmp = self.nb.abs().to_string();

        formatter.pad_integral(self.nb >= 0, "Foo ", &tmp)
    }
}

assert_eq!(format!("{}", Foo::new(2)), "2");
assert_eq!(format!("{}", Foo::new(-1)), "-1");
assert_eq!(format!("{}", Foo::new(0)), "0");
assert_eq!(format!("{:#}", Foo::new(-1)), "-Foo 1");
assert_eq!(format!("{:0>#8}", Foo::new(-1)), "00-Foo 1");
```

## `pad`

```rust
pub fn pad(&mut self, s: &str) -> Result
```

`impl<'a> Formatter<'a>`. Stable since 1.0.0.

Takes a string slice and emits it to the internal buffer after applying
the relevant formatting flags specified.

The flags recognized for generic strings are:

* width - the minimum width of what to emit
* fill/align - what to emit and where to emit it if the string
               provided needs to be padded
* precision - the maximum length to emit, the string is truncated if it
              is longer than this length

Notably this function ignores the `flag` parameters.

### Examples

```rust
use std::fmt;

struct Foo;

impl fmt::Display for Foo {
    fn fmt(&self, formatter: &mut fmt::Formatter<'_>) -> fmt::Result {
        formatter.pad("Foo")
    }
}

assert_eq!(format!("{Foo:<4}"), "Foo ");
assert_eq!(format!("{Foo:0>4}"), "0Foo");
```

Source: [`fmt`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/mod.rs#L1826).
