# Name : Abdulaziz Abdulelah Muhanna Almuhanna
# Section : PART 1

"""Main script for the flower shop simulation.

It creates the necessary objects, asks the user for input, and prints
the results for each simulated month.
"""

from shop import FlowerShop
from config import STARTING_CASH, BOUQUETS, VENDORS


def read_int(prompt, default=None):
    """Read an integer from the keyboard with error handling.

    If the user presses enter and a default is supplied, the default
    value is returned.  Otherwise the user is re-prompted until a
    valid whole number is entered.
    """
    text = input(prompt).strip()
    if text == "" and default is not None:
        return default
    while True:
        try:
            value = int(text)
            return value
        except ValueError:
            print("Please enter a whole number.")
            text = input(prompt).strip()


def show_vendor_prices():
    """Print the price table for all vendors."""
    print("\nSupplier price information:")
    for name, prices in VENDORS.items():
        print(name + ":")
        print("  Roses per bunch:", prices["roses"])
        print("  Daisies per bunch:", prices["daisies"])
        print("  Greenery per bunch:", prices["greenery"])
    print()


def choose_vendor_for_flower(flower_name):
    """Ask the user which vendor to use for one flower type.

    I Use the 0 / 1 / i style .
    """
    while True:
        print(
            "Do you want to purchase",
            flower_name,
            "from Evergreen Essentials (0), or FloraGrow Distributors (1)?",
        )
        print("Press (i) if you would like to see price information from either supplier.")
        choice = input("Input: ").strip().lower()

        if choice == "i":
            show_vendor_prices()
        elif choice == "0":
            return "Evergreen Essentials"
        elif choice == "1":
            return "FloraGrow Distributors"
        else:
            print("Please enter 0, 1 or i.")


def show_current_staff(shop):
    """Print the current staff list, including any specialities."""
    print("Current number of florists:", len(shop.florists))
    if len(shop.florists) == 0:
        print("Current staff: []")
    else:
        print("Current staff:")
        for florist in shop.florists:
            if florist.speciality:
                print(" -", florist.name, "(speciality:", florist.speciality + ")")
            else:
                print(" -", florist.name, "(no speciality)")


def handle_staff_changes(shop):
    """Let the owner hire and fire florists for this month."""
    show_current_staff(shop)

    # Hiring step -------------------------------------------------------
    while True:
        hire_count = read_int("How many florists would you like to hire? : ", default=0)
        if hire_count < 0:
            print("Please enter zero or a positive number.")
        else:
            break

    for _ in range(hire_count):
        if len(shop.florists) >= shop.MAX_FLORISTS:
            print("You already have the maximum of", shop.MAX_FLORISTS, "florists.")
            break

        name = input("Please input florist name (one at a time): ").strip()
        while name == "":
            print("Name cannot be empty.")
            name = input("Please input florist name (one at a time): ").strip()

        # Ask whether the florist has a speciality bouquet.
        speciality = None
        while True:
            answer = input(
                "Does this florist have a speciality bouquet? (y/n): "
            ).strip().lower()
            if answer in ("y", "yes"):
                print("Available bouquet types:")
                for bouquet_name in BOUQUETS.keys():
                    print(" -", bouquet_name)
                chosen = input(
                    "Please type the bouquet name for their speciality: "
                ).strip()
                if chosen in BOUQUETS:
                    speciality = chosen
                    break
                else:
                    print("Please type one of the bouquet names shown above.")
            elif answer in ("n", "no"):
                speciality = None
                break
            else:
                print("Please answer with 'y' or 'n' only.")

        shop.hire_florist(name, speciality)

    # Firing step -------------------------------------------------------
    if len(shop.florists) > shop.MIN_FLORISTS:
        max_can_fire = len(shop.florists) - shop.MIN_FLORISTS
        while True:
            fire_count = read_int(
                "How many florists would you like to fire? (0 for none): ", default=0
            )
            if fire_count < 0:
                print("Please enter zero or a positive number.")
            elif fire_count > max_can_fire:
                print("You can fire at most", max_can_fire, "florist(s) this month.")
            else:
                break

        for _ in range(fire_count):
            show_current_staff(shop)
            name = input("Please type the name of the florist to remove: ").strip()
            shop.fire_florist(name)
    else:
        if len(shop.florists) == 0:
            # No message here; the minimum rule is handled below.
            pass
        else:
            print("You currently have the minimum number of florists and cannot fire anyone.")

    # Enforce the minimum-one-florist rule -----------------------------
    while len(shop.florists) < shop.MIN_FLORISTS:
        print("The shop must employ at least one florist.")
        name = input("Please input a florist name: ").strip()
        while name == "":
            print("Name cannot be empty.")
            name = input("Please input a florist name: ").strip()
        shop.hire_florist(name, speciality=None)

    print()
    show_current_staff(shop)
    print()


