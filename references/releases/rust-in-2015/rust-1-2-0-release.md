# Rust 1.2.0 (2015-08-07)

* ~1200 changes, numerous bugfixes

## Highlights

* [Dynamically-sized-type coercions](https://github.com/rust-lang/rfcs/blob/master/text/0982-dst-coercion.md) allow smart pointer types
  like `Rc` to contain types without a fixed size, arrays and trait
  objects, finally enabling use of `Rc<[T]>` and completing the
  implementation of DST.
* [Parallel codegen](https://github.com/rust-lang/rust/pull/26018) is now working again, which can
  substantially speed up large builds in debug mode; It also gets
  another ~33% speedup when bootstrapping on a 4 core machine (using 8
  jobs). It's not enabled by default, but will be "in the near
  future". It can be activated with the `-C codegen-units=N` flag to
  `rustc`.
* This is the first release with [experimental support for linking
  with the MSVC linker and lib C on Windows (instead of using the GNU
  variants via MinGW)](https://github.com/rust-lang/rust/pull/25350). It is yet recommended only for the most
  intrepid Rustaceans.
* Benchmark compilations are showing a 30% improvement in
  bootstrapping over 1.1.

## Breaking Changes

* The [`to_uppercase`](../../core/primitive-types/char-type/letter-case/to-uppercase.md) and [`to_lowercase`](../../core/primitive-types/char-type/letter-case/to-lowercase.md) methods on `char` now do
  unicode case mapping, which is a previously-planned change in
  behavior and considered a bugfix.
* [`mem::align_of`](../../core/mem/align-of-and-align-of-val.md) now specifies [the *minimum alignment* for
  T](https://github.com/rust-lang/rust/pull/25646), which is usually the alignment programs are interested
  in, and the same value reported by clang's
  `alignof`. [`mem::min_align_of`](../../core/mem/min-align-of-and-min-align-of-val.md) is deprecated. This is not known to
  break real code.
* [The `#[packed]` attribute is no longer silently accepted by the
  compiler](https://github.com/rust-lang/rust/pull/25541). This attribute did nothing and code that
  mentioned it likely did not work as intended.
* Associated type defaults are [now behind the
  `associated_type_defaults` feature gate](https://github.com/rust-lang/rust/pull/27382). In 1.1 associated type
  defaults *did not work*, but could be mentioned syntactically. As
  such this breakage has minimal impact.

## Language

* Patterns with `ref mut` now correctly invoke [`DerefMut`](../../core/ops/deref-trait/deref-mut-trait.md) when
  matching against dereferenceable values.

## Libraries

* The [`Extend`](../../core/iter/extend-trait.md) trait, which grows a collection from an iterator, is
  implemented over iterators of references, for `String`, `Vec`,
  `LinkedList`, `VecDeque`, `EnumSet`, `BinaryHeap`, `VecMap`,
  `BTreeSet` and `BTreeMap`. [RFC](https://github.com/rust-lang/rfcs/blob/master/text/0839-embrace-extend-extinguish.md).
* The [`iter::once`](../../core/iter/sources/once-function-and-struct.md) function returns an iterator that yields a single
  element, and [`iter::empty`](../../core/iter/sources/empty-function-and-struct.md) returns an iterator that yields no
  elements.
* The [`matches`](../../core/primitive-types/str-type/searching/matches-and-rmatches.md#matches) and [`rmatches`](../../core/primitive-types/str-type/searching/matches-and-rmatches.md#rmatches) methods on `str` return iterators
  over substring matches.
* [`Cell`](../../core/cell/cell-struct/cell-struct.md) and [`RefCell`](../../core/cell/ref-cell-struct/ref-cell-struct.md) both implement `Eq`.
* A number of methods for wrapping arithmetic are added to the
  integral types, [`wrapping_div`](../../core/primitive-types/integer-types/division/wrapping-div.md#wrapping_div), [`wrapping_rem`](../../core/primitive-types/integer-types/division/wrapping-rem.md#wrapping_rem),
  [`wrapping_neg`](../../core/primitive-types/integer-types/arithmetic/saturating-neg-and-wrapping-neg.md#wrapping_neg), [`wrapping_shl`](../../core/primitive-types/integer-types/shifts/wrapping-shl-and-unbounded-shl.md#wrapping_shl), [`wrapping_shr`](../../core/primitive-types/integer-types/shifts/wrapping-shr.md#wrapping_shr). These are in
  addition to the existing [`wrapping_add`](../../core/primitive-types/integer-types/arithmetic/saturating-add-and-wrapping-add.md#wrapping_add), [`wrapping_sub`](../../core/primitive-types/integer-types/arithmetic/saturating-sub-and-wrapping-sub.md#wrapping_sub), and
  [`wrapping_mul`](../../core/primitive-types/integer-types/arithmetic/saturating-mul-and-wrapping-mul.md#wrapping_mul) methods, and alternatives to the [`Wrapping`](../../core/num/wrapping-struct/wrapping-struct.md)
  type.. It is illegal for the default arithmetic operations in Rust
  to overflow; the desire to wrap must be explicit.
* The `{:#?}` formatting specifier [displays the alternate,
  pretty-printed](https://www.reddit.com/r/rust/comments/3ceaui/psa_produces_prettyprinted_debug_output/) form of the `Debug` formatter. This
  feature was actually introduced prior to 1.0 with little
  fanfare.
* [`fmt::Formatter`](../../core/fmt/formatter-struct/formatter-struct.md) implements [`fmt::Write`](../../core/fmt/write-trait/write-trait.md), a `fmt`-specific trait
  for writing data to formatted strings, similar to [`io::Write`](../../core/io/write-trait/write-trait.md).
* [`fmt::Formatter`](../../core/fmt/formatter-struct/formatter-struct.md) adds 'debug builder' methods, [`debug_struct`](../../core/fmt/formatter-struct/debug-struct.md),
  [`debug_tuple`](../../core/fmt/formatter-struct/debug-tuple.md), [`debug_list`](../../core/fmt/formatter-struct/debug-list.md), [`debug_set`](../../core/fmt/formatter-struct/debug-set.md), [`debug_map`](../../core/fmt/formatter-struct/debug-map.md). These
  are used by code generators to emit implementations of [`Debug`](../../core/fmt/debug-trait/debug-trait.md).
* `str` has new [`to_uppercase`](../../alloc/str/to-uppercase.md) and [`to_lowercase`](../../alloc/str/to-lowercase.md)
  methods that convert case, following Unicode case mapping.
* It is now easier to handle poisoned locks. The [`PoisonError`](../../std/sync/poison/poison-error-struct/poison-error-struct.md)
  type, returned by failing lock operations, exposes `into_inner`,
  `get_ref`, and `get_mut`, which all give access to the inner lock
  guard, and allow the poisoned lock to continue to operate. The
  `is_poisoned` method of [`RwLock`](../../std/sync/poison/rw-lock-struct/rw-lock-struct.md) and [`Mutex`](../../std/sync/poison/mutex-struct/mutex-struct-and-examples.md) can poll for a
  poisoned lock without attempting to take the lock.
* On Unix the [`FromRawFd`](https://doc.rust-lang.org/nightly/std/os/unix/io/trait.FromRawFd.html) trait is implemented for [`Stdio`](../../std/process/stdio-struct/stdio-struct.md), and
  [`AsRawFd`](https://doc.rust-lang.org/nightly/std/os/unix/io/trait.AsRawFd.html) for [`ChildStdin`](../../std/process/child-stdin-struct.md), [`ChildStdout`](../../std/process/child-stdout-struct.md), [`ChildStderr`](../../std/process/child-stderr-struct.md).
  On Windows the `FromRawHandle` trait is implemented for `Stdio`,
  and `AsRawHandle` for `ChildStdin`, `ChildStdout`,
  `ChildStderr`.
* [`io::ErrorKind`](../../core/io/error-kind-enum/error-kind-enum.md) has a new variant, `InvalidData`, which indicates
  malformed input.

## Misc

* `rustc` employs smarter heuristics for guessing at [typos](https://github.com/rust-lang/rust/pull/26087).
* `rustc` emits more efficient code for [no-op conversions between
  unsafe pointers](https://github.com/rust-lang/rust/pull/26336).
* Fat pointers are now [passed in pairs of immediate arguments](https://github.com/rust-lang/rust/pull/26411),
  resulting in faster compile times and smaller code.

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
