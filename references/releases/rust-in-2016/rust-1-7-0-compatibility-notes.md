# Rust 1.7.0 (2016-03-03): Compatibility Notes

* Soundness fixes to the interactions between associated types and
  lifetimes, specified in [RFC 1214](https://github.com/rust-lang/rfcs/blob/master/text/1214-projections-lifetimes-and-wf.md), [now generate errors](https://github.com/rust-lang/rust/pull/30389) for
  code that violates the new rules. This is a significant change that
  is known to break existing code, so it has emitted warnings for the
  new error cases since 1.4 to give crate authors time to adapt. The
  details of what is changing are subtle; read the RFC for more.
* [Several bugs in the compiler's visibility calculations were
  fixed](https://github.com/rust-lang/rust/pull/29973). Since this was found to break significant amounts of
  code, the new errors will be emitted as warnings for several release
  cycles, under the `private_in_public` lint.
* Defaulted type parameters were accidentally accepted in positions
  that were not intended. In this release, [defaulted type parameters
  appearing outside of type definitions will generate a
  warning](https://github.com/rust-lang/rust/pull/30724), which will become an error in future releases.
* [Parsing "." as a float results in an error instead of 0](https://github.com/rust-lang/rust/pull/30681).
  That is, `".".parse::<f32>()` returns `Err`, not `Ok(0.0)`.
* [Borrows of closure parameters may not outlive the closure](https://github.com/rust-lang/rust/pull/30341).

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
