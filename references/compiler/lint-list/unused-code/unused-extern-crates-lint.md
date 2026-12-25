# `unused_extern_crates` lint (allowed by default)

The `unused_extern_crates` lint guards against `extern crate` items
that are never used.

## Example

```rust,compile_fail
#![deny(unused_extern_crates)]
#![deny(warnings)]
extern crate proc_macro;
```

This will produce:

```text
error: unused extern crate
 --> lint_example.rs:4:1
  |
4 | extern crate proc_macro;
  | ^^^^^^^^^^^^^^^^^^^^^^^^ unused
  |
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![deny(unused_extern_crates)]
  |         ^^^^^^^^^^^^^^^^^^^^
help: remove the unused `extern crate`
  |
4 - extern crate proc_macro;
  |
```

## Explanation

`extern crate` items that are unused have no effect and should be
removed. Note that there are some cases where specifying an `extern crate` is desired for the side effect of ensuring the given crate is
linked, even though it is not otherwise directly referenced. The lint
can be silenced by aliasing the crate to an underscore, such as
`extern crate foo as _`. Also note that it is no longer idiomatic to
use `extern crate` in the [2018 edition](../../../editions/rust-2018/no-more-extern-crate.md#no-more-extern-crate), as extern crates are now
automatically added in scope.

This lint is "allow" by default because it can be noisy, and produce
false-positives. If a dependency is being removed from a project, it
is recommended to remove it from the build configuration (such as
`Cargo.toml`) to ensure stale build entries aren't left behind.

Source: [`allowed-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/allowed-by-default.html#unused-extern-crates).
