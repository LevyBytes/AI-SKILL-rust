# `Group`: `new`, `delimiter` and `stream`

## `new`

```rust
pub fn new(delimiter: Delimiter, stream: TokenStream) -> Group
```

`impl Group`. Stable since 1.29.0.

Creates a new `Group` with the given delimiter and token stream.

This constructor will set the span for this group to
`Span::call_site()`. To change the span you can use the `set_span`
method below.

## `delimiter`

```rust
pub fn delimiter(&self) -> Delimiter
```

`impl Group`. Stable since 1.29.0.

Returns the delimiter of this `Group`

## `stream`

```rust
pub fn stream(&self) -> TokenStream
```

`impl Group`. Stable since 1.29.0.

Returns the `TokenStream` of tokens that are delimited in this `Group`.

Note that the returned token stream does not include the delimiter
returned above.

Source: [`proc_macro`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/lib.rs#L952).
