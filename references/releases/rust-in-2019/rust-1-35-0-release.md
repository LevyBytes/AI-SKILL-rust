# Rust 1.35.0 (2019-05-23)

## Language

- [`FnOnce`, `FnMut`, and the `Fn` traits are now implemented for `Box<FnOnce>`,
  `Box<FnMut>`, and `Box<Fn>` respectively.](https://github.com/rust-lang/rust/pull/59500/)
- [You can now coerce closures into unsafe function pointers.](https://github.com/rust-lang/rust/pull/59580/) e.g.
  ```rust
  unsafe fn call_unsafe(func: unsafe fn()) {
      func()
  }

  pub fn main() {
      unsafe { call_unsafe(|| {}); }
  }
  ```

## Compiler

- [Added the `armv6-unknown-freebsd-gnueabihf` and
  `armv7-unknown-freebsd-gnueabihf` targets.](https://github.com/rust-lang/rust/pull/58080/)
- [Added the `wasm32-unknown-wasi` target.](https://github.com/rust-lang/rust/pull/59464/)

## Libraries

- [`Thread` will now show its ID in `Debug` output.](https://github.com/rust-lang/rust/pull/59460/)
- [`StdinLock`, `StdoutLock`, and `StderrLock` now implement `AsRawFd`.](https://github.com/rust-lang/rust/pull/59512/)
- [`alloc::System` now implements `Default`.](https://github.com/rust-lang/rust/pull/59451/)
- [Expanded `Debug` output (`{:#?}`) for structs now has a trailing comma on the
  last field.](https://github.com/rust-lang/rust/pull/59076/)
- [`char::{ToLowercase, ToUppercase}` now
  implement `ExactSizeIterator`.](https://github.com/rust-lang/rust/pull/58778/)
- [All `NonZero` numeric types now implement `FromStr`.](https://github.com/rust-lang/rust/pull/58717/)
- [Removed the `Read` trait bounds
  on the `BufReader::{get_ref, get_mut, into_inner}` methods.](https://github.com/rust-lang/rust/pull/58423/)
- [You can now call the `dbg!` macro without any parameters to print the file
  and line where it is called.](https://github.com/rust-lang/rust/pull/57847/)
- [In place ASCII case conversions are now up to 4× faster.](https://github.com/rust-lang/rust/pull/59283/)
  e.g. `str::make_ascii_lowercase`
- [`hash_map::{OccupiedEntry, VacantEntry}` now implement `Sync`
  and `Send`.](https://github.com/rust-lang/rust/pull/58369/)

## Stabilized APIs

- [`f32::copysign`](../../core/primitive-types/float-types/copysign.md)
- [`f64::copysign`](../../core/primitive-types/float-types/copysign.md)
- [`RefCell::replace_with`](../../core/cell/ref-cell-struct/replace-replace-with-and-take.md#replace_with)
- [`RefCell::map_split`](../../core/cell/ref-cell-struct/ref-cell-struct.md)
- [`ptr::hash`](../../core/ptr/hash-function.md)
- [`Range::contains`](../../core/ops/ranges/range-struct/contains.md)
- [`RangeFrom::contains`](../../core/ops/ranges/range-from-struct/contains.md)
- [`RangeTo::contains`](../../core/ops/ranges/range-to-struct/contains-and-range-bounds-impl.md#contains)
- [`RangeInclusive::contains`](../../core/ops/ranges/range-inclusive-struct/contains.md)
- [`RangeToInclusive::contains`](../../core/ops/ranges/range-toinclusive-struct/contains.md)
- [`Option::copied`](../../core/option/option-enum/copied.md#copied)

## Cargo

- [You can now set `cargo:rustc-cdylib-link-arg` at build time to pass custom
  linker arguments when building a `cdylib`.](https://github.com/rust-lang/cargo/pull/6298/) Its usage is highly
  platform specific.

## Misc

- [The Rust toolchain is now available natively for musl based distros.](https://github.com/rust-lang/rust/pull/58575)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
