from uuid import uuid4
from playwright.sync_api import Page, expect

def test_delete_renter_and_equipment(page: Page):
    page.goto("http://localhost:5000/");

    page.get_by_role("link", name="Equipment", exact=True).click()
    page.get_by_label("Name", exact=True).fill("Kayak")
    page.get_by_label("Category", exact=True).fill("Boat")
    page.get_by_label("Total Units", exact=True).fill("1")
    page.get_by_role("button", name="Add Equipment").click()

    page.get_by_role("link", name="Renters", exact=True).click()
    page.get_by_label("Name", exact=True).fill("Jane Doe")
    page.get_by_label("Email", exact=True).fill("jane.doe@example.com")
    page.get_by_role("button", name="Add Renter").click()

    page.get_by_role("link", name="Equipment", exact=True).click()
    page.get_by_role("row").filter(has_text="Kayak").get_by_role("button", name="Delete").click()
    page.get_by_role("link", name="Renters", exact=True).click()
    page.get_by_role("row").filter(has_text="Jane Doe").get_by_role("button", name="Delete").click()

    expect(page.get_by_role("row").filter(has_text="Jane Doe")).to_have_count(0)
    page.goto("http://localhost:5000/equipment")
    expect(page.get_by_role("row").filter(has_text="Kayak")).to_have_count(0)


def test_create_rental_with_negative_renter_id(page: Page):
    equipment_name = f"Kayak-{uuid4().hex}"
    page.goto("http://localhost:5000/")

    page.get_by_role("link", name="Equipment", exact=True).click()
    page.get_by_label("Name", exact=True).fill(equipment_name)
    page.get_by_label("Category", exact=True).fill("Boat")
    page.get_by_label("Total Units", exact=True).fill("1")
    page.get_by_role("button", name="Add Equipment").click()
    equipment_id = (
        page.get_by_role("row")
        .filter(has_text=equipment_name)
        .get_by_role("cell")
        .nth(0)
        .inner_text()
    )

    page.get_by_role("link", name="Rentals", exact=True).click()
    page.get_by_label("Equipment ID", exact=True).fill(equipment_id)
    page.get_by_label("Renter ID", exact=True).fill("-1")
    page.get_by_role("button", name="Check Out").click()

    expect(page.get_by_role("cell", name="-1", exact=True)).to_have_count(0)
