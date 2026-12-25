# `Result`: `inspect` and `inspect_err`

## `inspect`

```rust
pub fn inspect<F>(self, f: F) -> Self
where
    F: FnOnce(&T),
```

`impl<T, E> Result<T, E>`. Stable since 1.76.0; const is nightly-only: `const_result_trait_fn`.

Calls a function with a reference to the contained value if [`Ok`](result-enum.md).

Returns the original result.

### Examples

```rust
let x: u8 = "4"
    .parse::<u8>()
    .inspect(|x| println!("original: {x}"))
    .map(|x| x.pow(3))
    .expect("literal `4` should parse as a `u8`");
```

## `inspect_err`

```rust
pub fn inspect_err<F>(self, f: F) -> Self
where
    F: FnOnce(&E),
```

`impl<T, E> Result<T, E>`. Stable since 1.76.0; const is nightly-only: `const_result_trait_fn`.

Calls a function with a reference to the contained value if [`Err`](result-enum.md).

Returns the original result.

### Examples

```rust
use std::{fs, io};

fn read() -> io::Result<String> {
    fs::read_to_string("address.txt")
        .inspect_err(|e| eprintln!("failed to read file: {e}"))
}
```

Source: [`result.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/result.rs#L987).
