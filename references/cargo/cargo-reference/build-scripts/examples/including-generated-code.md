# Code generation: how generated code reaches `OUT_DIR` and is included in the crate

There’s a couple of points of note here:

* The script uses the `OUT_DIR` environment variable to discover where the
  output files should be located. It can use the process’ current working
  directory to find where the input files should be located, but in this case we
  don’t have any input files.
* In general, build scripts should not modify any files outside of `OUT_DIR`.
  It may seem fine on the first blush, but it does cause problems when you use
  such crate as a dependency, because there's an *implicit* invariant that
  sources in `.cargo/registry` should be immutable. `cargo` won't allow such
  scripts when packaging.
  * Sometimes, projects want to check in a generated file, and treat it as
    source code. However, in this case, the file shouldn't be generated from
    `build.rs`. Instead, have a test or similar which checks that the file
    precisely matches the generated version *and fails if the result doesn't
    match*, and run that test as part of your CI. (The test can generate a
    temporary file to compare to, and if you want to update the generated file,
    you can replace the checked-in file with that temporary file.)
* This script is relatively simple as it just writes out a small generated file.
  One could imagine that other more complex operations could take place such as
  generating a Rust module from a C header file or another language definition,
  for example.
* The [`rerun-if-changed` instruction](../change-detection.md)
  tells Cargo that the build script only needs to re-run if the build script
  itself changes. Without this line, Cargo will automatically run the build
  script if any file in the package changes. If your code generation uses some
  input files, this is where you would print a list of each of those files.

Next, let’s peek at the library itself:

```rust,ignore
// src/main.rs

include!(concat!(env!("OUT_DIR"), "/hello.rs"));

fn main() {
    println!("{}", message());
}
```

This is where the real magic happens. The library is using the rustc-defined
[`include!` macro](../../../../core/macros/include-macro.md) in combination with the
[`concat!`](../../../../core/macros/concat-and-concat-bytes.md) and [`env!`](../../../../core/macros/env-and-option-env.md) macros to include the
generated file (`hello.rs`) into the crate’s compilation.

Using the structure shown here, crates can include any number of generated files
from the build script itself.

Source: [`build-script-examples`](https://doc.rust-lang.org/1.100.1/cargo/reference/build-script-examples.html#code-generation).
