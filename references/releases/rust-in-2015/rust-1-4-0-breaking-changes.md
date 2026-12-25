# Rust 1.4.0 (2015-10-29): Breaking Changes

* [Several changes have been made to fix type soundness and improve
  the behavior of associated types](https://github.com/rust-lang/rust/pull/27641). See [RFC 1214](https://github.com/rust-lang/rfcs/blob/master/text/1214-projections-lifetimes-and-wf.md). Although
  we have mostly introduced these changes as warnings this release, to
  become errors next release, there are still some scenarios that will
  see immediate breakage.
* [The `str::lines` and `BufRead::lines` iterators treat `\r\n` as
  line breaks in addition to `\n`](https://github.com/rust-lang/rust/pull/28034).
* [Loans of `'static` lifetime extend to the end of a function](https://github.com/rust-lang/rust/pull/28321).
* [`str::parse` no longer introduces avoidable rounding error when
  parsing floating point numbers. Together with earlier changes to
  float formatting/output, "round trips" like f.to_string().parse()
  now preserve the value of f exactly. Additionally, leading plus
  signs are now accepted](https://github.com/rust-lang/rust/pull/27307).

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
