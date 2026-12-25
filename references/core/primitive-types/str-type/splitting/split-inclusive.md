# `str`: `split_inclusive`

```rust
pub fn split_inclusive<P: Pattern>(&self, pat: P) -> SplitInclusive<'_, P>
```

`impl str`. Stable since 1.51.0.

Returns an iterator over substrings of this string slice, separated by
characters matched by a pattern.

Differs from the iterator produced by `split` in that `split_inclusive`
leaves the matched part as the terminator of the substring.

The [pattern](../../../str/pattern/pattern-module.md) can be a `&str`, [`char`](../../char-type/char-type.md), a slice of [`char`](../../char-type/char-type.md)s, or a
function or closure that determines if a character matches.

## Examples

```rust
let v: Vec<&str> = "Mary had a little lamb\nlittle lamb\nlittle lamb."
    .split_inclusive('\n').collect();
assert_eq!(v, ["Mary had a little lamb\n", "little lamb\n", "little lamb."]);
```

If the last element of the string is matched,
that element will be considered the terminator of the preceding substring.
That substring will be the last item returned by the iterator.

```rust
let v: Vec<&str> = "Mary had a little lamb\nlittle lamb\nlittle lamb.\n"
    .split_inclusive('\n').collect();
assert_eq!(v, ["Mary had a little lamb\n", "little lamb\n", "little lamb.\n"]);
```

Source: [`str`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/mod.rs#L1710).
