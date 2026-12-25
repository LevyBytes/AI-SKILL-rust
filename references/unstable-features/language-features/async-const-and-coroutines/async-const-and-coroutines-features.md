# Unstable language features: async, const and coroutine syntax

A feature without a tracking issue is likely internal to the compiler, not being intended for general use.

| Feature | What it allows | Tracking issue |
| --- | --- | --- |
| `async_drop` | Allows implementing `AsyncDrop`. | [#126482](https://github.com/rust-lang/rust/issues/126482) |
| `async_fn_in_dyn_trait` | Allows async functions to be called from `dyn Trait`. | [#133119](https://github.com/rust-lang/rust/issues/133119) |
| `async_fn_track_caller` | Allows `#[track_caller]` on async functions. | [#110011](https://github.com/rust-lang/rust/issues/110011) |
| `async_for_loop` | Allows `for await` loops. | [#118898](https://github.com/rust-lang/rust/issues/118898) |
| `async_trait_bounds` | Allows `async` trait bound modifier. | [#62290](https://github.com/rust-lang/rust/issues/62290) |
| `closure_lifetime_binder` | Allows `for<...>` on closures and coroutines. | [#97362](https://github.com/rust-lang/rust/issues/97362) |
| `const_async_blocks` | Allows `async {}` expressions in const contexts. | [#85368](https://github.com/rust-lang/rust/issues/85368) |
| `const_block_items` | Allows `const { ... }` as a shorthand for `const _: () = const { ... };` for module items. | [#149226](https://github.com/rust-lang/rust/issues/149226) |
| `const_closures` | Allows `const \|\| {}` closures in const contexts. | [#106003](https://github.com/rust-lang/rust/issues/106003) |
| `const_destruct` | Allows using `[const] Destruct` bounds and calling drop impls in const contexts. | [#133214](https://github.com/rust-lang/rust/issues/133214) |
| `const_for` | Allows `for _ in _` loops in const contexts. | [#87575](https://github.com/rust-lang/rust/issues/87575) |
| `const_param_ty_unchecked` | Allows skipping `ConstParamTy_` trait implementation checks | none |
| `const_precise_live_drops` | Be more precise when looking for live drops in a const context. | [#73255](https://github.com/rust-lang/rust/issues/73255) |
| `const_trait_impl` | Allows `impl const Trait for T` syntax. | [#143874](https://github.com/rust-lang/rust/issues/143874) |
| `const_try` | Allows the `?` operator in const contexts. | [#74935](https://github.com/rust-lang/rust/issues/74935) |
| `coroutine_clone` | Allows coroutines to be cloned. | [#95360](https://github.com/rust-lang/rust/issues/95360) |
| `ergonomic_clones` | Allows the .use postfix syntax `x.use` and use closures `use \|x\| { ... }` | [#132290](https://github.com/rust-lang/rust/issues/132290) |
| `gen_blocks` | Allows defining gen blocks and `gen fn`. | [#117078](https://github.com/rust-lang/rust/issues/117078) |
| `move_expr` | Allows `move(expr)` in closures. | [#155050](https://github.com/rust-lang/rust/issues/155050) |
| `pin_ergonomics` | Experimental features that make `Pin` more ergonomic. | [#130494](https://github.com/rust-lang/rust/issues/130494) |
| `super_let` | Allows `super let` statements. | [#139076](https://github.com/rust-lang/rust/issues/139076) |
| `try_blocks_heterogeneous` | Allows using `try bikeshed TargetType {...}` expressions. | [#149488](https://github.com/rust-lang/rust/issues/149488) |
| `yield_expr` | Allows the `yield` keyword for coroutines/generators. | [#43122](https://github.com/rust-lang/rust/issues/43122) |

Source: [The Rust Unstable Book](https://doc.rust-lang.org/1.100.1/unstable-book/language-features.html), generated from source.
