from pathlib import Path
import os
from playwright.sync_api import sync_playwright
base=Path(__file__).parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH"),args=["--no-sandbox"])
 page=b.new_page(viewport={"width":1440,"height":1150},accept_downloads=True)
 errs=[];page.on("pageerror",lambda e:errs.append(str(e)))
 page.goto((base/"variance-demo.html").as_uri())
 assert page.locator("#flags").inner_text()=="2"
 assert page.locator("#budget").inner_text()=="$29,500.00"
 assert page.locator("#actual").inner_text()=="$31,300.00"
 page.locator("#dollar").fill("1000");assert page.locator("#flags").inner_text()=="0"
 page.locator("#reset").click();assert page.locator("#flags").inner_text()=="2"
 page.get_by_label("Software subscriptions actual",exact=True).fill("4200");assert page.locator("#flags").inner_text()=="1"
 page.locator("#reset").click();assert page.locator("#flags").inner_text()=="2"
 with page.expect_download() as dl:page.locator("#export").click()
 download=dl.value; assert download.suggested_filename=="fictional-variance-review.csv"
 csv=Path(download.path()).read_text();assert "FICTIONAL DEMO" in csv and "Evidence required" in csv
 assert not errs,errs
 page.screenshot(path=str(base/"variance-demo-preview.png"),full_page=True)
 page.set_viewport_size({"width":390,"height":844});page.reload()
 assert page.locator("#flags").inner_text()=="2"
 assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
 print("PASS browser interactions: initial totals, threshold change, input edit, reset, CSV export, mobile viewport; no JS errors.")
 b.close()
