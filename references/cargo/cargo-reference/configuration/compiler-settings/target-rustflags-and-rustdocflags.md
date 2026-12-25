# `target.<tuple>.rustflags`, `target.<cfg>.rustflags` and the `rustdocflags` keys

## `target.<tuple>.rustflags`

* Type: string or array of strings
* Default: none
* Environment: `CARGO_TARGET_<tuple>_RUSTFLAGS`

Passes a set of custom flags to the compiler for this [`<tuple>`](../../../appendix-glossary/target-and-test-targets.md#target).
The value may be an array of strings or a space-separated string.

See [`build.rustflags`](build-rustflags-and-rustdocflags.md#buildrustflags) for more details on the different
ways to specific extra flags.

## `target.<cfg>.rustflags`

This is similar to the [target rustflags](#targettuplerustflags), but
using a [`cfg()` expression](../../../../language/conditional-compilation/configuration-predicates.md). If several `<cfg>` and [`<tuple>`](../../../appendix-glossary/target-and-test-targets.md#target) entries
match the current target, the flags are joined together.

## `target.<tuple>.rustdocflags`

* Type: string or array of strings
* Default: none
* Environment: `CARGO_TARGET_<tuple>_RUSTDOCFLAGS`

Passes a set of custom flags to the compiler for this [`<tuple>`](../../../appendix-glossary/target-and-test-targets.md#target).
The value may be an array of strings or a space-separated string.

See [`build.rustdocflags`](build-rustflags-and-rustdocflags.md#buildrustdocflags) for more details on the different
ways to specific extra flags.

## `target.<cfg>.rustdocflags`

This is similar to the [target rustdocflags](#targettuplerustdocflags), but
using a [`cfg()` expression](../../../../language/conditional-compilation/configuration-predicates.md). If several `<cfg>` and [`<tuple>`](../../../appendix-glossary/target-and-test-targets.md#target) entries
match the current target, the flags are joined together.

Source: [`config`](https://doc.rust-lang.org/1.100.1/cargo/reference/config.html#targettuplerustflags).
