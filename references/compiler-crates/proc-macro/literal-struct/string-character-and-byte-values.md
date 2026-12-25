# `Literal`: `str_value`, `character_value`, `byte_character_value`, `byte_str_value` and `cstr_value`

## `byte_character_value`

```rust
pub fn byte_character_value(&self) -> Result<u8, ConversionErrorKind>
```

`impl Literal`. Nightly-only: `proc_macro_value`.

Returns the unescaped character value if the current literal is a byte character literal.

## `character_value`

```rust
pub fn character_value(&self) -> Result<char, ConversionErrorKind>
```

`impl Literal`. Nightly-only: `proc_macro_value`.

Returns the unescaped character value if the current literal is a character literal.

## `str_value`

```rust
pub fn str_value(&self) -> Result<String, ConversionErrorKind>
```

`impl Literal`. Nightly-only: `proc_macro_value`.

Returns the unescaped string value if the current literal is a string or a string literal.

## `cstr_value`

```rust
pub fn cstr_value(&self) -> Result<Vec<u8>, ConversionErrorKind>
```

`impl Literal`. Nightly-only: `proc_macro_value`.

Returns the unescaped string value if the current literal is a c-string or a c-string
literal.

## `byte_str_value`

```rust
pub fn byte_str_value(&self) -> Result<Vec<u8>, ConversionErrorKind>
```

`impl Literal`. Nightly-only: `proc_macro_value`.

Returns the unescaped string value if the current literal is a byte string or a byte string
literal.

Source: [`proc_macro`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/lib.rs#L1647).
