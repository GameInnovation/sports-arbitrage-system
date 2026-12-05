# Scrapy settings for bet_spider project
#
# For simplicity, this file contains only settings considered important or
# commonly used. You can find more settings consulting the documentation:
#




BOT_NAME = 'bet_spider'

SPIDER_MODULES = ['bet_spider.spiders']
NEWSPIDER_MODULE = 'bet_spider.spiders'

# from fake_useragent import UserAgent
# ua = UserAgent()

# Crawl responsibly by identifying yourself (and your website) on the user-agent
USER_AGENT = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/85.0.4183.102 Safari/537.36'
# USER_AGENT = ua.random
# USER_AGENT = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:80.0) Gecko/20100101 Firefox/80.0'

# Obey robots.txt rules
ROBOTSTXT_OBEY = True

# Configure maximum concurrent requests performed by Scrapy (default: 16)
CONCURRENT_REQUESTS = 32
# CONCURRENT_REQUESTS = 1

# Configure a delay for requests for the same website (default: 0)

# See also autothrottle settings and docs
DOWNLOAD_DELAY = 4
# RANDOMIZE_DOWNLOAD_DELAY = False
# The download delay setting will honor only one of:
CONCURRENT_REQUESTS_PER_DOMAIN = 32
CONCURRENT_REQUESTS_PER_IP = 16

# Browser collection is archived. Disable HTTP(S) downloads and Scrapy cookies.
DOWNLOAD_HANDLERS = {"http": None, "https": None}
COOKIES_ENABLED = False

# Disable Telnet Console (enabled by default)
#TELNETCONSOLE_ENABLED = False

# Override the default request headers:
#DEFAULT_REQUEST_HEADERS = {
#   'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
#   'Accept-Language': 'en',
#}

# Enable or disable spider middlewares

#SPIDER_MIDDLEWARES = {
#    'bet_spider.middlewares.BetSpiderSpiderMiddleware': 543,
#}

# Enable or disable downloader middlewares

#DOWNLOADER_MIDDLEWARES = {
#    'bet_spider.middlewares.BetSpiderDownloaderMiddleware': 543,
#}

# Enable or disable extensions

#EXTENSIONS = {
#    'scrapy.extensions.telnet.TelnetConsole': None,
#}

# Configure item pipelines

# ITEM_PIPELINES = {
#    # 'bet_spider.pipelines.BetSpiderPipeline': 300,
#    'bet_spider.pipelines.SQLlitePipeline': 300
#    # 'bet_spider.pipelines.FilterDuplicate': 100,
# }

# Enable and configure the AutoThrottle extension (disabled by default)

AUTOTHROTTLE_ENABLED = True
# The initial download delay
AUTOTHROTTLE_START_DELAY = 5
# The maximum download delay to be set in case of high latencies
AUTOTHROTTLE_MAX_DELAY = 60
# The average number of requests Scrapy should be sending in parallel to
# each remote server
AUTOTHROTTLE_TARGET_CONCURRENCY = 1.0
# Enable showing throttling stats for every response received:
# AUTOTHROTTLE_DEBUG = False

# Enable and configure HTTP caching (disabled by default)

# HTTPCACHE_ENABLED = True
# HTTPCACHE_EXPIRATION_SECS = 3600
#HTTPCACHE_DIR = 'httpcache'
HTTPCACHE_IGNORE_HTTP_CODES = []
# HTTPCACHE_STORAGE = 'scrapy.extensions.httpcache.FilesystemCacheStorage'



DOWNLOADER_MIDDLEWARES = {
    # 'scrapy.downloadermiddlewares.useragent.UserAgentMiddleware': None,
    # 'demo_crawl.middlewares.UserAgentRotatorMiddleware': 400,
    # 'bet_spider.middlewares.UserAgentRotatorMiddleware': 400,
    # 'scrapy_splash.SplashCookiesMiddleware': 723,
    # 'scrapy_splash.SplashMiddleware': 725,
    'scrapy.downloadermiddlewares.httpcompression.HttpCompressionMiddleware': 810,
}
# SPIDER_MIDDLEWARES = {
#     'scrapy_splash.SplashDeduplicateArgsMiddleware': 100,
# }
#
# DUPEFILTER_CLASS = 'scrapy_splash.SplashAwareDupeFilter'

# HTTPCACHE_STORAGE = 'scrapy_splash.SplashAwareFSCacheStorage'

# import os
# from selenium import webdriver
# from shutil import which
# from selenium.webdriver.common.desired_capabilities import DesiredCapabilities
# SELENIUM_DRIVER_NAME = 'chrome'
# SELENIUM_DRIVER_EXECUTABLE_PATH = which('chromedriver')
# # SELENIUM_DRIVER_ARGUMENTS = ['--headless']  # '--headless' if using chrome instead of firefox
# SELENIUM_DRIVER_ARGUMENTS = []  # '--headless' if using chrome instead of firefox
# # SELENIUM_DRI

SELENIUM_DRIVER_NAME = 'firefox'



SELENIUM_DRIVER_EXECUTABLE_PATH = r"geckodriver.exe"



# SELENIUM_DRIVER_EXECUTABLE_PATH = which('geckodriver')
# SELENIUM_DRIVER_ARGUMENTS = ['-headless'] # '--headless' if using chrome instead of firefox
SELENIUM_DRIVER_ARGUMENTS = [] # '--headless' if using chrome instead of firefox





# chrome
# SELENIUM_DRIVER_ARGUMENTS=[]# '--headless' if using chrome

# instead
# of firefox



# CLOSESPIDER_TIMEOUT = 0

# Default: 10
# REACTOR_THREADPOOL_MAXSIZE

FEED = 'json'
FEED_EXPORT_ENCODING = 'utf-8'

