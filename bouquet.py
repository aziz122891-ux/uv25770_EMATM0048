# Student name: Abdulaziz Abdulelah Muhanna Almuhanna
# section: PART1

###Bouquet data class.

"""This module stores small class that stores information
about one bouquet type: how many bunches of each flower it uses,
how long it takes to prepare, the price, and the monthly demand.
"""


class Bouquet:
    """ container for 1 bouquet type."""

    def __init__(self, name, greenery, roses, daisies,
                 prep_minutes, price, max_demand):
        """Create a new bouquet description.

        Parameters
        ----------
        name : str
            Name shown to the user.
        greenery : int
            Bunches of greenery needed for one bouquet.
        roses : int
            Bunches of roses needed for one bouquet.
        daisies : int
            Bunches of daisies needed for one bouquet.
        prep_minutes : int
            Minutes of work needed for one bouquet.
        price : float
            Selling price of one bouquet.
        max_demand : int
            Maximum number of bouquets customers want per month.
        """
        self.name = name
        self.greenery = greenery
        self.roses = roses
        self.daisies = daisies
        self.prep_minutes = prep_minutes
        self.price = price
        self.max_demand = max_demand
