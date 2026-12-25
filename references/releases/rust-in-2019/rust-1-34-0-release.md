# Rust 1.34.0 (2019-04-11)

## Language

- [You can now use `#[deprecated = "reason"]`](https://github.com/rust-lang/rust/pull/58166/) as a shorthand for
  `#[deprecated(note = "reason")]`. This was previously allowed by mistake
  but had no effect.
- [You can now accept token streams in `#[attr()]`,`#[attr[]]`, and
  `#[attr{}]` procedural macros.](https://github.com/rust-lang/rust/pull/57367/)
- [You can now write `extern crate self as foo;`](https://github.com/rust-lang/rust/pull/57407/) to import your
  crate's root into the extern prelude.

## Compiler

- [You can now target `riscv64imac-unknown-none-elf` and
  `riscv64gc-unknown-none-elf`.](https://github.com/rust-lang/rust/pull/58406/)
- [You can now enable linker plugin LTO optimisations with
  `-C linker-plugin-lto`.](https://github.com/rust-lang/rust/pull/58057/) This allows rustc to compile your Rust code
  into LLVM bitcode allowing LLVM to perform LTO optimisations across C/C++ FFI
  boundaries.
- [You can now target `powerpc64-unknown-freebsd`.](https://github.com/rust-lang/rust/pull/57809/)

## Libraries

- [The trait bounds have been removed on some of `HashMap<K, V, S>`'s and
  `HashSet<T, S>`'s basic methods.](https://github.com/rust-lang/rust/pull/58370/) Most notably you no longer require
  the `Hash` trait to create an iterator.
- [The `Ord` trait bounds have been removed on some of `BinaryHeap<T>`'s basic
  methods.](https://github.com/rust-lang/rust/pull/58421/) Most notably you no longer require the `Ord` trait to create
  an iterator.
- [The methods `overflowing_neg` and `wrapping_neg` are now `const` functions
  for all numeric types.](https://github.com/rust-lang/rust/pull/58044/)
- [Indexing a `str` is now generic over all types that
  implement `SliceIndex<str>`.](https://github.com/rust-lang/rust/pull/57604/)
- [`str::trim`, `str::trim_matches`, `str::trim_{start, end}`, and
  `str::trim_{start, end}_matches` are now `#[must_use]`](https://github.com/rust-lang/rust/pull/57106/) and will
  produce a warning if their returning type is unused.
- [The methods `checked_pow`, `saturating_pow`, `wrapping_pow`, and
  `overflowing_pow` are now available for all numeric types.](https://github.com/rust-lang/rust/pull/57873/) These are
  equivalent to methods such as `wrapping_add` for the `pow` operation.

## Stabilized APIs

#### std & core

* [`Any::type_id`](../../core/any/any-trait/any-trait-and-type-id.md#type_id)
* [`Error::type_id`](../../core/error/error-trait/error-trait.md)
* [`atomic::AtomicI16`](https://doc.rust-lang.org/std/sync/atomic/struct.AtomicI16.html)
* [`atomic::AtomicI32`](https://doc.rust-lang.org/std/sync/atomic/struct.AtomicI32.html)
* [`atomic::AtomicI64`](https://doc.rust-lang.org/std/sync/atomic/struct.AtomicI64.html)
* [`atomic::AtomicI8`](https://doc.rust-lang.org/std/sync/atomic/struct.AtomicI8.html)
* [`atomic::AtomicU16`](https://doc.rust-lang.org/std/sync/atomic/struct.AtomicU16.html)
* [`atomic::AtomicU32`](https://doc.rust-lang.org/std/sync/atomic/struct.AtomicU32.html)
* [`atomic::AtomicU64`](https://doc.rust-lang.org/std/sync/atomic/struct.AtomicU64.html)
* [`atomic::AtomicU8`](https://doc.rust-lang.org/std/sync/atomic/struct.AtomicU8.html)
* [`convert::Infallible`](https://doc.rust-lang.org/std/convert/enum.Infallible.html)
* [`convert::TryFrom`](../../core/convert/try-from-trait.md)
* [`convert::TryInto`](../../core/convert/try-into-trait.md)
* [`iter::from_fn`](../../core/iter/sources/from-fn-function-and-struct.md)
* [`iter::successors`](../../core/iter/sources/successors-function-and-struct.md)
* [`num::NonZeroI128`](https://doc.rust-lang.org/std/num/struct.NonZeroI128.html)
* [`num::NonZeroI16`](https://doc.rust-lang.org/std/num/struct.NonZeroI16.html)
* [`num::NonZeroI32`](https://doc.rust-lang.org/std/num/struct.NonZeroI32.html)
* [`num::NonZeroI64`](https://doc.rust-lang.org/std/num/struct.NonZeroI64.html)
* [`num::NonZeroI8`](https://doc.rust-lang.org/std/num/struct.NonZeroI8.html)
* [`num::NonZeroIsize`](https://doc.rust-lang.org/std/num/struct.NonZeroIsize.html)
* [`slice::sort_by_cached_key`](../../alloc/slice/sort-by-cached-key.md)
* [`str::escape_debug`](../../core/primitive-types/str-type/escaping/escape-debug.md)
* [`str::escape_default`](../../core/primitive-types/str-type/escaping/escape-default.md)
* [`str::escape_unicode`](../../core/primitive-types/str-type/escaping/escape-unicode.md)
* [`str::split_ascii_whitespace`](../../core/primitive-types/str-type/splitting/split-ascii-whitespace.md)

#### std

* [`Instant::checked_add`](../../std/time/instant-struct/checked-add-checked-sub-and-operators.md#checked_add)
* [`Instant::checked_sub`](../../std/time/instant-struct/checked-add-checked-sub-and-operators.md#checked_sub)
* [`SystemTime::checked_add`](../../std/time/system-time-struct/adding-and-subtracting-a-duration.md#checked_add)
* [`SystemTime::checked_sub`](../../std/time/system-time-struct/adding-and-subtracting-a-duration.md#checked_sub)

## Cargo

- [You can now use alternative registries to crates.io.](https://github.com/rust-lang/cargo/pull/6654/)

## Misc

- [You can now use the `?` operator in your documentation tests without manually
  adding `fn main() -> Result<(), _> {}`.](https://github.com/rust-lang/rust/pull/56470/)

## Compatibility Notes

- [`Command::before_exec` is being replaced by the unsafe method
  `Command::pre_exec`](https://github.com/rust-lang/rust/pull/58059/) and will be deprecated with Rust 1.37.0.
- [Use of `ATOMIC_{BOOL, ISIZE, USIZE}_INIT` is now deprecated](https://github.com/rust-lang/rust/pull/57425/) as you
  can now use `const` functions in `static` variables.

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
