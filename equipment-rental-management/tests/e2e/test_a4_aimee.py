from datetime import date, timedelta
from app.models.rental import Rental
from playwright.sync_api import sync_playwright, Page, expect
import pytest, time

# Creating a renter to use for the tests.
def create_renter(page: Page, name: str, email: str) -> str:
    page.goto("http://127.0.0.1:5000/ui/renters")
    page.get_by_label("Name").fill(name)
    page.get_by_label("Email").fill(email)
    page.get_by_role("button", name="Add Renter").click()

    # Checking if the row in the renters table has been filled.
    table_row = page.locator("table tbody tr", has_text=email)
    expect(table_row).to_be_visible()
    # Returning the ID of the renter. 
    renter_id = table_row.locator("td").nth(0).inner_text().strip()
    return renter_id

# Creating an equipment item to use for the tests.
def create_equipment(page: Page, name: str, category: str, units: int) -> str:
    page.goto("http://127.0.0.1:5000/ui/equipment")
    page.get_by_label("Name").fill(name)
    page.get_by_label("Category").fill(category)
    page.get_by_label("Total Units").fill(str(units))
    page.get_by_role("button", name="Add Equipment").click()

    # Checking if the row in the equipment table has been filled.
    table_row = page.locator("table tbody tr", has_text=name)
    expect(table_row).to_be_visible()  
    # Returning the equipment ID.
    equipment_id = table_row.locator("td").nth(0).inner_text().strip()
    return equipment_id

# Creating a function that checks if there is an existing rental in the rentals table
# matching the equipment and renter IDs.
def check_rental(page: Page, equipment_id: str, renter_id: str):
    return (
        page.locator("table tbody tr")
        .filter(has=page.locator("td").nth(1).get_by_text(equipment_id, exact=True))
        .filter(has=page.locator("td").nth(2).get_by_text(renter_id, exact=True))
    )

# Testing that a rental can successfully be created.
# Expected result: a rental is created successfully.
def test_create_rental(page: Page):
    # Recording the "user ID" as the current time of access.
    uid = int(time.time() * 1000)
    # Creating a renter and equipment item.
    renter_id = create_renter(page, f"Test User {uid}", f"user{uid}@example.com")
    equipment_id = create_equipment(page, f"Kayak {uid}", "Boats", 3)

    # Creating a rental.
    page.goto("http://127.0.0.1:5000/ui/rentals")
    page.get_by_label("Equipment ID").fill(equipment_id)
    page.get_by_label("Renter ID").fill(renter_id)
    page.get_by_role("button", name="Check Out").click()

    # Checking that the rental was successfully created.
    expect(check_rental(page, equipment_id, renter_id)).to_have_count(1)

    # The boundary case test will require the equipment availability to decrease,
    # so we ensure that the available units has decreased by 1.
    page.goto("http://127.0.0.1:5000/ui/equipment")
    equipment_row = page.locator("table tbody tr", has_text="Kayak")
    expect(equipment_row.locator("td").nth(4)).to_have_text("2")

# Testing if a rental can still be created with zero availabilty.
# Expected result: a rental cannot be created.
@pytest.mark.xfail(reason="The system does not currently check availability prior to checkout.")
def test_create_rental_zero_availability(page: Page):
    # Recording the "user ID" as the current time of access.
    uid = int(time.time() * 1000)   

    '''
    For this test, instead of creating an item with an initial availability
    of zero, we instead first create one successful rental for an item with
    1 unit, then attempt to create another rental for that same item.
    '''

    # Creating two separate renters and one equipment item with 1 unit.
    renter_1 = create_renter(page, f"Renter One {uid}", f"renter1_{uid}@example.com")
    renter_2 = create_renter(page, f"Renter Two {uid}", f"renter2_{uid}@example.com")
    equipment_id = create_equipment(page, f"Kayak {uid}", "Boats", 1)

    # Creating the first rental and ensuring it was successful by seeing if there now
    # exists a rental that matches the equipment and renter IDs.
    page.goto("http://127.0.0.1:5000/ui/rentals")
    page.get_by_label("Equipment ID").fill(equipment_id)
    page.get_by_label("Renter ID").fill(renter_1)
    page.get_by_role("button", name="Check Out").click()
    expect(check_rental(page, equipment_id, renter_1)).to_have_count(1)
    
    # Checking that the equipment item has exactly 0 available units.
    page.goto("http://127.0.0.1:5000/ui/equipment")
    equipment_row = page.locator("tablebody tbody tr", has_text=f"Kayak {uid}")
    expect(equipment_row.locator("td").nth(4)).to_have_count(0)

    # Creating the second rental and checking if it was successful.
    # We expect there to be a count of 0, as the rental should not be created.
    page.goto("http://127.0.0.1:5000/ui/rentals")
    page.get_by_label("Equipment ID").fill(equipment_id)
    page.get_by_label("Renter ID").fill(renter_2)
    page.get_by_role("button", name="Check Out").click()
    expect(check_rental(page, equipment_id, renter_1)).to_have_count(0)

