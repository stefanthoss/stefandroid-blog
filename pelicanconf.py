"""Local preview settings. publishconf.py extends these for the deployed site."""

SITENAME = "Stefandroid Blog"
SITESUBTITLE = "Self-hosting, home automation, privacy"
DESCRIPTION = (
    "This is Stefan's tech blog - focusing on self-hosting, home automation, privacy, "
    "and building homelabs. Sharing experiences, tips, and tutorials on these topics."
)
AUTHOR = "Stefan Thoss"
TIMEZONE = "UTC"
OG_LOCALE = "en_US"

SITEURL = "http://localhost:8000"

PATH = "content"
OUTPUT_PATH = "output"
DELETE_OUTPUT_DIRECTORY = False
STATIC_PATHS = ["assets", "CNAME", "LICENSE", "favicon.ico", "robots.txt"]
IGNORE_FILES = ["*.drawio"]

THEME = "themes/svbhack"
THEME_TEMPLATES_OVERRIDES = ["templates"]
# Upstream renders the logo at 64px, which the 48px box then shrinks.
USER_LOGO_URL = "/favicon.ico"
USE_GENERIC_FONT_FAMILIES = True

PLUGINS = [
    "pelican.plugins.yaml_metadata",
    "pelican.plugins.sitemap",
]

# Frozen: Remark42 keys threads on these URLs.
FILENAME_METADATA = r"(?P<date>\d{4}-\d{2}-\d{2})-(?P<slug>.*)"
ARTICLE_URL = "{date:%Y}/{date:%m}/{date:%d}/{slug}.html"
ARTICLE_SAVE_AS = "{date:%Y}/{date:%m}/{date:%d}/{slug}.html"
PAGE_URL = "{slug}.html"
PAGE_SAVE_AS = "{slug}.html"

WITH_FUTURE_DATES = False

FEED_ALL_ATOM = "feed.xml"
FEED_MAX_ITEMS = 10
CATEGORY_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None
TRANSLATION_FEED_ATOM = None
TRANSLATION_FEED_RSS = None

SITEMAP = {"format": "xml", "exclude": ["404.html"]}

# Read by templates/modules; unset services render nothing.
GOOGLE_SITE_VERIFICATION = "IfD8jtnHx4mJpYOmj73jbGqeMSrR8K9C5AIUW6p0Uzs"
CONTENT_SECURITY_POLICY = "base-uri 'self'; default-src 'self' 'unsafe-inline' *.stefandroid.com;"
PLAUSIBLE_DOMAIN = "blog.stefandroid.com"
PLAUSIBLE_SCRIPT_URL = "https://stats.stefandroid.com/js/plausible.js"
REMARK42_URL = "https://remark.stefandroid.com"
REMARK42_SITE_ID = "STEFANDROID_BLOG"
REMARK42_THEME = "light"
REMARK42_LOCALE = "en"
REMARK42_SHOW_EMAIL_SUBSCRIPTION = False
REMARK42_LAST_COMMENTS_MAX = 50

MENUITEMS = (("About", "/about.html"),)
DISPLAY_PAGES_ON_MENU = False
DISPLAY_CATEGORIES_ON_MENU = True
USE_FOLDER_AS_CATEGORY = False
DEFAULT_CATEGORY = "Posts"

DEFAULT_LANG = "en"

# Pelican's defaults plus heading ids, so #fragment links to post sections keep working
MARKDOWN = {
    "extension_configs": {
        "markdown.extensions.extra": {},
        "markdown.extensions.codehilite": {"css_class": "highlight"},
        "markdown.extensions.meta": {},
        "markdown.extensions.smarty": {"smart_dashes": False, "smart_ellipses": False},
        "markdown.extensions.toc": {},
    },
    "output_format": "html5",
}

SUMMARY_MAX_PARAGRAPHS = 1
SUMMARY_MAX_LENGTH = None
