# `unnecessary_transmutes` lint (warn by default)

The `unnecessary_transmutes` lint detects transmutations that have safer alternatives.

## Example

```rust
fn bytes_at_home(x: [u8; 4]) -> u32 {
  unsafe { std::mem::transmute(x) }
}
```

This will produce:

```text
warning: unnecessary transmute
 --> lint_example.rs:3:12
  |
3 |   unsafe { std::mem::transmute(x) }
  |            ^^^^^^^^^^^^^^^^^^^^^^
  |
  = help: there's also `from_le_bytes` and `from_be_bytes` if you expect a particular byte order
  = note: `#[warn(unnecessary_transmutes)]` on by default
help: replace this with
  |
3 -   unsafe { std::mem::transmute(x) }
3 +   unsafe { u32::from_ne_bytes(x) }
  |
```

## Explanation

Using an explicit method is preferable over calls to
[`transmute`](../../../core/intrinsics/transmute/transmute-function.md) as
they more clearly communicate the intent, are easier to review, and
are less likely to accidentally result in unsoundness.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#unnecessary-transmutes).
