# `std::io::Result` type alias

```rust
pub type Result<T> = Result<T, Error>;
```

`std::io::Result`, also `core::io::Result`. Stable since 1.0.0.

A specialized [`Result`](../result/result-enum/result-enum.md) type for I/O operations.

This type is broadly used across [`std::io`](../../std/io/readers-and-writers.md) for any operation which may
produce an error.

This type alias is generally used to avoid writing out [`io::Error`](error-struct/error-struct.md) directly and
is otherwise a direct mapping to [`Result`](../result/result-enum/result-enum.md).

While usual Rust style is to import types directly, aliases of [`Result`](../result/result-enum/result-enum.md)
often are not, to make it easier to distinguish between them. [`Result`](../result/result-enum/result-enum.md) is
generally assumed to be [`core::result::Result`](../result/result-enum/result-enum.md), and so users of this alias
will generally use `io::Result` instead of shadowing the [prelude](../prelude/core-prelude-and-editions.md)'s import
of [`core::result::Result`](../result/result-enum/result-enum.md).

## Examples

A convenience function that bubbles an `io::Result` to its caller:

```rust
use std::io;

fn get_string() -> io::Result<String> {
    let mut buffer = String::new();

    io::stdin().read_line(&mut buffer)?;

    Ok(buffer)
}
```

Source: [`error.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/error.rs#L72).
