# Rust 1.6.0 (2016-01-21): Language and Misc

## Language

* The `#![no_std]` attribute causes a crate to not be linked to the
  standard library, but only the [core library](../../core/core-crate.md), as described
  in [RFC 1184](https://github.com/rust-lang/rfcs/blob/master/text/1184-stabilize-no_std.md). The core library defines common types and traits but
  has no platform dependencies whatsoever, and is the basis for Rust
  software in environments that cannot support a full port of the
  standard library, such as operating systems. Most of the core
  library is now stable.

## Misc

* The `unreachable_code` lint [warns when a function call's argument
  diverges](https://github.com/rust-lang/rust/pull/30000).
* The parser indicates [failures that may be caused by
  confusingly-similar Unicode characters](https://github.com/rust-lang/rust/pull/29837)
* Certain macro errors [are reported at definition time](https://github.com/rust-lang/rust/pull/29828), not
  expansion.

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
