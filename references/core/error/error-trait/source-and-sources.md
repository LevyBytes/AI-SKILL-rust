# `Error`: following the cause chain with `source`, `sources` and the `Source` iterator

## `source`

```rust
fn source(&self) -> Option<&(dyn Error + 'static)>
```

Provided. Stable since 1.30.0.

Returns the lower-level source of this error, if any.

### Examples

The full example is in [source-and-sources-example.rs](../../../../assets/core/source-and-sources-example.rs), 44 lines.

## `sources`

```rust
pub fn sources(&self) -> Source<'_>
```

`impl dyn Error`. Nightly-only: `error_iter`.

Returns an iterator starting with the current error and continuing with
recursively calling [`Error::source`](#source).

If you want to omit the current error and only use its sources,
use `skip(1)`.

### Examples

The full example is in [source-and-sources-example-two.rs](../../../../assets/core/source-and-sources-example-two.rs), 41 lines.

## `Source` struct

```rust
pub struct Source<'a> { /* private fields */ }
```

`core::error::Source`. Nightly-only: `error_iter`.

An iterator over an [`Error`](error-trait.md) and its sources.

If you want to omit the initial error and only process
its sources, use `skip(1)`.

### Trait implementations

```rust
impl<'a> Clone for Source<'a>
impl<'a> Debug for Source<'a>
impl<'a> Iterator for Source<'a>
impl<'a> FusedIterator for Source<'a>
```

Source: [`error.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/error.rs#L111).
