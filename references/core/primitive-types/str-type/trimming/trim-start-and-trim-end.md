# `str`: `trim_start` and `trim_end`

## `trim_start`

```rust
#[must_use = "this returns the trimmed string as a new slice, without modifying the original"]
pub fn trim_start(&self) -> &str
```

`impl str`. Stable since 1.30.0.

Returns a string slice with leading whitespace removed.

'Whitespace' is defined according to the terms of the Unicode Derived
Core Property `White_Space`, which includes newlines.

### Text directionality

A string is a sequence of bytes. `start` in this context means the first
position of that byte string; for a left-to-right language like English or
Russian, this will be left side, and for right-to-left languages like
Arabic or Hebrew, this will be the right side.

### Examples

Basic usage:

```rust
let s = "\n Hello\tworld\t\n";
assert_eq!("Hello\tworld\t\n", s.trim_start());
```

Directionality:

```rust
let s = "  English  ";
assert!(Some('E') == s.trim_start().chars().next());

let s = "  עברית  ";
assert!(Some('ע') == s.trim_start().chars().next());
```

## `trim_end`

```rust
#[must_use = "this returns the trimmed string as a new slice, without modifying the original"]
pub fn trim_end(&self) -> &str
```

`impl str`. Stable since 1.30.0.

Returns a string slice with trailing whitespace removed.

'Whitespace' is defined according to the terms of the Unicode Derived
Core Property `White_Space`, which includes newlines.

### Text directionality

A string is a sequence of bytes. `end` in this context means the last
position of that byte string; for a left-to-right language like English or
Russian, this will be right side, and for right-to-left languages like
Arabic or Hebrew, this will be the left side.

### Examples

Basic usage:

```rust
let s = "\n Hello\tworld\t\n";
assert_eq!("\n Hello\tworld", s.trim_end());
```

Directionality:

```rust
let s = "  English  ";
assert!(Some('h') == s.trim_end().chars().rev().next());

let s = "  עברית  ";
assert!(Some('ת') == s.trim_end().chars().rev().next());
```

Source: [`str`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/mod.rs#L2224).
