# `bool`: `toggle`

```rust
pub const fn toggle(&mut self)
```

`impl bool`. Stable since 1.100.0; const since 1.100.0.

Toggles `self` in-place.

- If `self` is [`true`](../../../std/keywords/true-and-false.md), sets `self` to [`false`](../../../std/keywords/true-and-false.md).
- If `self` is [`false`](../../../std/keywords/true-and-false.md), sets `self` to [`true`](../../../std/keywords/true-and-false.md).

Equivalent to `value = !value`.

## Examples

```rust
let mut boolean = false;

boolean.toggle();
assert_eq!(boolean, true);

boolean.toggle();
assert_eq!(boolean, false);
```

Source: [`bool.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/bool.rs#L157).
