import pytest


def test_all_page_buttons_visible_and_enabled(logged_in_admin, page_buttons):
    page = logged_in_admin
    page.open(page_buttons["path"])

    page.verify_page_buttons(
        required=page_buttons.get("required"),
        label_contains=page_buttons.get("label_contains"),
        min_labeled=page_buttons.get("min_labeled"),
        min_by_class=page_buttons.get("min_by_class"),
        min_visible=page_buttons.get("min_visible"),
    )


def test_tab_buttons_are_clickable(logged_in_admin, page_buttons):
    tabs = page_buttons.get("clickable_tabs")
    if not tabs:
        pytest.skip(f"No tab buttons configured for {page_buttons['name']}")

    page = logged_in_admin
    page.open(page_buttons["path"])
    page.click_tab_buttons(tabs)

    assert "Login" not in page.driver.title
