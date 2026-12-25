# Rust 1.3.0 (2015-09-17): Highlights

## Rust 1.3.0

* ~900 changes, numerous bugfixes

## Highlights

* The [new object lifetime defaults](https://github.com/rust-lang/rfcs/blob/master/text/1156-adjust-default-object-bounds.md) have been [turned
  on](https://github.com/rust-lang/rust/pull/27045) after a cycle of warnings about the change. Now types
  like `&'a Box<Trait>` (or `&'a Rc<Trait>`, etc) will change from
  being interpreted as `&'a Box<Trait+'a>` to `&'a Box<Trait+'static>`.
* [The Rustonomicon](../../unsafe-rust/the-rustonomicon.md) is a new book in the official documentation
  that dives into writing unsafe Rust.
* The [`Duration`](../../core/duration-struct/duration-struct.md) API, [has been stabilized](https://github.com/rust-lang/rust/pull/26818). This basic unit of
  timekeeping is employed by other std APIs, as well as out-of-tree
  time crates.

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
