# `pub_use_of_private_extern_crate` lint (deny by default)

The `pub_use_of_private_extern_crate` lint detects a specific
situation of re-exporting a private `extern crate`.

## Example

```rust,compile_fail
extern crate core;
pub use core as reexported_core;
```

This will produce:

```text
error[E0365]: extern crate `core` is private and cannot be re-exported
 --> lint_example.rs:3:9
  |
3 | pub use core as reexported_core;
  |         ^^^^^^^^^^^^^^^^^^^^^^^
  |
  = warning: this was previously accepted by the compiler but is being phased out; it will become a hard error in a future release!
  = note: for more information, see issue #127909 <https://github.com/rust-lang/rust/issues/127909>
  = note: `#[deny(pub_use_of_private_extern_crate)]` (part of `#[deny(future_incompatible)]`) on by default
help: consider making the `extern crate` item publicly accessible
  |
2 | pub extern crate core;
  | +++
```

## Explanation

A public `use` declaration should not be used to publically re-export a
private `extern crate`. `pub extern crate` should be used instead.

This was historically allowed, but is not the intended behavior
according to the visibility rules. This is a [future-incompatible](../../lints/what-lints-are-and-future-incompatible-lints.md#future-incompatible-lints)
lint to transition this to a hard error in the future. See [issue
#127909](https://github.com/rust-lang/rust/issues/127909) for more details.

Source: [`deny-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/deny-by-default.html#pub-use-of-private-extern-crate).
