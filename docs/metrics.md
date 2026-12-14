# Metrics

All metrics are gauges with a `spider` label set to the project's `BOT_NAME`.
Some have one more label, listed below.

| Metric | Source | Extra label |
| --- | --- | --- |
| `spr_items_scraped` | `item_scraped` signal | |
| `spr_items_dropped` | `item_dropped` signal | |
| `spr_response_received` | `response_received` signal | |
| `spr_opened` | `spider_opened` signal | |
| `spr_closed` | `spider_closed` signal | `reason` |
| `spr_downloader_request_total` | `downloader/request_count` | |
| `spr_downloader_request` | `downloader/request_method_count/*` | `method` |
| `spr_downloader_request_bytes` | `downloader/request_bytes` | |
| `spr_downloader_response` | `downloader/response_count` | |
| `spr_downloader_response_status` | `downloader/response_status_count/*` | `code` |
| `spr_downloader_response_bytes` | `downloader/response_bytes` | |
| `spr_log` | `log_count/*` | `level` |
| `spr_duplicate_filtered` | `dupefilter/filtered` | |
| `spr_memdebug_gc_garbage` | `memdebug/gc_garbage_count` | |
| `spr_memdebug_live_refs` | `memdebug/live_refs/*`, summed | |
| `spr_memusage_max` | `memusage/max` | |
| `spr_memusage_startup` | `memusage/startup` | |
| `spr_scheduler_dequeued` | `scheduler/dequeued` | |
| `spr_scheduler_enqueued` | `scheduler/enqueued` | |
| `spr_scheduler_enqueued_memory` | `scheduler/enqueued/memory` | |
| `spr_scheduler_dequeued_memory` | `scheduler/dequeued/memory` | |
| `spr_offsite_domains` | `offsite/domains` | |
| `spr_offsite_filtered` | `offsite/filtered` | |
| `spr_request_depth` | `request_depth_count/*` | `depth` |
| `spr_request_depth_max` | `request_depth_max` | |

`spr_downloader_request` and `spr_downloader_response_status` have one series
for every method and status code Scrapy has counted. `spr_log` always has
`DEBUG`, `INFO`, `WARNING`, `ERROR` and `CRITICAL`, plus any custom level that
has been logged.

Stats that Scrapy hasn't set yet read as 0. Some only exist when the matching
Scrapy extension or middleware is on, for example `memusage/*` with
`MEMUSAGE_ENABLED` and `memdebug/*` with `MEMDEBUG_ENABLED`.

## Example output

Part of the output for a small crawl with `BOT_NAME = "quotes"`:

```text
spr_items_scraped{spider="quotes"} 2.0
spr_response_received{spider="quotes"} 2.0
spr_opened{spider="quotes"} 1.0
spr_downloader_request_total{spider="quotes"} 3.0
spr_downloader_request{method="GET",spider="quotes"} 3.0
spr_downloader_response_status{code="200",spider="quotes"} 2.0
spr_log{level="INFO",spider="quotes"} 3.0
spr_log{level="ERROR",spider="quotes"} 0.0
spr_scheduler_enqueued{spider="quotes"} 3.0
spr_request_depth_max{spider="quotes"} 2.0
```
