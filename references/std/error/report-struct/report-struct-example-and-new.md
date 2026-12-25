# `std::error::Report`: declaration, example and `new`

```rust
pub struct Report<E = Box<dyn Error>> { /* private fields */ }
```

`std::error::Report`.

Nightly-only: `error_reporter`.

An error reporter that prints an error and its sources.

Report also exposes configuration options for formatting the error sources, either entirely on a
single line, or in multi-line format with each source on a new line.

`Report` only requires that the wrapped error implement `Error`. It doesn't require that the
wrapped error be `Send`, `Sync`, or `'static`.

## Examples

The full example is in [report-struct-example-and-new-example.rs](../../../../assets/std/report-struct-example-and-new-example.rs), 42 lines.

This example produces the following output:

```console
Error: SuperError is here!: SuperErrorSideKick is here!
```

## `new`

```rust
pub fn new(error: E) -> Report<E>
```

`impl<E> Report<E> where Report<E>: From<E>`. Nightly-only: `error_reporter`.

Creates a new `Report` from an input error.

Source: [`error.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/error.rs#L221).
