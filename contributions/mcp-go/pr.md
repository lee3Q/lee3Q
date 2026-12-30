## Description

Decoding two JSON-RPC errors into the same Go value can carry the first response's `data` into the second. For example, after an error with `data.capability` set to `roots`, a second error with code `-32021` and no `data` still reports `roots` through `AsError()`. A bare string error also retains the previous data when marshalled again.

Decode each error into fresh details. When the object includes `data`, keep support for a caller-provided typed destination. A top-level `null` still leaves the receiver unchanged.

## Type of Change

- [x] Bug fix

## Checklist

- [x] Followed the project's Go style
- [x] Reviewed the diff
- [x] Added regression tests
- [x] No public API or documentation changes needed

## Additional Information

The new reuse test failed for both omitted data and a string error on `34f979a`. Both cases now match decoding into a fresh value. Explicit null, replacement data and a typed pointer also passed. I replayed three successive responses with `json.Decoder` and confirmed that only the first response retained its capability.

```sh
go test -count=1 ./mcp -run 'TestJSONRPCErrorDetails|TestJSONRPCResponse_StringError'
```

- All packages passed in a serial test run on Go 1.27.5 with prewarmed build caches for the mock servers. The main module built successfully. Code generation left the tree unchanged. Both modules passed golangci-lint.
- On Go 1.25.5, the `mcp` package and the separate `otel` module passed with `-race`. The full race run hit a server queue timeout. Retesting `server` passed the queue test but hit a streaming GET timeout, which then passed alone. Both failures also occurred on the unmodified base.
- Standalone `go vet ./...` reported the same intentional duplicate tag in `quoted_schema_test.go` on both revisions.
