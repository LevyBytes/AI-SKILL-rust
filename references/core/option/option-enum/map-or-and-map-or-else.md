# `Option`: `map_or` and `map_or_else`

## `map_or`

```rust
#[must_use = "if you don't need the returned value, use `if let` instead"]
pub fn map_or<U, F>(self, default: U, f: F) -> U
where
    F: FnOnce(T) -> U,
```

`impl<T> Option<T>`. Stable since 1.0.0; const is nightly-only: `const_option_ops`.

Returns the provided default result (if none),
or applies a function to the contained value (if any).

Arguments passed to `map_or` are eagerly evaluated; if you are passing
the result of a function call, it is recommended to use [`map_or_else`](#map_or_else),
which is lazily evaluated.

### Examples

```rust
let x = Some("foo");
assert_eq!(x.map_or(42, |v| v.len()), 3);

let x: Option<&str> = None;
assert_eq!(x.map_or(42, |v| v.len()), 42);
```

## `map_or_else`

```rust
pub fn map_or_else<U, D, F>(self, default: D, f: F) -> U
where
    D: FnOnce() -> U,
    F: FnOnce(T) -> U,
```

`impl<T> Option<T>`. Stable since 1.0.0; const is nightly-only: `const_option_ops`.

Computes a default function result (if none), or
applies a different function to the contained value (if any).

### Basic examples

```rust
let k = 21;

let x = Some("foo");
assert_eq!(x.map_or_else(|| 2 * k, |v| v.len()), 3);

let x: Option<&str> = None;
assert_eq!(x.map_or_else(|| 2 * k, |v| v.len()), 42);
```

### Handling a Result-based fallback

A somewhat common occurrence when dealing with optional values
in combination with [`Result<T, E>`](../../result/result-enum/result-enum.md) is the case where one wants to invoke
a fallible fallback if the option is not present.  This example
parses a command line argument (if present), or the contents of a file to
an integer.  However, unlike accessing the command line argument, reading
the file is fallible, so it must be wrapped with `Ok`.

```rust,no_run
# fn main() -> Result<(), Box<dyn std::error::Error>> {
let v: u64 = std::env::args()
   .nth(1)
   .map_or_else(|| std::fs::read_to_string("/etc/someconfig.conf"), Ok)?
   .parse()?;
#   Ok(())
# }
```

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs#L1224).
