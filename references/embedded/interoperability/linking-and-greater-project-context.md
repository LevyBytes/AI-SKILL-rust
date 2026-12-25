# Linking and greater project context: headers from `cbindgen`

So then, that's one half of the problem solved.
How do you use this now?

**This very much depends on your project and/or build system**

`cargo` will create a `my_lib.so`/`my_lib.dll` or `my_lib.a` file,
depending on your platform and settings. This library can simply be linked
by your build system.

However, calling a Rust function from C requires a header file to declare
the function signatures.

Every function in your Rust-ffi API needs to have a corresponding header function.

```rust,ignore
#[no_mangle]
pub extern "C" fn rust_function() {}
```

would then become

```C
void rust_function();
```

etc.

There is a tool to automate this process,
called [cbindgen](https://github.com/eqrion/cbindgen) which analyses your Rust code
and then generates headers for your C and C++ projects from it.

At this point, using the Rust functions from C
is as simple as including the header and calling them!

```C
#include "my-rust-project.h"
rust_function();
```

Source: [`rust-with-c`](https://doc.rust-lang.org/1.100.1/embedded-book/interoperability/rust-with-c.html#linking-and-greater-project-context). CC BY-SA 4.0, split and reformatted.
