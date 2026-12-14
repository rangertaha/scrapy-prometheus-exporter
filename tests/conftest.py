"""Shared setup for the scrapy-prometheus-exporter test suite."""

from scrapy.utils.reactor import install_reactor

# Scrapy's default reactor, installed before anything imports
# twisted.internet.reactor (which would install the platform default).
install_reactor("twisted.internet.asyncioreactor.AsyncioSelectorReactor")
