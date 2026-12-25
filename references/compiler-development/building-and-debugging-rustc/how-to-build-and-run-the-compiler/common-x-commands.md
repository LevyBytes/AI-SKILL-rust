# Common `x` commands: `check`, `build`, `test` and `fmt`

Here are the basic invocations of the `x` commands most commonly used when
working on `rustc`, `std`, `rustdoc`, and other tools.

| Command     | When to use it                                                                                               |
| ----------- | ------------------------------------------------------------------------------------------------------------ |
| `./x check` | Quick check to see if most things compile; [rust-analyzer can run this automatically for you](../suggested-workflows/rust-analyzer-for-rustc.md) |
| `./x build` | Builds `rustc`, `std`, and `rustdoc`                                                                         |
| `./x test`  | Runs all tests                                                                                               |
| `./x fmt`   | Formats all code                                                                                             |

As written, these commands are reasonable starting points.
However, there are additional options and arguments for each of them that are worth learning for
serious development work.
In particular, `./x build` and `./x test`
provide many ways to compile or test a subset of the code, which can save a lot of time.

Also, note that `x` supports all kinds of path suffixes for `compiler`, `library`,
and `src/tools` directories.
So, you can simply run `x test tidy` instead of `x test src/tools/tidy`.
Or, `x build std` instead of `x build library/std`.

See the chapters on [testing](../testing-the-compiler/running-tests/whole-test-collection.md) and [rustdoc](../rustdoc-development/rustdoc-overview.md) for more details.

## Building the compiler

Note that building will require a relatively large amount of storage space.
You may want to have upwards of 10 or 15 gigabytes available to build the compiler.

Once you've created a `bootstrap.toml`, you are now ready to run `x`.
There are a lot of options here, but let's start with what is
probably the best "go to" command for building a local compiler:

```console
./x build library
```

What this command does is:

- Build `rustc` using the stage0 compiler and stage0 `std`.
- Build `library` (the standard libraries) with the stage1 compiler that was just built.
- Assemble a working stage1 sysroot, containing the stage1 compiler and stage1 standard libraries.

This final product (stage1 compiler + libs built using that compiler)
is what you need to build other Rust programs (unless you use `#![no_std]` or `#![no_core]`).

You will probably find that building the stage1 `std` is a bottleneck for you,
but fear not, there is a (hacky) workaround...
see [the section on avoiding rebuilds for std](../suggested-workflows/keep-stage-std.md#faster-rebuilds-with---keep-stage-std).

Sometimes you don't need a full build.
When doing some kind of "type-based refactoring", like renaming a method, or changing the
signature of some function, you can use `./x check` instead for a much faster build.

Note that this whole command just gives you a subset of the full `rustc` build.
The **full** `rustc` build (what you get with `./x build --stage 2 rustc`) has quite a few more steps:

- Build `rustc` with the stage1 compiler.
  - The resulting compiler here is called the "stage2" compiler, which uses stage1 std from the previous command.
- Build `librustdoc` and a bunch of other things with the stage2 compiler.

You almost never need to do this.

## Build specific components

If you are working on the standard library, you probably don't need to build
every other default component.
Instead, you can build a specific component by providing its name, like this:

```bash
./x build --stage 1 library
```

If you choose the `library` profile when running `x setup`, you can omit `--stage 1` (it's the
default).

If you want to build a tool, you can use:

```bash
./x build src/tools/cargo
```

You can also check the [the section on tool tests](../testing-the-compiler/tool-tests.md).

Source: [`how-to-build-and-run`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/building/how-to-build-and-run.md#common-x-commands).
