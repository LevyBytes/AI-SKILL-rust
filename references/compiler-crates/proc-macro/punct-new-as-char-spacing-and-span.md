# `Punct`: `new`, `as_char`, `spacing`, `span`, `set_span` and printing with `Display`

## `new`

```rust
pub fn new(ch: char, spacing: Spacing) -> Punct
```

`impl Punct`. Stable since 1.29.0.

Creates a new `Punct` from the given character and spacing.
The `ch` argument must be a valid punctuation character permitted by the language,
otherwise the function will panic.

The returned `Punct` will have the default span of `Span::call_site()`
which can be further configured with the `set_span` method below.

## `as_char`

```rust
pub fn as_char(&self) -> char
```

`impl Punct`. Stable since 1.29.0.

Returns the value of this punctuation character as `char`.

## `spacing`

```rust
pub fn spacing(&self) -> Spacing
```

`impl Punct`. Stable since 1.29.0.

Returns the spacing of this punctuation character, indicating whether it can be potentially
combined into a multi-character operator with the following token (`Joint`), or whether the
operator has definitely ended (`Alone`).

## `span`

```rust
pub fn span(&self) -> Span
```

`impl Punct`. Stable since 1.29.0.

Returns the span for this punctuation character.

## `set_span`

```rust
pub fn set_span(&mut self, span: Span)
```

`impl Punct`. Stable since 1.29.0.

Configure the span for this punctuation character.

## `Display` for `Punct`

```rust
impl Display for Punct
```

Stable since 1.29.0.

Prints the punctuation character as a string that should be losslessly convertible
back into the same character.

Source: [`proc_macro`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/lib.rs#L1091).
