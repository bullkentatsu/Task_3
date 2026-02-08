from selenium.webdriver.common.by import By


class FeedPageLocators:
    FEED_URL_PART = "/feed"

    ORDER_CARD = (By.XPATH, "(//li[contains(@class,'OrderHistory_listItem')])[1]")
    ORDER_MODAL = (By.XPATH, "//section[contains(@class,'Modal_modal_opened')]")

    ALL_TIME_COUNTER = (By.XPATH, "(//p[contains(@class,'OrderFeed_number')])[1]")
    TODAY_COUNTER = (By.XPATH, "(//p[contains(@class,'OrderFeed_number')])[2]")

    IN_WORK_CONTAINER = (By.XPATH, "//ul[contains(@class,'OrderFeed_orderListReady')]")

    ORDERS_LIST = (By.XPATH, "//ul[contains(@class,'OrderHistory_list')]")