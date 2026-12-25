# `str`: `eq_ignore_ascii_case`

```rust
#[must_use]
pub const fn eq_ignore_ascii_case(&self, other: &str) -> bool
```

`impl str`. Stable since 1.23.0; const since 1.89.0.

Checks that two strings are an ASCII case-insensitive match.

Same as `to_ascii_lowercase(a) == to_ascii_lowercase(b)`,
but without allocating and copying temporaries.

For Unicode-aware case-insensitive matching, consider
[`str::eq_ignore_case_unnormalized`](eq-ignore-case-unnormalized.md).

## Examples

```rust
assert!("Ferris".eq_ignore_ascii_case("FERRIS"));
assert!("Ferrös".eq_ignore_ascii_case("FERRöS"));
assert!(!"Ferrös".eq_ignore_ascii_case("FERRÖS"));
```

Source: [`str`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/mod.rs#L2854).
