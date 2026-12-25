# Rust 1.13.0 (2016-11-10): Compatibility Notes

* [`SipHasher`](../../core/hash/sip-hasher-struct.md) is deprecated. Use [`DefaultHasher`](../../std/collections/hash-map/default-hasher-struct.md).
* [Deny (by default) transmuting from fn item types to pointer-sized
  types](https://github.com/rust-lang/rust/pull/34923). Continuing the long transition to zero-sized fn items,
  per [RFC 401](https://github.com/rust-lang/rfcs/blob/master/text/0401-coercions.md).
* [Fix `#[derive]` for empty tuple structs/variants](https://github.com/rust-lang/rust/pull/35728).
  Part of [RFC 1506](https://github.com/rust-lang/rfcs/pull/1506).
* [Issue deprecation warnings for safe accesses to extern statics](https://github.com/rust-lang/rust/pull/36173)
* [Fix lifetime rules for 'if' conditions](https://github.com/rust-lang/rust/pull/36029).
* [Inherit overflow checks for sum and product](https://github.com/rust-lang/rust/pull/36372).
* [Forbid user-defined macros named "macro_rules"](https://github.com/rust-lang/rust/pull/36730).

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
