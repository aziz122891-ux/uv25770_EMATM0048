# Name : Abdulaziz Abdulelah Muhanna Almuhanna
# Section : PART 1

"""
Configuration values for the flower shop simulation.

This module defines the bouquet types, vendor prices, STARTING_CASH and RENT_PER_MONTH.
"""

from bouquet import Bouquet


# The three bouquet specification :
# - quantities are in bunches
# - prep_minutes is the time to prepare 1 bouquet
# - price is what the shop charges the customer
# - max_demand is the monthly demand for that bouquet

FERN = Bouquet(
    name="Fern-tastic",
    greenery=4,
    roses=0,
    daisies=2,
    prep_minutes=20,
    price=18.50,
    max_demand=175,
)

BE_LEAF = Bouquet(
    name="Be-Leaf in Yourself",
    greenery=2,
    roses=1,
    daisies=3,
    prep_minutes=30,
    price=17.75,
    max_demand=100,
)

ROSE_OCCASION = Bouquet(
    name="You Rose to the Occasion",
    greenery=2,
    roses=4,
    daisies=2,
    prep_minutes=45,
    price=32.50,
    max_demand=250,
)

BOUQUETS = {
    "Fern-tastic": FERN,
    "Be-Leaf in Yourself": BE_LEAF,
    "You Rose to the Occasion": ROSE_OCCASION,
}

# --- Supplier price information ---------------------------------------------

# Prices are per bunch.
VENDORS = {
    "Evergreen Essentials": {
        "roses": 2.80,
        "daisies": 1.50,
        "greenery": 0.95,
    },
    "FloraGrow Distributors": {
        "roses": 1.60,
        "daisies": 1.20,
        "greenery": 1.80,
    },
}

# financial constants ---------------------------------------------

STARTING_CASH = 7500.0
RENT_PER_MONTH = 800.0
