# scrapy-prometheus-exporter

scrapy-prometheus-exporter is a [Scrapy](https://scrapy.org/) extension that
exports crawler stats as [Prometheus](https://prometheus.io/) metrics. It runs
a small web server inside the crawl process and serves the Prometheus text
format at `/metrics`, so you can scrape, alert on and graph your spiders (for
example with Grafana).

## Installation

```bash
pip install scrapy-prometheus-exporter
```

It needs Python 3.12 or newer, Scrapy 2.20 or newer and prometheus-client 0.26
or newer.

## Quick start

Add the extension to `EXTENSIONS` in your project's `settings.py`:

```python
EXTENSIONS = {
    "scrapy_prometheus_exporter.prometheus.WebService": 500,
}
```

Run the crawl, and the metrics are served at `http://0.0.0.0:9410/metrics`
while it runs.

```{toctree}
:maxdepth: 2
:hidden:

usage
metrics
api
changelog
```
