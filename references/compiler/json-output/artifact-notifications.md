# Artifact notifications

Artifact notifications are emitted when the [`--json=artifacts`
flag](../command-line-arguments/json-messages.md) is used. They indicate that a file artifact has been saved
to disk. More information about emit kinds may be found in the [`--emit`
flag](../command-line-arguments/emit-output-file-and-out-dir.md) documentation. Notifications can contain more than one file
for each type, for example when using multiple codegen units.

```javascript
{
    /* Type of this message */
    "$message_type": "artifact",
    /* The filename that was generated. */
    "artifact": "libfoo.rlib",
    /* The kind of artifact that was generated. Possible values:
       - "link": The generated crate as specified by the crate-type.
       - "dep-info": The `.d` file with dependency information in a Makefile-like syntax.
       - "metadata": The Rust `.rmeta` file containing metadata about the crate.
       - "asm": The `.s` file with generated assembly
       - "llvm-ir": The `.ll` file with generated textual LLVM IR
       - "llvm-bc": The `.bc` file with generated LLVM bitcode
       - "mir": The `.mir` file with rustc's mid-level intermediate representation.
       - "obj": The `.o` file with generated native object code
    */
    "emit": "link"
}
```

Source: [`json`](https://doc.rust-lang.org/1.100.1/rustc/json.html#artifact-notifications).
