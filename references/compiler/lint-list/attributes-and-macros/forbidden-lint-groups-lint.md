# `forbidden_lint_groups` lint (warn by default)

The `forbidden_lint_groups` lint detects violations of
`forbid` applied to a lint group. Due to a bug in the compiler,
these used to be overlooked entirely. They now generate a warning.

## Example

```rust
#![forbid(warnings)]
#![warn(bad_style)]

fn main() {}
```

This will produce:

```text
warning: warn(bad_style) incompatible with previous forbid
 --> lint_example.rs:2:9
  |
1 | #![forbid(warnings)]
  |           -------- `forbid` level set here
2 | #![warn(bad_style)]
  |         ^^^^^^^^^ overruled by previous forbid
  |
  = warning: this was previously accepted by the compiler but is being phased out; it will become a hard error in a future release!
  = note: for more information, see issue #81670 <https://github.com/rust-lang/rust/issues/81670>
  = note: `#[warn(forbidden_lint_groups)]` (part of `#[warn(future_incompatible)]`) on by default
```

## Recommended fix

If your crate is using `#![forbid(warnings)]`,
we recommend that you change to `#![deny(warnings)]`.

## Explanation

Due to a compiler bug, applying `forbid` to lint groups
previously had no effect. The bug is now fixed but instead of
enforcing `forbid` we issue this future-compatibility warning
to avoid breaking existing crates.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#forbidden-lint-groups).
