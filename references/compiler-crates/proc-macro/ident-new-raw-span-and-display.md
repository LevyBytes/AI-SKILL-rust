# `Ident`: `new`, `new_raw`, `span`, `set_span` and printing with `Display`

## `new`

```rust
pub fn new(string: &str, span: Span) -> Ident
```

`impl Ident`. Stable since 1.29.0.

Creates a new `Ident` with the given `string` as well as the specified
`span`.
The `string` argument must be a valid identifier permitted by the
language (including keywords, e.g. `self` or `fn`). Otherwise, the function will panic.

The constructed identifier will be NFC-normalized. See the [Reference](../../language/lexical-structure/identifiers.md) for more info.

Note that `span`, currently in rustc, configures the hygiene information
for this identifier.

As of this time `Span::call_site()` explicitly opts-in to "call-site" hygiene
meaning that identifiers created with this span will be resolved as if they were written
directly at the location of the macro call, and other code at the macro call site will be
able to refer to them as well.

Later spans like `Span::def_site()` will allow to opt-in to "definition-site" hygiene
meaning that identifiers created with this span will be resolved at the location of the
macro definition and other code at the macro call site will not be able to refer to them.

Due to the current importance of hygiene this constructor, unlike other
tokens, requires a `Span` to be specified at construction.

## `new_raw`

```rust
pub fn new_raw(string: &str, span: Span) -> Ident
```

`impl Ident`. Stable since 1.47.0.

Same as `Ident::new`, but creates a raw identifier (`r#ident`).
The `string` argument be a valid identifier permitted by the language
(including keywords, e.g. `fn`). Keywords which are usable in path segments
(e.g. `self`, `super`) are not supported, and will cause a panic.

## `span`

```rust
pub fn span(&self) -> Span
```

`impl Ident`. Stable since 1.29.0.

Returns the span of this `Ident`, encompassing the entire string returned
by [`to_string`](../../alloc/string/to-string-trait.md).

## `set_span`

```rust
pub fn set_span(&mut self, span: Span)
```

`impl Ident`. Stable since 1.29.0.

Configures the span of this `Ident`, possibly changing its hygiene context.

## `Display` for `Ident`

```rust
impl Display for Ident
```

Stable since 1.29.0.

Prints the identifier as a string that should be losslessly convertible back
into the same identifier.

Source: [`proc_macro`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/lib.rs#L1197).
