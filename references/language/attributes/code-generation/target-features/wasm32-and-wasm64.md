# Available features on `wasm32` or `wasm64`

r[attributes.codegen.target_feature.wasm]

Safe `#[target_feature]` functions may always be used in safe contexts on Wasm
platforms. It is impossible to cause undefined behavior via the
`#[target_feature]` attribute because attempting to use instructions
unsupported by the Wasm engine will fail at load time without the risk of being
interpreted in a way different from what the compiler expected.

Feature               | Implicitly Enables  | Description
----------------------|---------------------|-------------------
`bulk-memory`         |                     | [WebAssembly bulk memory operations proposal](https://github.com/WebAssembly/bulk-memory-operations)
`extended-const`      |                     | [WebAssembly extended const expressions proposal](https://github.com/WebAssembly/extended-const)
`mutable-globals`     |                     | [WebAssembly mutable global proposal](https://github.com/WebAssembly/mutable-global)
`nontrapping-fptoint` |                     | [WebAssembly non-trapping float-to-int conversion proposal](https://github.com/WebAssembly/nontrapping-float-to-int-conversions)
`relaxed-simd`        | `simd128`           | [WebAssembly relaxed simd proposal](https://github.com/WebAssembly/relaxed-simd)
`sign-ext`            |                     | [WebAssembly sign extension operators Proposal](https://github.com/WebAssembly/sign-extension-ops)
`simd128`             |                     | [WebAssembly simd proposal](https://github.com/webassembly/simd)
`multivalue`          |                     | [WebAssembly multivalue proposal](https://github.com/webassembly/multi-value)
`reference-types`     |                     | [WebAssembly reference-types proposal](https://github.com/webassembly/reference-types)
`tail-call`           |                     | [WebAssembly tail-call proposal](https://github.com/webassembly/tail-call)

Source: [`codegen`](https://doc.rust-lang.org/1.100.1/reference/attributes/codegen.html#wasm32-or-wasm64).
