# `Location`: `caller`

```rust
#[must_use]
pub const fn caller() -> &'static Location<'static>
```

`impl<'a> Location<'a>`. Stable since 1.46.0; const since 1.79.0.

Returns the source location of the caller of this function. If that function's caller is
annotated then its call location will be returned, and so on up the stack to the first call
within a non-tracked function body.

## Examples

The full example is in [caller-example.rs](../../../../assets/core/caller-example.rs), 68 lines. It is marked `standalone_crate` upstream.

Source: [`location.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/panic/location.rs#L184).
