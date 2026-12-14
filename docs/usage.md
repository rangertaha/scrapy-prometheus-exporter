# Usage

## Enabling the extension

Add `WebService` to `EXTENSIONS` in `settings.py`:

```python
EXTENSIONS = {
    "scrapy_prometheus_exporter.prometheus.WebService": 500,
}
```

When the engine starts, the extension starts listening on
`PROMETHEUS_HOST:PROMETHEUS_PORT` and copies the Scrapy stats into its gauges
every `PROMETHEUS_UPDATE_INTERVAL` seconds. The server stops with the engine.

Every crawler gets its own registry, so several spiders run with
`CrawlerProcess` in one process don't clash. Give each one its own
`PROMETHEUS_PORT` (or a range) so both servers can listen. Each registry also
serves the usual process, platform and Python GC metrics from
prometheus-client.

## Settings

All settings can go in `settings.py`, a spider's `custom_settings`, or on the
command line with `-s`.

### PROMETHEUS_ENABLED

Default: `True`

Set to `False` to turn the exporter off while leaving it in `EXTENSIONS`.

### PROMETHEUS_PORT

Default: `[9410]`

The port to listen on. One of:

- a number, `9410`
- a range, `[9410, 9420]`, to take the first free port in it
- `0`, for a port picked by the OS

On the command line, `-s PROMETHEUS_PORT=9411` and
`-s PROMETHEUS_PORT=9410,9420` both work.

### PROMETHEUS_HOST

Default: `"0.0.0.0"`

The interface to listen on. Use `"127.0.0.1"` to keep the metrics local.

### PROMETHEUS_PATH

Default: `"metrics"`

The URL path the metrics are served under, `http://0.0.0.0:9410/metrics` by
default.

### PROMETHEUS_UPDATE_INTERVAL

Default: `30`

Seconds between copying the Scrapy stats into the gauges. The signal-driven
gauges (`spr_items_scraped`, `spr_items_dropped`, `spr_response_received`,
`spr_opened`, `spr_closed`) change as the signals fire.

## Example

Run a spider with the exporter on port 9411 and check the endpoint:

```bash
scrapy crawl myspider -s PROMETHEUS_PORT=9411
curl -s http://localhost:9411/metrics | grep '^spr_'
```

## Prometheus

Add the crawl host to your Prometheus scrape config:

```yaml
scrape_configs:
  - job_name: scrapy
    static_configs:
      - targets: ["crawler-host:9410"]
```

## Grafana

An example dashboard built on these metrics is in
[grafana/](https://github.com/rangertaha/scrapy-prometheus-exporter/tree/master/grafana)
in the repository.

![Grafana dashboard of the exported data](https://raw.githubusercontent.com/rangertaha/scrapy-prometheus-exporter/master/grafana/grafana.png)
