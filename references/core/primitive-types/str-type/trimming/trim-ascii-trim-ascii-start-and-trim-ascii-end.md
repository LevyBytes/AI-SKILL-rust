# `str`: `trim_ascii`, `trim_ascii_start` and `trim_ascii_end`

## `trim_ascii_start`

```rust
#[must_use = "this returns the trimmed string as a new slice, without modifying the original"]
pub const fn trim_ascii_start(&self) -> &str
```

`impl str`. Stable since 1.80.0; const since 1.80.0.

Returns a string slice with leading ASCII whitespace removed.

'Whitespace' refers to the definition used by
[`u8::is_ascii_whitespace`](../../integer-types/ascii/is-ascii-whitespace.md). Importantly, this definition excludes
the U+000B code point even though it has the Unicode [`White_Space`](https://www.unicode.org/reports/tr44/#White_Space) property
and is removed by [`str::trim_start`](trim-start-and-trim-end.md#trim_start).

### Examples

```rust
assert_eq!(" \t \u{3000}hello world\n".trim_ascii_start(), "\u{3000}hello world\n");
assert_eq!("  ".trim_ascii_start(), "");
assert_eq!("".trim_ascii_start(), "");
```

## `trim_ascii_end`

```rust
#[must_use = "this returns the trimmed string as a new slice, without modifying the original"]
pub const fn trim_ascii_end(&self) -> &str
```

`impl str`. Stable since 1.80.0; const since 1.80.0.

Returns a string slice with trailing ASCII whitespace removed.

'Whitespace' refers to the definition used by
[`u8::is_ascii_whitespace`](../../integer-types/ascii/is-ascii-whitespace.md). Importantly, this definition excludes
the U+000B code point even though it has the Unicode [`White_Space`](https://www.unicode.org/reports/tr44/#White_Space) property
and is removed by [`str::trim_end`](trim-start-and-trim-end.md#trim_end).

### Examples

```rust
assert_eq!("\r hello world\u{3000}\n ".trim_ascii_end(), "\r hello world\u{3000}");
assert_eq!("  ".trim_ascii_end(), "");
assert_eq!("".trim_ascii_end(), "");
```

## `trim_ascii`

```rust
#[must_use = "this returns the trimmed string as a new slice, without modifying the original"]
pub const fn trim_ascii(&self) -> &str
```

`impl str`. Stable since 1.80.0; const since 1.80.0.

Returns a string slice with leading and trailing ASCII whitespace
removed.

'Whitespace' refers to the definition used by
[`u8::is_ascii_whitespace`](../../integer-types/ascii/is-ascii-whitespace.md). Importantly, this definition excludes
the U+000B code point even though it has the Unicode [`White_Space`](https://www.unicode.org/reports/tr44/#White_Space) property
and is removed by [`str::trim`](trim.md).

### Examples

```rust
assert_eq!("\r hello world\n ".trim_ascii(), "hello world");
assert_eq!("  ".trim_ascii(), "");
assert_eq!("".trim_ascii(), "");
```

Source: [`str`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/mod.rs#L3052).
