# Rust 1.59.0 (2022-02-24): Compatibility Notes

- [Refactor weak symbols in std::sys::unix](https://github.com/rust-lang/rust/pull/90846/)
  This may add new, versioned, symbols when building with a newer glibc, as the
  standard library uses weak linkage rather than dynamically attempting to load
  certain symbols at runtime.
- [Deprecate crate_type and crate_name nested inside `#![cfg_attr]`](https://github.com/rust-lang/rust/pull/83744/)
  This adds a future compatibility lint to supporting the use of cfg_attr
  wrapping either crate_type or crate_name specification within Rust files;
  it is recommended that users migrate to setting the equivalent command line
  flags.
- [Remove effect of `#[no_link]` attribute on name resolution](https://github.com/rust-lang/rust/pull/92034/)
  This may expose new names, leading to conflicts with preexisting names in a
  given namespace and a compilation failure.
- [Cargo will document libraries before binaries.](https://github.com/rust-lang/cargo/pull/10172/)
- [Respect doc=false in dependencies, not just the root crate](https://github.com/rust-lang/cargo/pull/10201/)
- [Weaken guarantee around advancing underlying iterators in zip](https://github.com/rust-lang/rust/pull/83791/)
- [Make split_inclusive() on an empty slice yield an empty output](https://github.com/rust-lang/rust/pull/89825/)
- [Update std::env::temp_dir to use GetTempPath2 on Windows when available.](https://github.com/rust-lang/rust/pull/89999/)
- [unreachable! was updated to match other formatting macro behavior on Rust 2021](https://github.com/rust-lang/rust/pull/92137/)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
