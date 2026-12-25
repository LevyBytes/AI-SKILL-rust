# Rust 1.40.0 (2019-12-19)

## Language

- [You can now use tuple `struct`s and tuple `enum` variant's constructors in
  `const` contexts.](https://github.com/rust-lang/rust/pull/65188/) e.g.

  ```rust
  pub struct Point(i32, i32);

  const ORIGIN: Point = {
      let constructor = Point;

      constructor(0, 0)
  };
  ```

- [You can now mark `struct`s, `enum`s, and `enum` variants with the `#[non_exhaustive]` attribute to
  indicate that there may be variants or fields added in the future.](https://github.com/rust-lang/rust/pull/64639/)
  For example this requires adding a wild-card branch (`_ => {}`) to any match
  statements on a non-exhaustive `enum`. [(RFC 2008)](https://rust-lang.github.io/rfcs/2008-non-exhaustive.html)
- [You can now use function-like procedural macros in `extern` blocks and in
  type positions.](https://github.com/rust-lang/rust/pull/63931/) e.g. `type Generated = macro!();`
- [Function-like and attribute procedural macros can now emit
  `macro_rules!` items, so you can now have your macros generate macros.](https://github.com/rust-lang/rust/pull/64035/)
- [The `meta` pattern matcher in `macro_rules!` now correctly matches the modern
  attribute syntax.](https://github.com/rust-lang/rust/pull/63674/) For example `(#[$m:meta])` now matches `#[attr]`,
  `#[attr{tokens}]`, `#[attr[tokens]]`, and `#[attr(tokens)]`.

## Compiler

- [Added tier 3 support\* for the
  `thumbv7neon-unknown-linux-musleabihf` target.](https://github.com/rust-lang/rust/pull/66103/)
- [Added tier 3 support for the
  `aarch64-unknown-none-softfloat` target.](https://github.com/rust-lang/rust/pull/64589/)
- [Added tier 3 support for the `mips64-unknown-linux-muslabi64`, and
  `mips64el-unknown-linux-muslabi64` targets.](https://github.com/rust-lang/rust/pull/65843/)

\* Refer to Rust's [platform support page](../../compiler/platform-support/target-lists/what-the-tiers-mean.md) for more
  information on Rust's tiered platform support.

## Libraries

- [The `is_power_of_two` method on unsigned numeric types is now a `const` function.](https://github.com/rust-lang/rust/pull/65092/)

## Stabilized APIs

- [`BTreeMap::get_key_value`](../../alloc/collections/btree-map/btree-map-struct/get-key-value.md)
- [`HashMap::get_key_value`](../../std/collections/hash-map/hash-map-struct/get-key-value.md)
- [`Option::as_deref_mut`](../../core/option/option-enum/as-deref-and-as-deref-mut.md#as_deref_mut)
- [`Option::as_deref`](../../core/option/option-enum/as-deref-and-as-deref-mut.md#as_deref)
- [`Option::flatten`](../../core/option/option-enum/flatten.md)
- [`UdpSocket::peer_addr`](../../std/net/udp-socket-struct/local-addr-and-peer-addr.md#peer_addr)
- [`f32::to_be_bytes`](../../core/primitive-types/float-types/conversion/to-be-bytes.md#to_be_bytes)
- [`f32::to_le_bytes`](../../core/primitive-types/float-types/conversion/to-le-bytes.md#to_le_bytes)
- [`f32::to_ne_bytes`](../../core/primitive-types/float-types/conversion/to-ne-bytes.md#to_ne_bytes)
- [`f64::to_be_bytes`](../../core/primitive-types/float-types/conversion/to-be-bytes.md#to_be_bytes)
- [`f64::to_le_bytes`](../../core/primitive-types/float-types/conversion/to-le-bytes.md#to_le_bytes)
- [`f64::to_ne_bytes`](../../core/primitive-types/float-types/conversion/to-ne-bytes.md#to_ne_bytes)
- [`f32::from_be_bytes`](../../core/primitive-types/float-types/conversion/from-be-bytes.md#from_be_bytes)
- [`f32::from_le_bytes`](../../core/primitive-types/float-types/conversion/from-le-bytes.md#from_le_bytes)
- [`f32::from_ne_bytes`](../../core/primitive-types/float-types/conversion/from-ne-bytes.md#from_ne_bytes)
- [`f64::from_be_bytes`](../../core/primitive-types/float-types/conversion/from-be-bytes.md#from_be_bytes)
- [`f64::from_le_bytes`](../../core/primitive-types/float-types/conversion/from-le-bytes.md#from_le_bytes)
- [`f64::from_ne_bytes`](../../core/primitive-types/float-types/conversion/from-ne-bytes.md#from_ne_bytes)
- [`mem::take`](../../core/mem/take-function.md)
- [`slice::repeat`](../../alloc/slice/repeat.md)
- [`todo!`](../../core/macros/todo-macro.md)

## Cargo

- [Cargo will now always display warnings, rather than only on
  fresh builds.](https://github.com/rust-lang/cargo/pull/7450/)
- [Feature flags (except `--all-features`) passed to a virtual workspace will
  now produce an error.](https://github.com/rust-lang/cargo/pull/7507/) Previously these flags were ignored.
- [You can now publish `dev-dependencies` without including
  a `version`.](https://github.com/rust-lang/cargo/pull/7333/)

## Misc

- [You can now specify the `#[cfg(doctest)]` attribute to include an item only
  when running documentation tests with `rustdoc`.](https://github.com/rust-lang/rust/pull/63803/)

## Compatibility Notes

- [As previously announced, any previous NLL warnings in the 2015 edition are
  now hard errors.](https://github.com/rust-lang/rust/pull/64221/)
- [The `include!` macro will now warn if it failed to include the
  entire file.](https://github.com/rust-lang/rust/pull/64284/) The `include!` macro unintentionally only includes the
  first _expression_ in a file, and this can be unintuitive. This will become
  either a hard error in a future release, or the behavior may be fixed to include all expressions as expected.
- [Using `#[inline]` on function prototypes and consts now emits a warning under
  `unused_attribute` lint.](https://github.com/rust-lang/rust/pull/65294/) Using `#[inline]` anywhere else inside traits
  or `extern` blocks now correctly emits a hard error.

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
