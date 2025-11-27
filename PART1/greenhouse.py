# Student name : Abdulaziz Abdulelah Muhanna Almuhanna
# Section: Part1

"""Greenhouse class.

The greenhouse stores bunches of roses, daisies and greenery.
It knows its own capacity, the monthly depreciation rate for
each flower type, and how much it costs to keep flowers in stock.
"""

import math


class Greenhouse:
    """Tracks flower stock levels and greenhouse costs."""

    # capacities (bunches)
    MAX_ROSES = 200
    MAX_DAISIES = 250
    MAX_GREENERY = 400

    # depreciation rates per month
    DEP_ROSES = 0.40
    DEP_DAISIES = 0.15
    DEP_GREENERY = 0.05

    # monthly greenhouse costs per bunch in stock
    COST_ROSES = 1.50
    COST_DAISIES = 0.80
    COST_GREENERY = 0.20

    def __init__(self):
        """Start the greenhouse full at the beginning of the game."""
        self.roses = self.MAX_ROSES
        self.daisies = self.MAX_DAISIES
        self.greenery = self.MAX_GREENERY

    def apply_depreciation(self):
        """Apply monthly depreciation to any leftover stock.

        The number of bunches lost is rounded up (ceiling)
        """
        self.roses = math.ceil(self.roses * (1.0 - self.DEP_ROSES))
        self.daisies = math.ceil(self.daisies * (1.0 - self.DEP_DAISIES))
        self.greenery = math.ceil(self.greenery * (1.0 - self.DEP_GREENERY))

    def monthly_greenhouse_cost(self):
        """Return the greenhouse cost for the current stock.

        This should be called after bouquets have been made for the
        month but before depreciation is applied.
        """
        return (
            self.roses * self.COST_ROSES
            + self.daisies * self.COST_DAISIES
            + self.greenery * self.COST_GREENERY
        )

    def can_make(self, bouquet, qty):
        """Return True if we have enough stock to make qty bouquets."""
        need_roses = bouquet.roses * qty
        need_daisies = bouquet.daisies * qty
        need_greenery = bouquet.greenery * qty

        if need_roses > self.roses:
            return False
        if need_daisies > self.daisies:
            return False
        if need_greenery > self.greenery:
            return False
        return True

    def use_flowers(self, bouquet, qty):
        """Remove flowers from stock for the bouquets we have made."""
        self.roses -= bouquet.roses * qty
        self.daisies -= bouquet.daisies * qty
        self.greenery -= bouquet.greenery * qty

    def missing_to_full(self):
        """Return how many bunches are needed to fill the greenhouse."""
        need_roses = self.MAX_ROSES - self.roses
        need_daisies = self.MAX_DAISIES - self.daisies
        need_greenery = self.MAX_GREENERY - self.greenery
        return need_roses, need_daisies, need_greenery
