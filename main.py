from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import pandas as pd
news_list =[]
api_url = "https://news.google.com/topics/CAAqKggKIiRDQkFTRlFvSUwyMHZNRFZxYUdjU0JXVnVMVWRDR2dKSlRpZ0FQAQ?hl=en-IN&gl=IN&ceid=IN%3Aen"
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=chrome_options)
driver.get(api_url)
time.sleep(3)
last_height = driver.execute_script("return document.body.scrollHeight")
while True:
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(2)
    new_height = driver.execute_script("return document.body.scrollHeight")
    if new_height == last_height:
        break
    last_height = new_height
news_data =driver.find_elements(By.CSS_SELECTOR,value="a.gPFEn")
for news in news_data:
    news_list.append(news.text.strip())
driver.quit()
df = pd.DataFrame(news_list,columns=["Headline"])
df.to_csv("news.csv",index=False)