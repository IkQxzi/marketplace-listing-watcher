from datetime import datetime

from marketplace_listing_watcher.api.listings import Listing

EXAMPLE_LISTING_ARGS = {
    "title": "Some title",
    "item_id": "some id",
    "buying_options": ["FIXED_PRICE"],
    "has_coupons": False,
    "condition": "NEW",
    "conditionId": 1000,
    "itemOriginDate": datetime.now().isoformat(),
    "itemCreationDate": datetime.now().isoformat(),
    "href": "https://example.com",
    "web_url": "https://example.com",
    "seller": {
        "username": "some dodgy seller",
        "feedbackPercentage": 100,
        "feedbackScore": 10_000,
    },
    "retrieval_timestamp": datetime.now(),
    "shipping_price": 10,
    "price": 100,
    "itemLocation": {"country": "GB"},
    "priority_listing": False,
}

EXAMPLE_LISTING = Listing(**EXAMPLE_LISTING_ARGS)
