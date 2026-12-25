# Rust 1.16.0 (2017-03-16): Compatibility Notes

* [Uninhabitable enums (those without any variants) no longer permit wildcard
  match patterns](https://github.com/rust-lang/rust/pull/38069)
* In this release, references to uninhabited types can not be
  pattern-matched. This was accidentally allowed in 1.15.
* [The compiler's `dead_code` lint now accounts for type aliases](https://github.com/rust-lang/rust/pull/38051).
* [Ctrl-Z returns from `Stdin.read()` when reading from the console on
  Windows](https://github.com/rust-lang/rust/pull/38274)
* [Clean up semantics of `self` in an import list](https://github.com/rust-lang/rust/pull/38313)
* Reimplemented lifetime elision. This change was almost entirely compatible
  with existing code, but it did close a number of small bugs and loopholes,
  as well as being more accepting in some other [cases](https://github.com/rust-lang/rust/issues/41105).

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
