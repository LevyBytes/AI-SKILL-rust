# `str`: deprecated `trim_left` and `trim_right`

## `trim_left`

```rust
#[must_use = "this returns the trimmed string as a new slice, without modifying the original"]
pub fn trim_left(&self) -> &str
```

`impl str`. Stable since 1.0.0. Deprecated since 1.33.0: superseded by `trim_start`.

Returns a string slice with leading whitespace removed.

'Whitespace' is defined according to the terms of the Unicode Derived
Core Property `White_Space`.

### Text directionality

A string is a sequence of bytes. 'Left' in this context means the first
position of that byte string; for a language like Arabic or Hebrew
which are 'right to left' rather than 'left to right', this will be
the _right_ side, not the left.

### Examples

Basic usage:

```rust
let s = " Hello\tworld\t";

assert_eq!("Hello\tworld\t", s.trim_left());
```

Directionality:

```rust
let s = "  English";
assert!(Some('E') == s.trim_left().chars().next());

let s = "  עברית";
assert!(Some('ע') == s.trim_left().chars().next());
```

## `trim_right`

```rust
#[must_use = "this returns the trimmed string as a new slice, without modifying the original"]
pub fn trim_right(&self) -> &str
```

`impl str`. Stable since 1.0.0. Deprecated since 1.33.0: superseded by `trim_end`.

Returns a string slice with trailing whitespace removed.

'Whitespace' is defined according to the terms of the Unicode Derived
Core Property `White_Space`.

### Text directionality

A string is a sequence of bytes. 'Right' in this context means the last
position of that byte string; for a language like Arabic or Hebrew
which are 'right to left' rather than 'left to right', this will be
the _left_ side, not the right.

### Examples

Basic usage:

```rust
let s = " Hello\tworld\t";

assert_eq!(" Hello\tworld", s.trim_right());
```

Directionality:

```rust
let s = "English  ";
assert!(Some('h') == s.trim_right().chars().rev().next());

let s = "עברית  ";
assert!(Some('ת') == s.trim_right().chars().rev().next());
```

Source: [`str`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/mod.rs#L2303).
