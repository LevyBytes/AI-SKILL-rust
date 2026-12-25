# Registration of internal, builtin and driver lints

## High-level overview

In [`rustc_interface::run_compiler`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_interface/index.html#reexport.run_compiler),
the [`LintStore`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint/struct.LintStore.html) is created,
and all lints are registered.

There are three 'sources' of lints:

* internal lints: lints only used by the rustc codebase
* builtin lints: lints built into the compiler and not provided by some outside source
* `rustc_interface::Config`[`register_lints`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_interface/interface/struct.Config.html#structfield.register_lints): lints passed into the compiler during construction

Lints are registered via the [`LintStore::register_lint`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint/struct.LintStore.html#method.register_lints) function.
This should happen just once for any lint, or an ICE will occur.

Once the registration is complete, we "freeze" the lint store by placing it in an `Arc`.

Lint passes are registered separately into one of the categories
(pre-expansion, early, late, late module).
Passes are registered as a closure
-- i.e., `impl Fn() -> Box<dyn X>`, where `dyn X` is either an early or late
lint pass trait object.
When we run the lint passes, we run the closure and then invoke the lint pass methods.
The lint pass methods take `&mut self` so they can keep track of state internally.

### Internal lints

These are lints used just by the compiler or drivers like `clippy`.
They can be found in [`rustc_lint::internal`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint/internal/index.html).

An example of such a lint is the check that lint passes are implemented using
the `declare_lint_pass!` macro and not by hand.
This is accomplished with the `LINT_PASS_IMPL_WITHOUT_MACRO` lint.

Registration of these lints happens in the [`rustc_lint::register_internals`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint/fn.register_internals.html)
function which is called when constructing a new lint store inside [`rustc_lint::new_lint_store`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint/fn.new_lint_store.html).

### Builtin Lints

These are primarily described in two places,
`rustc_lint_defs::builtin` and `rustc_lint::builtin`.
Often the first provides the definitions for the lints themselves,
and the latter provides the lint pass definitions (and implementations),
but this is not always true.

The builtin lint registration happens in the [`rustc_lint::register_builtins`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint/fn.register_builtins.html) function.
Just like with internal lints,
this happens inside of [`rustc_lint::new_lint_store`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint/fn.new_lint_store.html).

### Driver lints

These are the lints provided by drivers via the `rustc_interface::Config`
[`register_lints`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_interface/interface/struct.Config.html#structfield.register_lints) field, which is a callback.
Drivers should, if finding it
already set, call the function currently set within the callback they add.
The best way for drivers to get access to this is by overriding the
`Callbacks::config` function which gives them direct access to the `Config` structure.

Source: [`lintstore`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/diagnostics/lintstore.md#registration).
