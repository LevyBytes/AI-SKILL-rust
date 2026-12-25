# `clippy::lines_filter_map_ok` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.70.0.

Message: filtering `std::io::Lines` with `filter_map()`, `flat_map()`, or `flatten()` might cause an infinite loop

## What it does

Checks for usage of `lines.filter_map(Result::ok)` or `lines.flat_map(Result::ok)`
when `lines` has type `std::io::Lines`.

## Why is this bad?

`Lines` instances might produce a never-ending stream of `Err`, in which case
`filter_map(Result::ok)` will enter an infinite loop while waiting for an
`Ok` variant. Calling `next()` once is sufficient to enter the infinite loop,
even in the absence of explicit loops in the user code.

This situation can arise when working with user-provided paths. On some platforms,
`std::fs::File::open(path)` might return `Ok(fs)` even when `path` is a directory,
but any later attempt to read from `fs` will return an error.

## Known problems

This lint suggests replacing `filter_map()` or `flat_map()` applied to a `Lines`
instance in all cases. There are two cases where the suggestion might not be
appropriate or necessary:

- If the `Lines` instance can never produce any error, or if an error is produced
  only once just before terminating the iterator, using `map_while()` is not
  necessary but will not do any harm.
- If the `Lines` instance can produce intermittent errors then recover and produce
  successful results, using `map_while()` would stop at the first error.

## Example

```rust,no_run
# use std::{fs::File, io::{self, BufRead, BufReader}};
# let _ = || -> io::Result<()> {
let mut lines = BufReader::new(File::open("some-path")?).lines().filter_map(Result::ok);
// If "some-path" points to a directory, the next statement never terminates:
let first_line: Option<String> = lines.next();
# Ok(()) };
```

Use instead:

```rust,no_run
# use std::{fs::File, io::{self, BufRead, BufReader}};
# let _ = || -> io::Result<()> {
let mut lines = BufReader::new(File::open("some-path")?).lines().map_while(Result::ok);
let first_line: Option<String> = lines.next();
# Ok(()) };
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L1719).
