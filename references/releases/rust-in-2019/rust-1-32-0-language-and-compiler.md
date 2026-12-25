# Rust 1.32.0 (2019-01-17): Language and Compiler

## Language

### 2018 edition

- [You can now use the `?` operator in macro definitions.](https://github.com/rust-lang/rust/pull/56245/) The `?`
  operator allows you to specify zero or one repetitions similar to the `*` and
  `+` operators.
- [Module paths with no leading keyword like `super`, `self`, or `crate`, will
  now always resolve to the item (`enum`, `struct`, etc.) available in the
  module if present, before resolving to a external crate or an item the prelude.](https://github.com/rust-lang/rust/pull/56759/)
  E.g.
  ```rust
  enum Color { Red, Green, Blue }

  use Color::*;
  ```

### All editions

- [You can now match against `PhantomData<T>` types.](https://github.com/rust-lang/rust/pull/55837/)
- [You can now match against literals in macros with the `literal`
  specifier.](https://github.com/rust-lang/rust/pull/56072/) This will match against a literal of any type.
  E.g. `1`, `'A'`, `"Hello World"`
- [Self can now be used as a constructor and pattern for unit and tuple structs.](https://github.com/rust-lang/rust/pull/56365/) E.g.
  ```rust
  struct Point(i32, i32);

  impl Point {
      pub fn new(x: i32, y: i32) -> Self {
          Self(x, y)
      }

      pub fn is_origin(&self) -> bool {
          match self {
              Self(0, 0) => true,
              _ => false,
          }
      }
  }
  ```
- [Self can also now be used in type definitions.](https://github.com/rust-lang/rust/pull/56366/) E.g.
  ```rust
  enum List<T>
  where
      Self: PartialOrd<Self> // can write `Self` instead of `List<T>`
  {
      Nil,
      Cons(T, Box<Self>) // likewise here
  }
  ```
- [You can now mark traits with `#[must_use]`.](https://github.com/rust-lang/rust/pull/55663/) This provides a warning if
  a `impl Trait` or `dyn Trait` is returned and unused in the program.

## Compiler

- [The default allocator has changed from jemalloc to the default allocator on
  your system.](https://github.com/rust-lang/rust/pull/55238/) The compiler itself on Linux & macOS will still use
  jemalloc, but programs compiled with it will use the system allocator.
- [Added the `aarch64-pc-windows-msvc` target.](https://github.com/rust-lang/rust/pull/55702/)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
