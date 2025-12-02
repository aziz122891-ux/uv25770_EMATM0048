# Student name: Abdulaziz Abdulelah Muhanna Almuhanna
# Section : Part 1 and 2


# FlowerShop Simulator  Part 1 

This is a text-based simulator for a flower shop.The program runs in the terminal and uses only standard Python. You can hire florists, set how many bouquets to sell, choose suppliers, and then see the month’s results.

The main idea is to practise object-oriented design. I split the code into separate files so each part has its own place. The `main.py` file handles user input and output. The `FlowerShop` class does most of the calculations. Other classes contains data like flowers, bouquets, and employees.

---

## Files and roles

### `main.py`
This is the entry point. It prints the welcome banner, asks how many months to run, and then loops month by month. Before each month, it shows the current number of florists, lets you hire by name, and asks how many of each bouquet to sell. If you type a number above demand, it warns you and asks again. It also asks you to pick suppliers using `0`, `1`, or `i` to see prices. After the month runs, it prints a summary: start cash, income, outgoings (wages, greenhouse, rent), stock left, restock cost, and end cash. The goal was to keep this file focused on  interaction and not on business logic.

### `shop.py`
This file defines the `FlowerShop` class. It holds the shop’s state:
- current `cash`
- a `Greenhouse` instance for stock levels and greenhouse costs
- a list of `Florist` objects (the staff)
- bouquet information and vendor price data (loaded from `config.py`)

Important methods:
- `total_labour_minutes()` — total minutes of work available (80 hours × 60 per florist).
- `total_wages()` — adds up monthly wages for all florists.
- `hire_florist(name, speciality=None)` and `fire_florist(name)` —  staff changes with limits (at least one florist must remain; no duplicate names; max four).
- `calculate_required_minutes(plan)` — estimates total minutes to build the user’s plan. If any florist’s speciality matches a bouquet, the time for that bouquet is halved to reflect experience.
- `restock(vendor_for_roses, vendor_for_daisies, vendor_for_greenery)` — refills the greenhouse back to maximum capacity and subtracts the cost from cash based on chosen vendors.

- `run_month(plan, vendor_choices)` — runs the month:
  1) apply depreciation to stock  
  2) check demand limits  
  3) check stock limits   
  4) check labour minutes  
  5) produce bouquets and add revenue  
  6) subtract wages, rent, and greenhouse cost  
  7) restock and subtract restock cost 
  If any limit is violated, the method reports this and main.py asks the user to enter a new plan. 
  It returns a dictionary with all key numbers so `main.py` can print a clear summary.
- `is_bankrupt()` — returns `True` if cash falls below zero.
I chose to keep most rules here so the other files stay small. The code uses  condition checks and loops.

### `florist.py`
This file has the `Florist` class. A florist has a `name`, an optional `speciality` (the name of a bouquet), and fixed pay settings:
- 80 hours per month
- £15.50 hourly rate

Methods:
- `monthly_cost()` — salary for the month.
- `minutes_for_bouquet(bouquet)` — returns minutes needed to build one bouquet. If the florist’s speciality matches the bouquet, time is halved (rounded).

### `bouquet.py`
This file has the `Bouquet` class. It is a data container with:
- `name`
- bunches of `greenery`, `roses`, and `daisies` needed
- `prep_minutes`
- `price`
- `max_demand` per month

There are three bouquets used in the simulator (Fern-tastic, Be-Leaf in Yourself, You Rose to the Occasion). The shop uses these values to check limits and compute revenue.

### `greenhouse.py`
This file has the `Greenhouse` class. It tracks stock and greenhouse costs. It starts full (200 roses, 250 daisies, 400 greenery). Each month, stock is reduced by depreciation ( roses 40%, daisies 15%, greenery 5%) and rounded up. The greenhouse cost is a  formula based on what is currently in stock.

Methods:
- `apply_depreciation()` — reduces stock at month start.
- `monthly_greenhouse_cost()` — calculates the month’s greenhouse overhead.
- `can_make(bouquet, qty)` — checks if stock is enough to make `qty`.
- `use_flowers(bouquet, qty)` — subtracts stock when bouquets are built.
- `missing_to_full()` — returns how many bunches are needed to fill each type to max.

I kept vendor and cash handling inside `FlowerShop` so `Greenhouse` stays focused on counts and capacity.

### `config.py`
This file stores  configuration. It defines the three bouquets and a `BOUQUETS` dictionary, vendor prices for **Evergreen Essentials** and **FloraGrow Distributors**, and two constants: `STARTING_CASH = 7500.0` and `RENT_PER_MONTH = 800.0`. Using a config file makes it easy to change numbers without touching the logic.

---

## Design notes (why I did it this way)

- **Order of checks:** I apply demand limits first, then stock, then labour. This order made the outputs more stable in testing and matches how a shop would think: customers first, then what is physically possible, then whether staff have enough time.
- **Speciality rule:** I used a  “any specialist present = halve time” rule for that bouquet.
- **User messages:**  I Use the 0 / 1 / i style .

---

## How to run

1. Install Python  
2. Put these files in one folder: `main.py`, `shop.py`, `florist.py`, `bouquet.py`, `greenhouse.py`, `config.py`.  
3. Open a terminal in that folder.  
4. Run: main.py.

## Part 2 – Data Analytics Reddit r/movies

### Files
- `part2_f11.ipynb` : Jupyter Notebook.
- `r_movies_top_month.csv` : dataset (top 200 posts from r/movies).

### Libraries. In part 2 I use :
- `requests`
- `pandas`
- `numpy`
- `matplotlib`

