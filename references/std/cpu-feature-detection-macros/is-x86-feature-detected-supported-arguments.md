# `is_x86_feature_detected!`: supported feature names

## Supported arguments

This macro supports the same names that `#[target_feature]` supports. Unlike
`#[target_feature]`, however, this macro does not support names separated
with a comma. Instead testing for multiple features must be done through
separate macro invocations for now.

Supported arguments are:

* `"aes"`
* `"pclmulqdq"`
* `"rdrand"`
* `"rdseed"`
* `"tsc"`
* `"mmx"`
* `"sse"`
* `"sse2"`
* `"sse3"`
* `"ssse3"`
* `"sse4.1"`
* `"sse4.2"`
* `"sse4a"`
* `"sha"`
* `"avx"`
* `"avx2"`
* `"sha512"`
* `"sm3"`
* `"sm4"`
* `"avx512f"`
* `"avx512cd"`
* `"avx512er"`
* `"avx512pf"`
* `"avx512bw"`
* `"avx512dq"`
* `"avx512vl"`
* `"avx512ifma"`
* `"avx512vbmi"`
* `"avx512vpopcntdq"`
* `"avx512vbmi2"`
* `"gfni"`
* `"vaes"`
* `"vpclmulqdq"`
* `"avx512vnni"`
* `"avx512bitalg"`
* `"avx512bf16"`
* `"avx512vp2intersect"`
* `"avx512fp16"`
* `"avxvnni"`
* `"avxifma"`
* `"avxneconvert"`
* `"avxvnniint8"`
* `"avxvnniint16"`
* `"amx-tile"`
* `"amx-int8"`
* `"amx-bf16"`
* `"amx-fp16"`
* `"amx-complex"`
* `"amx-avx512"`
* `"amx-fp8"`
* `"amx-movrs"`
* `"f16c"`
* `"fma"`
* `"bmi1"`
* `"bmi2"`
* `"abm"`
* `"lzcnt"`
* `"tbm"`
* `"popcnt"`
* `"fxsr"`
* `"xsave"`
* `"xsaveopt"`
* `"xsaves"`
* `"xsavec"`
* `"cmpxchg16b"`
* `"clflushopt"`
* `"kl"`
* `"widekl"`
* `"adx"`
* `"rtm"`
* `"movbe"`
* `"ermsb"`
* `"movrs"`
* `"xop"`

Source: [`x86.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std_detect/src/detect/arch/x86.rs#L18).
