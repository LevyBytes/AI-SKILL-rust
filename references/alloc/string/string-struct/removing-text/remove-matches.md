# `String`: `remove_matches`

```rust
pub fn remove_matches<P: Pattern>(&mut self, pat: P)
```

`impl String`. Nightly-only: `string_remove_matches`.

Remove all matches of pattern `pat` in the `String`.

## Examples

```rust
#![feature(string_remove_matches)]
let mut s = String::from("Trees are not green, the sky is not blue.");
s.remove_matches("not ");
assert_eq!("Trees are green, the sky is blue.", s);
```

Matches will be detected and removed iteratively, so in cases where
patterns overlap, only the first pattern will be removed:

```rust
#![feature(string_remove_matches)]
let mut s = String::from("banana");
s.remove_matches("ana");
assert_eq!("bna", s);
```

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L1608).
