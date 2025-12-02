# Name : Abdulaziz Abdulelah Muhanna Almuhanna
# Section : PART 1

"""Core flower shop logic.

This module defines the FlowerShop class which keeps track of the
overall state of the shop: cash, staff, greenhouse and bouquet
information.  It does not handle any user input directly.
"""

from florist import Florist
from greenhouse import Greenhouse
from config import BOUQUETS, VENDORS, RENT_PER_MONTH


class FlowerShop:
    """Main model of the flower shop."""

    MIN_FLORISTS = 1
    MAX_FLORISTS = 4

    def __init__(self, starting_cash):
        """Create a new shop with the given starting cash."""
        self.cash = starting_cash
        self.greenhouse = Greenhouse()
        self.bouquets = BOUQUETS
        self.vendors = VENDORS
        # start with no florists; main() will force the player to hire at least one
        self.florists = []

    
    # Helper methods about staff and labour
   # ------------------------------------------------------------------#

    def total_labour_minutes(self):
        """Return the total bouquet-making minutes available this month."""
        return len(self.florists) * Florist.MONTHLY_HOURS * 60

    def total_wages(self):
        """Return the sum of all florist wages for the month."""
        total = 0.0
        for florist in self.florists:
            total = total + florist.monthly_cost()
        return total

    def hire_florist(self, name, speciality=None):
        """Hire a new florist if possible.

        A maximum of four florists can work in the shop.
        """
        if len(self.florists) >= self.MAX_FLORISTS:
            print("Cannot hire more florists (maximum reached).")
            return

        # don't allow the same name twice
        for florist in self.florists:
            if florist.name == name:
                print("A florist with this name already exists.")
                return

        self.florists.append(Florist(name, speciality))
        print("Florist", name, "hired.")

    def fire_florist(self, name):
        """Remove a florist by name, keeping at least one florist employed."""
        if len(self.florists) <= self.MIN_FLORISTS:
            print("Cannot fire any more staff. At least one florist must be exist.")
            return

        remaining = []
        removed = False
        for florist in self.florists:
            if florist.name == name and not removed:
                removed = True
            else:
                remaining.append(florist)

        if removed:
            self.florists = remaining
            print("Florist", name, "removed.")
        else:
            print("No florist with that name was found.")

    
    # Stock and planning
    # ------------------------------------------------------------------#

    def restock(self, vendor_for_roses, vendor_for_daisies, vendor_for_greenery):
        """Restock the greenhouse back to full capacity.

        Vendors are chosen separately for roses, daisies and greenery.
        The method subtracts the cost from the shop's cash and returns
        the total restock cost.
        """
        need_roses, need_daisies, need_greenery = self.greenhouse.missing_to_full()

        cost = 0.0

        if need_roses > 0:
            price = self.vendors[vendor_for_roses]["roses"]
            cost = cost + need_roses * price

        if need_daisies > 0:
            price = self.vendors[vendor_for_daisies]["daisies"]
            cost = cost + need_daisies * price

        if need_greenery > 0:
            price = self.vendors[vendor_for_greenery]["greenery"]
            cost = cost + need_greenery * price

        self.cash = self.cash - cost

        # after buying, fill to max
        self.greenhouse.roses = self.greenhouse.MAX_ROSES
        self.greenhouse.daisies = self.greenhouse.MAX_DAISIES
        self.greenhouse.greenery = self.greenhouse.MAX_GREENERY

        return cost

    def calculate_required_minutes(self, plan):
        """Return estimated labour minutes needed for the whole plan.

        If any florist specialises in a bouquet, that bouquet type is
        assumed to take half the natural time.
        """
        total = 0
        for bouquet_name, qty in plan.items():
            bouquet = self.bouquets[bouquet_name]
            # check if any florist has this speciality
            has_specialist = False
            for florist in self.florists:
                if florist.speciality == bouquet_name:
                    has_specialist = True
                    break

            if has_specialist:
                # specialist: half the natural prep time
                minutes_per = int(round(bouquet.prep_minutes / 2.0))

            elif self.florists:
                # use the fastest florist for this bouquet
                minutes_per = min(
                    florist.minutes_for_bouquet(bouquet)
                    for florist in self.florists
                )
            else:
                # fallback: no florists (should not normally happen)
                minutes_per = bouquet.prep_minutes

            total += minutes_per * qty

        return total
    def check_plan_feasible(self, plan):
        """Check whether a plan respects stock and labour constraints.

        Returns
        -------
        (ok, message) : (bool, str)
            ok is True if the plan is possible with the current
            greenhouse stock and florist staff.  If ok is False then
            message contains a short explanation that can be shown to
            the user.
        """
        # work out how many bunches we would need in total
        roses_needed = 0
        daisies_needed = 0
        greenery_needed = 0

        for bouquet_name in plan:
            qty = plan[bouquet_name]
            bouquet = self.bouquets[bouquet_name]
            roses_needed = roses_needed + bouquet.roses * qty
            daisies_needed = daisies_needed + bouquet.daisies * qty
            greenery_needed = greenery_needed + bouquet.greenery * qty

        if roses_needed > self.greenhouse.roses:
            return False, "not enough roses in stock for that plan."
        if daisies_needed > self.greenhouse.daisies:
            return False, "not enough daisies in stock for that plan."
        if greenery_needed > self.greenhouse.greenery:
            return False, "not enough greenery in stock for that plan."

        required_minutes = self.calculate_required_minutes(plan)
        available_minutes = self.total_labour_minutes()

        if required_minutes > available_minutes:
            return False, "not enough florist labour minutes for that plan."

        return True, ""

    
    # Main monthly simulation
    # ------------------------------------------------------------------#

    def run_month(self, plan, vendor_choices):
        """Run one month of the simulation.

        The plan is a dictionary mapping bouquet names to quantities.  
        It is provided after passing the necessary demand, stock, and labour checks.

        vendor_choices is a dictionary with keys "roses", "daisies", and "greenery",
        and each value is the name of the selected vendor.
        """

        start_cash = self.cash

        # 1) make bouquets and earn revenue
        revenue = 0.0
        for bouquet_name in plan:
            qty = plan[bouquet_name]
            if qty <= 0:
                continue

            bouquet = self.bouquets[bouquet_name]
            if not self.greenhouse.can_make(bouquet, qty):
                # This should not happen if the plan was checked,
                # but we guard against it so the program does not crash.
                print("Warning: plan could not be fully made for", bouquet_name)
                continue

            self.greenhouse.use_flowers(bouquet, qty)
            revenue = revenue + bouquet.price * qty

        self.cash = self.cash + revenue

        # 2) pay wages, rent and greenhouse costs (based on stock AFTER selling
        #    bouquets but BEFORE depreciation is applied)
        wages = self.total_wages()
        rent = RENT_PER_MONTH
        greenhouse_cost = self.greenhouse.monthly_greenhouse_cost()

        self.cash = self.cash - wages
        self.cash = self.cash - rent
        self.cash = self.cash - greenhouse_cost

        # 3) apply depreciation to any stock left at the end of the month
        self.greenhouse.apply_depreciation()

        roses_after_dep = self.greenhouse.roses
        daisies_after_dep = self.greenhouse.daisies
        greenery_after_dep = self.greenhouse.greenery

        # cash before restocking is the "end of month" balance that we print
        cash_before_restock = self.cash

        # 4) restock back to full using the chosen vendors
        restock_cost = self.restock(
            vendor_choices["roses"],
            vendor_choices["daisies"],
            vendor_choices["greenery"],
        )

        # 5) profit is the difference between revenue and all outgoings
        profit = revenue - (wages + rent + greenhouse_cost + restock_cost)

        summary = {
            "plan": plan,
            "start_cash": round(start_cash, 2),
            "revenue": round(revenue, 2),
            "wages": round(wages, 2),
            "rent": round(rent, 2),
            "greenhouse_cost": round(greenhouse_cost, 2),
            "restock_cost": round(restock_cost, 2),
            "profit": round(profit, 2),
            
            # cash just before replenishing the greenhouse,
            
            "cash_end": round(cash_before_restock, 2),
            # stock levels after depreciation but before restocking
            "roses": roses_after_dep,
            "daisies": daisies_after_dep,
            "greenery": greenery_after_dep,
        }
        return summary

    def is_bankrupt(self):
        """Return True if the shop has run out of cash."""
        return self.cash < 0
