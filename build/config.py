"""Site-wide settings for OkinawaIslandGuide.com."""

SITE_NAME = "Okinawa Island Guide"
SITE_URL = "https://okinawaislandguide.com"
SITE_TAGLINE = "A practical, up-to-date travel guide to Okinawa and its islands"
LANG = "en-CA"

# While False, every page is noindex and the home page says the full guide is coming.
# Flip to True at launch (and resubmit the sitemap in Search Console).
SITE_LIVE = False

# Main navigation, in reading order: (path, label)
NAV = [
    ("/plan/", "Plan your trip"),
    ("/okinawa-main-island/", "Main island"),
    ("/islands/", "Islands"),
    ("/things-to-do/", "Things to do"),
    ("/where-to-stay/", "Where to stay"),
]

# Section labels used in breadcrumbs: first path segment -> (label, path)
SECTIONS = {
    "plan": ("Plan your trip", "/plan/"),
    "naha": ("Main island", "/okinawa-main-island/"),
    "north": ("Main island", "/okinawa-main-island/"),
    "central": ("Main island", "/okinawa-main-island/"),
    "south": ("Main island", "/okinawa-main-island/"),
    "onna": ("Main island", "/okinawa-main-island/"),
    "islands": ("Islands", "/islands/"),
    "things-to-do": ("Things to do", "/things-to-do/"),
    "where-to-stay": ("Where to stay", "/where-to-stay/"),
}
