from logging import raiseExceptions

from selenium.webdriver.support import expected_conditions

from selenium import webdriver
import webdriver_manager.chrome
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.ie.service import Service
from selenium.webdriver.support.wait import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

def test_draganddrop_PositiveTC01():
    try:
        driver = webdriver.Chrome()
        driver.get("https://jqueryui.com/droppable/")
        driver.maximize_window()

        # Switch to demo frame
        WebDriverWait(driver, 10).until(
            expected_conditions.frame_to_be_available_and_switch_to_it((By.CLASS_NAME, "demo-frame"))
        )

        # Locate elements
        dragging = WebDriverWait(driver, 10).until(
            expected_conditions.presence_of_element_located((By.XPATH, "//p[text()='Drag me to my target']"))
        )
        dropping = driver.find_element(By.ID, "droppable")

        # Perform drag and drop
        actions = ActionChains(driver)
        actions.drag_and_drop(dragging, dropping).perform()

        # Assert success based on text change
        drop_text = dropping.text
        assert drop_text == "Dropped!", f"Action not performed, found text: {drop_text}"

        # Save screenshot
        driver.save_screenshot("draganddrop.png")

    except Exception as e:
        print(e)

def test_dropmiss_NegativeTC01():
    try:
        driver = webdriver.Chrome()
        driver.get("https://jqueryui.com/droppable/")
        driver.maximize_window()

        # Switch to demo frame
        WebDriverWait(driver, 10).until(
            expected_conditions.frame_to_be_available_and_switch_to_it((By.CLASS_NAME, "demo-frame"))
        )

        # Locate elements
        dragging = WebDriverWait(driver, 10).until(
            expected_conditions.presence_of_element_located((By.XPATH, "//p[text()='Drag me to my target']"))
        )
        # incorrect locations to verify negative test case
        dropping = driver.find_element(By.ID, "draggable")

        # Perform drag and drop
        actions = ActionChains(driver)
        actions.drag_and_drop(dragging, dropping).perform()


        # Save screenshot
        driver.save_screenshot("draganddrop2.png")

        # Assert failure based on text change
        drop_text = dropping.text
        assert drop_text == "Dropped!", f"Action not performed, found text: {drop_text}"

    except Exception as e:
        print(e)


def test_outofframe_NegativeTC02():
    try:
        driver = webdriver.Chrome()
        driver.get("https://jqueryui.com/droppable/")
        driver.maximize_window()

        # commenting the below to check outofframe
        # WebDriverWait(driver, 10).until(
        #     expected_conditions.frame_to_be_available_and_switch_to_it((By.CLASS_NAME, "demo-frame"))
        # )

        # Locate elements
        dragging = WebDriverWait(driver, 10).until(
            expected_conditions.presence_of_element_located((By.XPATH, "//p[text()='Drag me to my target']"))
        )
        # incorrect locations to verify negative test case
        dropping = driver.find_element(By.ID, "draggable")

        # Perform drag and drop
        actions = ActionChains(driver)
        actions.drag_and_drop(dragging, dropping).perform()

        # Save screenshot
        driver.save_screenshot("draganddrop2.png")

        # Assert failure based on text change
        drop_text = dropping.text
        assert drop_text == "Dropped!", f"Action not performed, found text: {drop_text}"

    except Exception as e:
        print(e)
