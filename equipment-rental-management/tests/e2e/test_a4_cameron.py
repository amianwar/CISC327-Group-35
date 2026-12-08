import uuid 
from playwright.sync_api import Page, expect

def test_delete_renter_and_equipment(page: Page):


    page.goto("http://localhost:5000/");

    page.getByRole("link", name="Equipment").click()
    page.getbyRole("input", name="name").fill("Kayak")
    page.getByRole("input", name="category").fill("Boat")
    page.getByRole("input", name="number").fill("1")
    page.getByRole("button", name="Add Equipment").click()

    page.getByRole("link", name="Renters").click()
    page.getbyRole("input", name="name").fill("Jane Doe")
    page.getByRole("input", name="email").fill("jane.doe@example.com")
    page.getByRole("button", name="Add Renter").click()

    page.getByRole("link", name="Equipment").click()
    page.getByRole("button", name="Delete").click()
    page.getByRole("link", name="Renters").click()
    page.getByRole("button", name="Delete").click()

    expect(page.getByRole("row").filter(has_text="Jane Doe")).toHaveCount(0)
    page.goto("http://localhost:5000/equipment")
    expect(page.getByRole("row").filter(has_text="Kayak")).toHaveCount(0)


def test_create_rental_with_negative_renter_id(page: Page):
    page.goto("http://localhost:5000/");

    page.getByRole("link", name="Equipment").click()
    page.getbyRole("input", name="name").fill("Kayak")
    page.getByRole("input", name="category").fill("Boat")
    page.getByRole("input", name="number").fill("1")
    page.getByRole("button", name="Add Equipment").click()

    page.getByRole("link", name="Rentals").click()
    page.getByRole("input", name="equipment_id").fill("1")
    page.getByRole("input", name="renter_id").fill("-1")
    page.getByRole("button", name="Check Out").click()

    expect(page.getByRole("row").filter(has_text="-1")).toHaveCount(0)
