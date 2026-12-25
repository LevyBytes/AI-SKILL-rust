# Promoting a target from tier 2 (target) to tier 2 (host)

There are two levels of tier 2 targets:

- Targets that are only cross-compiled (`rustup target add`)
- Targets that [have a native toolchain](../../../compiler/platform-support/tier-policy/tier-two-with-host-tools.md) (`rustup toolchain install`)

For an example of promoting a target from cross-compiled to native,
see [#75914](https://github.com/rust-lang/rust/pull/75914).

Source: [`new-target`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/building/new-target.md#promoting-a-target-from-tier-2-target-to-tier-2-host).
