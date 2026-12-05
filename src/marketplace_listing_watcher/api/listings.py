"""
Handling listings from Browse API and related functions.
e.g. cleaning raw API response into clean listing objects.
For now, is quite minimal, only enough to run the API loop.
"""

from __future__ import annotations

from datetime import datetime
from typing import Annotated, Literal, Self

from pydantic import (
    AliasPath,
    BaseModel,
    ConfigDict,
    Field,
    HttpUrl,
    ValidationError,
    computed_field,
    field_serializer,
    field_validator,
    model_validator,
)
from pydantic.alias_generators import to_camel

from marketplace_listing_watcher.api.constants import ConditionId
from marketplace_listing_watcher.core.types import (
    CountryCode,
    Percentage,
    Price,
    buyingOption,
)


# TODO: possibly allow CamelCase instantiation
class Listing(BaseModel):
    """
    Class for an individual listing.\n
    Search Endpoint gives price after discounts (will implement marketing_info for original price).\n
    Note that a list of category names is omitted,
    as this may be implemented as a separate mapping somewhere else.\n
    """

    # So classes defined lower in file can be type-hinted to
    model_config = ConfigDict(
        defer_build=True,
        alias_generator=to_camel,
        validate_by_name=True,
        validate_by_alias=True,
        extra="ignore",
    )

    # ---------- IDs/Name ----------
    title: str
    item_id: str

    # ---------- Price/Purchasing ----------
    # TODO: implement conversion to GBP always
    price: Annotated[
        Price | None, Field(validation_alias=AliasPath("price", "value"))
    ] = None  # After discounts, can be either this or bid price

    bid_price: Annotated[
        Price | None, Field(validation_alias=AliasPath("currentBidPrice", "value"))
    ] = None

    shipping_price: Annotated[
        Price | None,
        Field(
            validation_alias=AliasPath("shippingOptions", 0, "shippingCost", "value")
        ),
    ] = None
    """None for collection-only items"""

    buying_options: list[buyingOption]
    has_coupons: Annotated[bool, Field(validation_alias=AliasPath("availableCoupons"))]
    priority_listing: bool
    """If item is sponsored/promoted."""

    # ---------- Condition ----------
    condition: str
    """Conditions from the API response do not match the ones valid in request headers."""
    condition_id: ConditionId

    # ---------- Timestamps ----------
    retrieval_timestamp: datetime
    """When item was retrieved from API."""
    origin_timestamp: Annotated[
        datetime, Field(validation_alias=AliasPath("itemOriginDate"))
    ]
    """When when item was first listed."""
    creation_timestamp: Annotated[
        datetime, Field(validation_alias=AliasPath("itemCreationDate"))
    ]
    """When when item was latest listed (e.g. relisted)."""

    # ---------- URL ----------
    web_url: Annotated[HttpUrl, Field(validation_alias=AliasPath("itemWebUrl"))]

    # ---------- Location ----------
    country_code: Annotated[
        CountryCode, Field(validation_alias=AliasPath("itemLocation", "country"))
    ]

    # ---------- Feedback & Seller ----------
    feedback_score: Annotated[
        int, Field(ge=0, validation_alias=AliasPath("seller", "feedbackScore"))
    ]  # Have no idea what the scale of this is yet

    year_feedback_percentage: Annotated[
        Percentage | None,
        Field(validation_alias=AliasPath("seller", "feedbackPercentage")),
    ]
    """
    Feedback percentage of feedback received this year.
    None when seller has no feedback this year.
    """

    seller_type: Annotated[
        Literal["BUSINESS", "INDIVIDUAL"] | None,
        Field(validation_alias=AliasPath("seller", "sellerAccountType")),
    ] = None

    @computed_field
    @property
    def total_price(self) -> Price | None:
        """Total Buy-It-Now price. See total_bid_price for auctions."""
        total = None

        if self.price:
            total = self.price
            total = total + (self.shipping_price or 0)
        return total

    @computed_field
    @property
    def total_bid_price(self) -> Price | None:
        """Total auction price. See total_price for fixed-price listings."""
        total = None

        if self.bid_price:
            total = self.bid_price
            total = total + (self.shipping_price or 0)
        return total

    @field_validator("year_feedback_percentage", mode="after")
    @classmethod
    def convert_zero_feedback_percentage_to_none(
        cls, v: Percentage | None
    ) -> Percentage | None:
        if v and v == 0:
            return None

        return v

    @field_validator("condition_id", mode="before")
    @classmethod
    def convert_condition_id_to_int(cls, v: str) -> int:
        return int(v)

    @field_validator("web_url")
    @classmethod
    def shorten_web_url(cls, v: HttpUrl) -> HttpUrl:
        str_v = str(v)
        if "&" in str_v:
            return HttpUrl(str_v[: str_v.index("?")])

        return v

    @field_validator("creation_timestamp", "origin_timestamp", mode="before")
    @classmethod
    def str_to_datetime(cls, v: str) -> datetime:
        return datetime.fromisoformat(v)

    @field_serializer(
        "creation_timestamp", "origin_timestamp", "retrieval_timestamp", mode="plain"
    )
    def datetime_to_str(self, v: datetime) -> str:
        return datetime.isoformat(v)

    @field_serializer("web_url", mode="plain")
    def convert_http_url_to_str(self, v: HttpUrl) -> str:
        return str(v)

    @model_validator(mode="after")
    def ensure_price(self) -> Self:
        """Ensure either bid price or fixed price are present."""

        if not (self.price or self.bid_price):
            raise ValueError("Both price and bid price not present!")

        return self


def create_listings(
    item_summaries: list[dict], retrieval_timestamp: datetime
) -> list[Listing]:

    listings = []
    for listing_args in item_summaries:
        try:
            listing = Listing.model_validate(
                {**listing_args, "retrieval_timestamp": retrieval_timestamp}
            )
            listings.append(listing)
        except ValidationError:
            breakpoint()
            raise

    return listings

    # return [
    #     Listing.model_validate({**listing, "retrieval_timestamp": retrieval_timestamp})
    #     for listing in listing_params
    # ]


def sort_listings(listings: list[Listing]) -> None:
    """Sort a list of Listing objects in place, oldest to newest."""

    listings.sort(key=lambda listing: listing.origin_timestamp)
