# Faster rebuilds with `--keep-stage-std`

Sometimes just checking whether the compiler builds is not enough.
A common example is that you need to add a `debug!` statement to inspect the value of
some state or better understand the problem.
In that case, you don't really need a full build.
By bypassing bootstrap's cache invalidation, you can often get these builds to complete faster.
The only catch is this requires a bit of fudging and may produce compilers that don't work (but
that is easily detected and fixed).

The sequence of commands you want is as follows:

- Initial build: `./x build library`
- Subsequent builds: `./x build library --keep-stage-std=1`

As mentioned, the effect of `--keep-stage-std=1` is that we just _assume_ that the
old standard library can be re-used.
If you are editing the compiler, this is often true: you haven't changed the standard library,
after all.
But sometimes, it's not true: for example, if you are editing the "metadata" part of the compiler,
which controls how the compiler encodes types and other states into the `rlib` files,
or if you are editing things that wind up in the metadata (such as the definition of the MIR).

That is, you might get weird behavior from a compile when using `--keep-stage-std=1`,
for example, strange [ICEs](../../mir-to-binaries/glossary-and-reading/glossary-stages-and-data-structures.md) or other panics.
In that case, you should simply remove the `--keep-stage-std=1` from the command and rebuild.

You can also use `--keep-stage-std=1` when running tests.
Something like this:

- Initial test run: `./x test tests/ui`
- Subsequent test run: `./x test tests/ui --keep-stage-std=1`

Source: [`suggested`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/building/suggested.md#faster-rebuilds-with---keep-stage-std).
