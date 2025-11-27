# Student name : Abdulaziz Abdulelah Muhanna Almuhanna
# Section : PART1


### Florist class.
"""
A florist represents one employee of the flower shop.  Each
florist has a name, an optional speciality bouquet, and a fixed
monthly number of working hours.
"""


class Florist:
    """Represents one florist working in the shop."""

    # each florist works 80 hours per month at a fixed rate
    HOURLY_RATE = 15.50
    MONTHLY_HOURS = 80

    def __init__(self, name, speciality=None):
        """Create a new florist.

        Parameters
        ----------
        name : str
            The florist's name.
        speciality : str or None
            Name of the bouquet this florist specialises in.
        """
        self.name = name
        self.speciality = speciality   

    def monthly_cost(self):
        """Return the monthly wage cost for this florist."""
        return self.HOURLY_RATE * self.MONTHLY_HOURS

    def minutes_for_bouquet(self, bouquet):
        """Return minutes this florist needs for one bouquet.

        If the florist is specialised in this bouquet type then the
        time is halved (rounded to the nearest whole minute).
        """
        if self.speciality == bouquet.name:
            return int(round(bouquet.prep_minutes / 2.0))
        return bouquet.prep_minutes
