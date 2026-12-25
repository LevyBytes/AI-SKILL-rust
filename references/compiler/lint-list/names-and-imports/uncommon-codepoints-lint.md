# `uncommon_codepoints` lint (warn by default)

The `uncommon_codepoints` lint detects uncommon Unicode codepoints in
identifiers.

## Example

```rust
# #![allow(unused)]
const µ: f64 = 0.000001;
```

This will produce:

```text
warning: identifier contains a non normalized (NFKC) character: 'µ'
 --> lint_example.rs:3:7
  |
3 | const µ: f64 = 0.000001;
  |       ^
  |
  = note: this character is included in the Not_NFKC Unicode general security profile
  = note: `#[warn(uncommon_codepoints)]` on by default
```

## Explanation

This lint warns about using characters which are not commonly used, and may
cause visual confusion.

This lint is triggered by identifiers that contain a codepoint that is
not part of the set of "Allowed" codepoints as described by [Unicode®
Technical Standard #39 Unicode Security Mechanisms Section 3.1 General
Security Profile for Identifiers](https://www.unicode.org/reports/tr39/#General_Security_Profile).

Note that the set of uncommon codepoints may change over time. Beware
that if you "forbid" this lint that existing code may fail in the
future.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#uncommon-codepoints).
