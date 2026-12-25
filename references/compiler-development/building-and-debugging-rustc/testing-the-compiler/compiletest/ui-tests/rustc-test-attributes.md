# `rustc_*` TEST attributes in UI tests

The compiler defines several perma-unstable `#[rustc_*]` attributes gated behind
the internal feature `rustc_attrs` that dump extra compiler-internal information.
See the corresponding subsection in [compiler debugging](../../../debugging-the-compiler/rustc-dump-attributes.md) for more details.

They can be used in tests to more precisely, legibly, and easily test internal
compiler state in cases where it would otherwise be very hard to do the same
with "user-facing" Rust alone.
Indeed, one could say that this slightly abuses
the term "UI" (*user* interface) and turns such UI tests from black-box tests into white-box ones.
Use them carefully and sparingly.

Source: [`ui`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/ui.md#rustc_-test-attributes).
