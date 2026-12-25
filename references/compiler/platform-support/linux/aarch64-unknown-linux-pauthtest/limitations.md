# `aarch64-unknown-linux-pauthtest`: Limitations

Operand bundles should only be attached to indirect function calls. However,
function pointer signing is currently performed in `get_fn_addr`, which causes
the logic to be applied too broadly, including to function values (not just
pointers). As a result, direct calls using signed function values must also
receive operand bundles. Once this is resolved, we should analyze each call and
skip direct calls.
For more information please see the discussion in the [rust-lang issue
tracker](https://github.com/rust-lang/rust/issues/152532).

The current version only supports C interoperability with pointer authentication
features explicitly mentioned at the beginning of this document. Further work is
needed to support configurable signing schemas (i.e. selection of signing keys,
discriminators, address diversity, and features opt-in/opt-out) as defined by
the LLVM pointer authentication model.

C++ interoperability is not currently supported. Features such as signing C++
member function pointers, virtual function pointers, and virtual table pointers
are not expected to work.

Source: [`aarch64-unknown-linux-pauthtest`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/aarch64-unknown-linux-pauthtest.html#limitations).
