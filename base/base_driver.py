import time


class BaseDriver:
    def __init__(self, driver):
        self.driver = driver


    def page_scroll(self):
        last_height = self.driver.execute_script("return document.body.scrollHeight")
        while True:
            self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(2)
            new_height = self.driver.execute_script("return document.body.scrollHeight")

            if new_height == last_height:
                break
            last_height = new_height

        # scroll to top
        #self.driver.execute_script("""window.scrollTo({top: 0,behavior: 'smooth'});""")
        #self.driver.execute_script("window.scrollTo(0, 0);")