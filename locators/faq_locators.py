from selenium.webdriver.common.by import By

class FAQLocators:
    # Вопросы
    FAQ_QUESTIONS = {
        0: (By.XPATH, "//div[@id='accordion__heading-0']"),
        1: (By.XPATH, "//div[@id='accordion__heading-1']"),
        2: (By.XPATH, "//div[@id='accordion__heading-2']"),
        3: (By.XPATH, "//div[@id='accordion__heading-3']"),
        4: (By.XPATH, "//div[@id='accordion__heading-4']"),
        5: (By.XPATH, "//div[@id='accordion__heading-5']"),
        6: (By.XPATH, "//div[@id='accordion__heading-6']"),
        7: (By.XPATH, "//div[@id='accordion__heading-7']"),
    }

    # Ответы
    FAQ_ANSWERS = {
        0: (By.XPATH, "//div[@id='accordion__panel-0']/p"),
        1: (By.XPATH, "//div[@id='accordion__panel-1']/p"),
        2: (By.XPATH, "//div[@id='accordion__panel-2']/p"),
        3: (By.XPATH, "//div[@id='accordion__panel-3']/p"),
        4: (By.XPATH, "//div[@id='accordion__panel-4']/p"),
        5: (By.XPATH, "//div[@id='accordion__panel-5']/p"),
        6: (By.XPATH, "//div[@id='accordion__panel-6']/p"),
        7: (By.XPATH, "//div[@id='accordion__panel-7']/p"),
    }
