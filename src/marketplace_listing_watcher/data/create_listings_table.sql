pragma foreign_keys = on;
.mode box;

begin;

-- Does not do super-strict type validation;
-- that is the job of Pydantic
create table Listings(
    item_id text primary key not null,
    title text not null,

    -- Prices (null means not present, not 0)
    price float default null,
    bid_price float default null,
    shipping_price float default null,

    -- Buying types (bool)
    fixed_price integer default 0,
    auction integer default 0,
    best_offer integer default 0,
    classified_ad integer default 0,

    has_coupons integer default 0,
    priority_listing integer default 0,

    -- Condition
    condition text not null,
    condition_id integer not null,

    -- Stored as ISO8601 strings ("YYYY-MM-DD HH:MM:SS")
    origin_timestamp text not null,
    creation_timestamp text not null,
    retrieval_timestamp text not null,

    -- URLs
    href text not null,
    web_url text not null,

    year_feedback_percentage float default null,
    feedback_score float not null,
    account_type text not null, -- "BUSINESS"/"INDIVIDUAL"

    postcode text default null,
    country_code text not null,

    -- Bool checks
    check (fixed_price between 0 and 1),
    check (auction between 0 and 1),
    check (best_offer between 0 and 1),
    check (classified_ad between 0 and 1),
    check (has_coupons between 0 and 1),
    check (priority_listing between 0 and 1),

    check (account_type in('BUSINESS', 'INDIVIDUAL'))

);

commit;