# Rust 1.6.0 (2016-01-21): Compatibility Notes

* The compiler no longer makes use of the [`RUST_PATH`](https://github.com/rust-lang/rust/pull/30034)
  environment variable when locating crates. This was a pre-cargo
  feature for integrating with the package manager that was
  accidentally never removed.
* [A number of bugs were fixed in the privacy checker](https://github.com/rust-lang/rust/pull/29726) that
  could cause previously-accepted code to break.
* [Modules and unit/tuple structs may not share the same name](https://github.com/rust-lang/rust/issues/21546).
* [Bugs in pattern matching unit structs were fixed](https://github.com/rust-lang/rust/pull/29383). The tuple
  struct pattern syntax (`Foo(..)`) can no longer be used to match
  unit structs. This is a warning now, but will become an error in
  future releases. Patterns that share the same name as a const are
  now an error.
* A bug was fixed that causes [rustc not to apply default type
  parameters](https://github.com/rust-lang/rust/issues/30123) when resolving certain method implementations of
  traits defined in other crates.

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
