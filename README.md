# bitops

Arithmetic on the bits of whole numbers, for Foundation programs that hash, compress or calculate
with large numbers.

- `Add`, `Sub` and `Mul` keep the lowest 64 bits, where the operators of the language stop the
  program. `Add32` and `Mul32` keep the lowest 32.
- `MulWide` returns all 128 bits of a product, and `DivWide` divides 128 bits by 64.
- `Left`, `Right`, `Left32` and `Right32` turn bits around the end.
- `Ones`, `LeadingZeros` and `TrailingZeros` count bits. `Swap` turns the order of the bytes around and
  `Reverse` that of the bits.
- `Log2` guesses a logarithm in parts of 256, to compare how many bits things take.

## Use

```
dependency bitops ^0.1.0 registry foundation
```

```foundation
import bitops

fn mixed(state u64, word u64) u64 {
    bitops.Mul(bitops.Left(state ^ word, 27), 0x9E3779B185EBCA87)
}
```

The tests compare every operation with whole numbers of any size on 3100 pairs. `python3 main.py` in
`gen/` makes them.

## License

MIT OR Apache-2.0.
