# Unstable compiler flags: trait solving, borrow checking, incremental builds and testing

A feature without a tracking issue is likely internal to the compiler, not being intended for general use.

| Flag | What it does | Tracking issue |
| --- | --- | --- |
| `-Z assert-incr-state` | assert that the incremental cache is in given state: either `loaded` or `not-loaded`. | none |
| `-Z assume-incomplete-release` | make cfg(version) treat the current version as incomplete (default: no) | none |
| `-Z assumptions-on-binders` | allow deducing higher-ranked outlives assumptions from all binders (`for<'a>`); implies `-Znext-solver=globally` | none |
| `-Z disable-incr-comp-backend-caching` | disable caching of compiled objects by the codegen backend during incremental compilation | none |
| `-Z disable-param-env-normalization-hack` | do not treat all aliases in the environment as rigid with `-Znext-solver` | none |
| `-Z enforce-type-length-limit` | enforce the type length limit when monomorphizing instances in codegen | none |
| `-Z experimental-default-bounds` | enable default bounds for experimental group of auto traits | none |
| `-Z force-unstable-if-unmarked` | force all crates to be `rustc_private` unstable (default: no) | none |
| `-Z future-incompat-test` | forces all lints to be future incompatible, used for internal testing (default: no) | none |
| `-Z has-thread-local` | explicitly enable the `cfg(target_thread_local)` directive | none |
| `-Z higher-ranked-assumptions` | allow deducing higher-ranked outlives assumptions from coroutines when proving auto traits | none |
| `-Z incremental-info` | print high-level information about incremental reuse (or the lack thereof) (default: no) | none |
| `-Z incremental-verify-ich` | verify extended properties for incr. comp. (default: no):<br>- hashes of green query instances<br>- hash collisions of query keys<br>- hash collisions when creating dep-nodes | none |
| `-Z internal-testing-features` | allow certain internal language features to be enabled that help exercise & test the compiler | none |
| `-Z next-solver` | enable and configure the next generation trait solver used by rustc | none |
| `-Z nll-facts` | dump facts from NLL analysis into side files (default: no) | none |
| `-Z nll-facts-dir` | the directory the NLL facts are dumped into (default: `nll-facts`) | none |
| `-Z no-analysis` | parse and expand the source, but run no analysis | none |
| `-Z no-implied-bounds-compat` | disable the compatibility version of the `implied_bounds_ty` query | none |
| `-Z no-leak-check` | disable the 'leak check' for subtyping; unsound, but useful for tests | none |
| `-Z no-parallel-backend` | use `--jobs-backend=1` instead | none |
| `-Z normalize-docs` | normalize associated items in rustdoc when generating documentation | none |
| `-Z polonius` | enable polonius-based borrow-checker (default: no) | none |
| `-Z renormalize-rigid-aliases` | do not skip rigid aliases in normalization for internal debugging | none |
| `-Z simulate-remapped-rust-src-base` | simulate the effect of remap-debuginfo = true at bootstrapping by remapping path to rust's source base directory. only meant for testing purposes | none |
| `-Z threads` | use `--jobs-frontend` instead | none |
| `-Z typing-mode-post-typeck-until-borrowck` | enable `TypingMode::PostTypeckUntilBorrowck`, changing the way opaque types are handled during MIR borrowck | none |
| `-Z unstable-options` | adds unstable command line options to rustc interface (default: no) | none |

Source: [The Rust Unstable Book](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags.html), generated from source.
