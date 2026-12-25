# `u8`: `is_ascii_whitespace`

```rust
#[must_use]
pub const fn is_ascii_whitespace(&self) -> bool
```

`impl u8`. Stable since 1.24.0; const since 1.47.0.

Checks if the value is an ASCII whitespace character:
U+0020 SPACE, U+0009 HORIZONTAL TAB, U+000A LINE FEED,
U+000C FORM FEED, or U+000D CARRIAGE RETURN.

**Warning:** Because the list above excludes U+000B VERTICAL TAB,
`b.is_ascii_whitespace()` is **not** equivalent to `char::from(b).is_whitespace()`.

Rust uses the WhatWG Infra Standard's [definition of ASCII
whitespace](https://infra.spec.whatwg.org/#ascii-whitespace). There are several other definitions in
wide use. For instance, [the POSIX locale](https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap07.html#tag_07_03_01) includes
U+000B VERTICAL TAB as well as all the above characters,
but - from the very same specification - [the default rule for
"field splitting" in the Bourne shell](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html#tag_19_06_05) considers *only*
SPACE, HORIZONTAL TAB, and LINE FEED as whitespace.

[Check what an existing file format counts as whitespace first](../../../ascii-char-enum/is-whitespace.md).

## Examples

```rust
let uppercase_a = b'A';
let uppercase_g = b'G';
let a = b'a';
let g = b'g';
let zero = b'0';
let percent = b'%';
let space = b' ';
let lf = b'\n';
let esc = b'\x1b';

assert!(!uppercase_a.is_ascii_whitespace());
assert!(!uppercase_g.is_ascii_whitespace());
assert!(!a.is_ascii_whitespace());
assert!(!g.is_ascii_whitespace());
assert!(!zero.is_ascii_whitespace());
assert!(!percent.is_ascii_whitespace());
assert!(space.is_ascii_whitespace());
assert!(lf.is_ascii_whitespace());
assert!(!esc.is_ascii_whitespace());
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L1166).
