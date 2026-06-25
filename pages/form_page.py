from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class FormPage(BasePage):
    ALL_BUTTONS = (By.TAG_NAME, "button")

    MODAL_CLOSE_LOCATORS = (
        (By.XPATH, "//button[normalize-space()='Cancel']"),
        (By.XPATH, "//button[contains(normalize-space(),'Close')]"),
        (By.CSS_SELECTOR, ".modal-close, .close-btn, .btn-cancel"),
    )

    @staticmethod
    def _resolve(value):
        return value() if callable(value) else value

    @staticmethod
    def _button_label(element) -> str:
        return (
            (element.text or "").strip()
            or (element.get_attribute("aria-label") or "").strip()
            or (element.get_attribute("title") or "").strip()
        )

    def click_button_by_label(self, label: str) -> None:
        for element in self.driver.find_elements(*self.ALL_BUTTONS):
            if not element.is_displayed():
                continue
            if self._button_label(element) == label and element.is_enabled():
                self.driver.execute_script(
                    "arguments[0].scrollIntoView({block: 'center'});", element
                )
                self.driver.execute_script("arguments[0].click();", element)
                return
        raise AssertionError(f"Could not click visible enabled button {label!r}")

    def _field_locator(self, field_key: str, by_name: bool = False):
        return (By.NAME, field_key) if by_name else (By.ID, field_key)

    def _find_visible_field(self, field_key: str, by_name: bool = False):
        return self.wait.until(
            EC.visibility_of_element_located(self._field_locator(field_key, by_name))
        )

    def wait_for_form_field(self, field_key: str, by_name: bool = False) -> None:
        self._find_visible_field(field_key, by_name=by_name)

    def fill_field(self, field_key: str, value: str, by_name: bool = False) -> None:
        locator = self._field_locator(field_key, by_name)
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(value)
        self.wait.until(
            lambda driver: (driver.find_element(*locator).get_attribute("value") or "").strip()
        )

    def verify_field_filled(self, field_key: str, by_name: bool = False) -> None:
        element = self._find_visible_field(field_key, by_name=by_name)
        actual = (element.get_attribute("value") or "").strip()
        assert actual, f"Field {field_key!r} was not filled"

    def fill_field_by_placeholder(self, placeholder: str, value: str) -> None:
        locator = (By.XPATH, f"//input[contains(@placeholder, {placeholder!r})]")
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(value)
        assert (element.get_attribute("value") or "").strip(), (
            f"Placeholder field {placeholder!r} was not filled"
        )

    def select_field(self, field_key: str, value=None, index: int | None = None, by_name: bool = False) -> None:
        element = self._find_visible_field(field_key, by_name=by_name)
        dropdown = Select(element)
        if value is not None:
            try:
                dropdown.select_by_value(str(value))
            except Exception:
                dropdown.select_by_visible_text(str(value))
        elif index is not None:
            dropdown.select_by_index(index)

    def verify_buttons_present(self, labels: list[str]) -> None:
        visible = [
            self._button_label(button)
            for button in self.driver.find_elements(*self.ALL_BUTTONS)
            if button.is_displayed()
        ]
        for label in labels:
            assert label in visible, f"Missing button {label!r}. Found: {visible}"

    def close_modal_if_open(self) -> None:
        for locator in self.MODAL_CLOSE_LOCATORS:
            for element in self.driver.find_elements(*locator):
                if element.is_displayed() and element.is_enabled():
                    self.driver.execute_script("arguments[0].click();", element)
                    return

    def _fill_fields(self, fields: dict, by_name: bool = False) -> None:
        for field_key, value in fields.items():
            resolved = self._resolve(value)
            self.fill_field(field_key, resolved, by_name=by_name)
            self.verify_field_filled(field_key, by_name=by_name)

    def run_form_step(self, step: dict) -> None:
        if step.get("button"):
            self.click_button_by_label(step["button"])
            first_id = next(iter(step.get("fields", {})), None)
            first_name = next(iter(step.get("name_fields", {})), None)
            if first_id:
                self.wait_for_form_field(first_id, by_name=False)
            elif first_name:
                self.wait_for_form_field(first_name, by_name=True)
        elif step.get("fields"):
            first_id = next(iter(step["fields"]), None)
            if first_id:
                self.wait_for_form_field(first_id, by_name=False)

        self._fill_fields(step.get("fields", {}), by_name=False)
        self._fill_fields(step.get("name_fields", {}), by_name=True)

        for placeholder, value in step.get("placeholder_fields", {}).items():
            self.fill_field_by_placeholder(placeholder, self._resolve(value))

        for field_key, selection in step.get("selects", {}).items():
            if isinstance(selection, int):
                self.select_field(field_key, index=selection, by_name=False)
            else:
                self.select_field(field_key, value=selection, by_name=False)

        for field_key, selection in step.get("name_selects", {}).items():
            if isinstance(selection, int):
                self.select_field(field_key, index=selection, by_name=True)
            else:
                self.select_field(field_key, value=selection, by_name=True)

        for label in step.get("click_buttons", []):
            self.click_button_by_label(label)

        if step.get("close_modal"):
            self.close_modal_if_open()

    def check_and_fill_page(self, page_config: dict) -> None:
        self.open(page_config["path"])
        self.verify_buttons_present(page_config.get("verify_buttons", []))
        steps = page_config.get("steps", [])
        for step in steps:
            if step.get("reload_page"):
                self.open(page_config["path"])
            self.run_form_step(step)
