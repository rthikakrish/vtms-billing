from pages.form_page import FormPage
from utils.page_forms import PAGE_FORM_CHECKS


def test_page_buttons_and_forms(logged_in_form_page, page_form):
    logged_in_form_page.check_and_fill_page(page_form)


def test_page_buttons_visible(logged_in_form_page, page_form):
    page = logged_in_form_page
    page.open(page_form["path"])
    page.verify_buttons_present(page_form.get("verify_buttons", []))
