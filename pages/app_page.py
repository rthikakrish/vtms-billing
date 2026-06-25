from dataclasses import dataclass

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


@dataclass
class ButtonInfo:
    label: str
    css_class: str
    enabled: bool
    displayed: bool


class AppPage(BasePage):
    SIDEBAR = (By.CSS_SELECTOR, "nav.sidebar, aside.sidebar, .sidebar")
    LOGOUT_LINK = (By.LINK_TEXT, "Logout")
    ALL_BUTTONS = (By.TAG_NAME, "button")

    def verify_loaded(self, expected_title: str, expected_heading: str | None = None) -> None:
        assert expected_title in self.driver.title, (
            f"Expected title to contain {expected_title!r}, got {self.driver.title!r}"
        )
        if expected_heading:
            heading = self.get_main_heading()
            assert expected_heading in heading, (
                f"Expected heading to contain {expected_heading!r}, got {heading!r}"
            )

    def is_authenticated(self) -> bool:
        return "Login" not in self.driver.title and (
            "/dashboard" in self.driver.current_url
            or bool(self.driver.find_elements(*self.LOGOUT_LINK))
        )

    def logout(self) -> None:
        self.click(self.LOGOUT_LINK)
        self.wait.until(lambda d: "Login" in d.title)

    @staticmethod
    def _button_label(element) -> str:
        return (
            (element.text or "").strip()
            or (element.get_attribute("aria-label") or "").strip()
            or (element.get_attribute("title") or "").strip()
        )

    def get_visible_buttons(self) -> list[ButtonInfo]:
        buttons = []
        for element in self.driver.find_elements(*self.ALL_BUTTONS):
            if not element.is_displayed():
                continue
            buttons.append(
                ButtonInfo(
                    label=self._button_label(element),
                    css_class=(element.get_attribute("class") or "").strip(),
                    enabled=element.is_enabled(),
                    displayed=True,
                )
            )
        return buttons

    def verify_page_buttons(
        self,
        required: list[str] | None = None,
        label_contains: list[str] | None = None,
        min_labeled: dict[str, int] | None = None,
        min_by_class: dict[str, int] | None = None,
        min_visible: int | None = None,
    ) -> list[ButtonInfo]:
        visible = self.get_visible_buttons()
        labels = [button.label for button in visible if button.label]

        if min_visible is not None:
            assert len(visible) >= min_visible, (
                f"Expected at least {min_visible} visible buttons, found {len(visible)}"
            )

        for expected in required or []:
            assert expected in labels, (
                f"Missing button {expected!r}. Visible buttons: {labels}"
            )

        for fragment in label_contains or []:
            assert any(fragment in label for label in labels), (
                f"No button label contains {fragment!r}. Visible buttons: {labels}"
            )

        for label, minimum in (min_labeled or {}).items():
            count = labels.count(label)
            assert count >= minimum, (
                f"Expected at least {minimum} {label!r} button(s), found {count}"
            )

        for css_class, minimum in (min_by_class or {}).items():
            count = sum(1 for button in visible if css_class in button.css_class)
            assert count >= minimum, (
                f"Expected at least {minimum} button(s) with class {css_class!r}, found {count}"
            )

        disabled = [button for button in visible if not button.enabled]
        assert not disabled, (
            "Disabled visible buttons found: "
            + ", ".join(button.label or "<no label>" for button in disabled)
        )

        return visible

    def click_button_by_label(self, label: str) -> None:
        for element in self.driver.find_elements(*self.ALL_BUTTONS):
            if not element.is_displayed():
                continue
            if self._button_label(element) == label and element.is_enabled():
                element.click()
                return
        raise AssertionError(f"Could not click visible enabled button {label!r}")

    def click_tab_buttons(self, labels: list[str]) -> None:
        for label in labels:
            self.click_button_by_label(label)
