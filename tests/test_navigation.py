def test_navigate_to_page_url(logged_in_admin, admin_page):
    page = logged_in_admin
    page.driver.get(admin_page["url"])

    assert admin_page["path"].rstrip("/") in page.driver.current_url
    page.verify_loaded(admin_page["title"], admin_page["heading"])
