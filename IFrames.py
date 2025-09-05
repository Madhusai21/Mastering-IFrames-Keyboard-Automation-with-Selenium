from selenium import webdriver
from time import  sleep
from selenium.webdriver.support.select import Select
from selenium.webdriver.common.keys import Keys

driver=webdriver.Chrome()
driver.get("https://demo.automationtesting.in/Register.html")
driver.maximize_window()
sleep(1)
driver.find_element("xpath","//a[text()='SwitchTo']").click()
driver.find_element("css selector","[href='Frames.html']").click()
#-----
F1=driver.find_element("id","singleframe")
driver.switch_to.frame(F1)
driver.find_element("css selector","[type='text']").send_keys("HELLO SIR")
sleep(2)
driver.switch_to.parent_frame()
#---
driver.find_element("link text","Iframe with in an Iframe").click()
sleep(2)
#--
F2=driver.find_element("css selector","[src='MultipleFrames.html']")
driver.switch_to.frame(F2)
#----
F3=driver.find_element("css selector","[src='SingleFrame.html']")
driver.switch_to.frame(F3)
driver.find_element("css selector","[type='text']").send_keys("Good morning")
sleep(2)
#...
driver.switch_to.default_content()
#--
driver.find_element("link text","Single Iframe").click()
sleep(2)
#...
F4=driver.find_element("id","singleframe")
driver.switch_to.frame(F4)
#......
End=driver.find_element("css selector","[type='text']")
End.send_keys(Keys.CONTROL+'a')
End.send_keys(Keys.BACKSPACE)
End.send_keys("THANK YOU SIR")
sleep(2)

driver.quit()