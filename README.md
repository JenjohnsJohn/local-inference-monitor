# local-inference-monitor

Summarize local inference latency and failure counts.

## Run and test

Use a clean checkout. CI runs the same commands.

```sh
python -m unittest -v
```

## Example

Run `summary([10, 30, None])` for a nearest-rank p95 of 30 ms and one failed request. The synthetic baseline reads only completed timing records and requires no external calls.

## Limitations

A small sample gives a noisy tail estimate. Separate prompt lengths and cold starts before comparing runs. No service is contacted.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
