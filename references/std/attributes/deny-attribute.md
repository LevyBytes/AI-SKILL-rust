# Attribute `deny`

Emits an error, preventing the compilation from finishing, when a lint check has failed.
This is useful for enforcing rules or preventing certain patterns:

```rust,compile_fail
#[deny(unused)]
fn foo() {
    let x = 42; // Emits an error because x is unused.
}
```

`deny` can be overridden by [`allow`](allow-attribute.md), [`warn`](warn-attribute.md), and [`forbid`](forbid-attribute.md):

```rust
#![deny(unused)]

#[allow(unused)] // We override the `deny` for this function.
fn foo() {
    let x = 42; // No lint emitted even though `x` is unused.
}
```

Multiple lints can also be set to `deny` at once:

```rust,compile_fail
#![deny(unused_imports, unused_variables)]
use std::collections::*;

fn main() {
    let mut x = 10;
}
```

The lint checks supported by rustc can be found via `rustc -W help`,
along with their default settings and are documented in [the `rustc` book](../../compiler/lints/lint-groups-and-listing.md).

For more information, see the Reference on [the `deny` attribute](../../language/attributes/diagnostics/lint-levels-allow-expect-warn-deny-forbid.md#lint-check-attributes).

Source: [`attribute_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/attribute_docs.rs#L197).
