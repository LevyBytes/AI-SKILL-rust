# Rust 1.43.0 (2020-04-23): Language, Compiler, Misc and Internal Only

## Language

- [Fixed using binary operations with `&{number}` (e.g. `&1.0`) not having
  the type inferred correctly.](https://github.com/rust-lang/rust/pull/68129/)
- [Attributes such as `#[cfg()]` can now be used on `if` expressions.](https://github.com/rust-lang/rust/pull/69201/)

**Syntax only changes**

- [Allow `type Foo: Ord` syntactically.](https://github.com/rust-lang/rust/pull/69361/)
- [Fuse associated and extern items up to defaultness.](https://github.com/rust-lang/rust/pull/69194/)
- [Syntactically allow `self` in all `fn` contexts.](https://github.com/rust-lang/rust/pull/68764/)
- [Merge `fn` syntax + cleanup item parsing.](https://github.com/rust-lang/rust/pull/68728/)
- [`item` macro fragments can be interpolated into `trait`s, `impl`s, and `extern` blocks.](https://github.com/rust-lang/rust/pull/69366/)
  For example, you may now write:
  ```rust
  macro_rules! mac_trait {
      ($i:item) => {
          trait T { $i }
      }
  }
  mac_trait! {
      fn foo() {}
  }
  ```

These are still rejected *semantically*, so you will likely receive an error but
these changes can be seen and parsed by macros and
conditional compilation.

## Compiler

- [You can now pass multiple lint flags to rustc to override the previous
  flags.](https://github.com/rust-lang/rust/pull/67885/) For example; `rustc -D unused -A unused-variables` denies
  everything in the `unused` lint group except `unused-variables` which
  is explicitly allowed. However, passing `rustc -A unused-variables -D unused` denies
  everything in the `unused` lint group **including** `unused-variables` since
  the allow flag is specified before the deny flag (and therefore overridden).
- [rustc will now prefer your system MinGW libraries over its bundled libraries
  if they are available on `windows-gnu`.](https://github.com/rust-lang/rust/pull/67429/)
- [rustc now buffers errors/warnings printed in JSON.](https://github.com/rust-lang/rust/pull/69227/)

## Misc

- [Certain checks in the `const_err` lint were deemed unrelated to const
  evaluation](https://github.com/rust-lang/rust/pull/69185/), and have been moved to the `unconditional_panic` and
  `arithmetic_overflow` lints.

## Internal Only

These changes provide no direct user facing benefits, but represent significant
improvements to the internals and overall performance of `rustc` and
related tools.

- [All components are now built with `opt-level=3` instead of `2`.](https://github.com/rust-lang/rust/pull/67878/)
- [Improved how rustc generates drop code.](https://github.com/rust-lang/rust/pull/67332/)
- [Improved performance from `#[inline]`-ing certain hot functions.](https://github.com/rust-lang/rust/pull/69256/)
- [traits: preallocate 2 Vecs of known initial size](https://github.com/rust-lang/rust/pull/69022/)
- [Avoid exponential behaviour when relating types](https://github.com/rust-lang/rust/pull/68772/)
- [Skip `Drop` terminators for enum variants without drop glue](https://github.com/rust-lang/rust/pull/68943/)
- [Improve performance of coherence checks](https://github.com/rust-lang/rust/pull/68966/)
- [Deduplicate types in the generator witness](https://github.com/rust-lang/rust/pull/68672/)
- [Invert control in struct_lint_level.](https://github.com/rust-lang/rust/pull/68725/)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
