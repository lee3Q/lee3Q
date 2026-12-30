Unmarshalling `{"0":"keep","256":"overflow"}` into an `OrderedMap[uint8, string]` succeeds and leaves just `0: "overflow"`. The conversion parses the key at 64 bits, then narrows it to `uint8`, so the second key overwrites the first.

Use the destination type's bit width when parsing signed, unsigned and floating-point keys. This also catches named integer types and finite values that would overflow to infinity in a `float32` key.

The new regression test failed on `rc` and passes with the fix. It covers out-of-range inputs and valid keys at the integer limits. I also checked `uint` on Linux/386 under QEMU. The key `4294967296` used to overwrite key 0 and now returns a range error. Both keys still decode on amd64.

- `go test ./maputil`, `go test -race ./maputil`, `go vet ./...` and `go build ./...` passed.
- On Go 1.27.5, `go test -v ./...` had the same four network-dependent failures in `netutil` on both revisions in the isolated environment. All other packages passed.
- Go 1.20.14 also passed the maputil tests. The full run had the same four network failures, plus a timing failure in `TestThrottle` on the baseline only.
