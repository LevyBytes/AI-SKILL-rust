# `[u8]`: `trim_ascii`, `trim_ascii_start` and `trim_ascii_end`

## `trim_ascii_start`

```rust
pub const fn trim_ascii_start(&self) -> &[u8]
```

`impl [u8]`. Stable since 1.80.0; const since 1.80.0.

Returns a byte slice with leading ASCII whitespace bytes removed.

'Whitespace' refers to the definition used by
[`u8::is_ascii_whitespace`](../../integer-types/ascii/is-ascii-whitespace.md). Importantly, this definition excludes
the `\0x0B` byte even though it has the Unicode [`White_Space`](https://www.unicode.org/reports/tr44/#White_Space) property
and is removed by [`str::trim_start`](../../str-type/trimming/trim-start-and-trim-end.md#trim_start).

### Examples

```rust
assert_eq!(b" \t hello world\n".trim_ascii_start(), b"hello world\n");
assert_eq!(b"  ".trim_ascii_start(), b"");
assert_eq!(b"".trim_ascii_start(), b"");
```

## `trim_ascii_end`

```rust
pub const fn trim_ascii_end(&self) -> &[u8]
```

`impl [u8]`. Stable since 1.80.0; const since 1.80.0.

Returns a byte slice with trailing ASCII whitespace bytes removed.

'Whitespace' refers to the definition used by
[`u8::is_ascii_whitespace`](../../integer-types/ascii/is-ascii-whitespace.md). Importantly, this definition excludes
the `\0x0B` byte even though it has the Unicode [`White_Space`](https://www.unicode.org/reports/tr44/#White_Space) property
and is removed by [`str::trim_end`](../../str-type/trimming/trim-start-and-trim-end.md#trim_end).

### Examples

```rust
assert_eq!(b"\r hello world\n ".trim_ascii_end(), b"\r hello world");
assert_eq!(b"  ".trim_ascii_end(), b"");
assert_eq!(b"".trim_ascii_end(), b"");
```

## `trim_ascii`

```rust
pub const fn trim_ascii(&self) -> &[u8]
```

`impl [u8]`. Stable since 1.80.0; const since 1.80.0.

Returns a byte slice with leading and trailing ASCII whitespace bytes
removed.

'Whitespace' refers to the definition used by
[`u8::is_ascii_whitespace`](../../integer-types/ascii/is-ascii-whitespace.md). Importantly, this definition excludes
the `\0x0B` byte even though it has the Unicode [`White_Space`](https://www.unicode.org/reports/tr44/#White_Space) property
and is removed by [`str::trim`](../../str-type/trimming/trim.md).

### Examples

```rust
assert_eq!(b"\r hello world\n ".trim_ascii(), b"hello world");
assert_eq!(b"  ".trim_ascii(), b"");
assert_eq!(b"".trim_ascii(), b"");
```

Source: [`ascii.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/ascii.rs#L253).