def get_valid_plan(shop):
    """Prompt the user for a sales plan that meets all constraints.

    The function keeps asking until the plan respects demand limits,
    available supplies, and available labour minutes.
    """
    while True:
        print("How much of each bouquet would you like to sell?")
        plan = {}

        for name, bouquet in BOUQUETS.items():
            while True:
                qty = read_int(name + ": ", default=0)
                if qty < 0:
                    print("Please enter zero or a positive number.")
                elif qty > bouquet.max_demand:
                    print("This exceeds the demand for this bouquet.")
                else:
                    plan[name] = qty
                    break

        ok, message = shop.check_plan_feasible(plan)
        if ok:
            return plan

        print("That plan is not possible -", message)
        print("Please enter the quantities again.\n")


def main():
    """Run the complete flower shop simulation."""
    print("---------------------------------------------------------------")
    print("Welcome to the FlowerShop Simulator!")
    print("---------------------------------------------------------------")

    # Ask for number of months; require a positive integer and do not allow empty input.
    while True:
        months_text = input(
            "How many months would you like to run the game for?: "
        ).strip()
        if months_text == "":
            print("Empty input is not allowed. Please enter a number.")
            continue
        try:
            months = int(months_text)
            if months <= 0:
                print("Please enter a number greater than zero.")
                continue
            break
        except ValueError:
            print("Please enter a whole number.")

    shop = FlowerShop(STARTING_CASH)

    for month in range(1, months + 1):
        print("Month:", month)
        print(
            "Before the month starts, there are some owner actions for you to carry out."
        )
        print("First review the number of staff, then decide how many bouquets to sell.")
        print()

        # let the owner hire and fire staff for this month
        handle_staff_changes(shop)

        # by here we are guaranteed to have at least one florist
        plan = get_valid_plan(shop)

        print("----------------------------------------")
        print("Month in progress...")
        print("----------------------------------------")

        # vendor choices using 0/1/i style
        roses_vendor = choose_vendor_for_flower("roses")
        daisies_vendor = choose_vendor_for_flower("daisies")
        greenery_vendor = choose_vendor_for_flower("greenery")

        vendor_choices = {
            "roses": roses_vendor,
            "daisies": daisies_vendor,
            "greenery": greenery_vendor,
        }

        summary = shop.run_month(plan, vendor_choices)

        print("End of month calculations: ")
        print("Cash Balance, Month Start: £" + str(summary["start_cash"]))
        print("Income: £", summary["revenue"])
        print("Outgoings:")
        print("Employee costs: £", summary["wages"])
        print("Greenhouse costs: £", summary["greenhouse_cost"])
        print("Rent: £", summary["rent"])

        print("Current shop status:")
        show_current_staff(shop)
        print("Greenhouse quantity: ")
        print("Roses:", float(summary["roses"]))
        print("Daisy:", float(summary["daisies"]))
        print("Greenery:", float(summary["greenery"]))

        print("The greenhouse has spare capacity and needs to be restocked...")
        print("+ Flower restock costs: £" + str(summary["restock_cost"]))
        print("End of month Cash Balance: £" + str(summary["cash_end"]))
        print()

        if shop.is_bankrupt():
            print("The shop is bankrupt. Simulation stops.")
            break

    print("***********************************************************************")
    print("Congratulations! You have completed the simulation!")


if __name__ == "__main__":
    main()
