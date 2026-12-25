# `std::char` module

Module `std::char`, also `core::char`. Stable since 1.0.0.

Utilities for the `char` primitive type.

*[See also the `char` primitive type](../primitive-types/char-type/char-type.md).*

The `char` type represents a single character. More specifically, since
'character' isn't a well-defined concept in Unicode, `char` is a '[Unicode
scalar value](https://www.unicode.org/glossary/#unicode_scalar_value)', which is similar to, but not the same as, a '[Unicode code
point](https://www.unicode.org/glossary/#code_point)'.

This module exists for technical reasons, the primary documentation for
`char` is directly on [the `char` primitive type](../primitive-types/char-type/char-type.md) itself.

This module is the home of the iterator implementations for the iterators
implemented on `char`, as well as some useful constants and conversion
functions that convert various types to `char`.

Source: [`char`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/mod.rs).
