"""Optional local browser test; requires playwright and Chromium installed locally."""
import http.server,threading,tempfile,os
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
os.chdir(root)
server=http.server.ThreadingHTTPServer(("127.0.0.1",0),http.server.SimpleHTTPRequestHandler)
threading.Thread(target=server.serve_forever,daemon=True).start()
url=f"http://127.0.0.1:{server.server_port}/"
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH", "/usr/bin/chromium"),args=["--no-sandbox"])
 page=browser.new_page(viewport={"width":1440,"height":900})
 errors=[]
 page.on("pageerror",lambda e:errors.append(str(e)))
 page.goto(url);page.get_by_role("heading",name="Master the Salesforce ecosystem.").wait_for()
 page.screenshot(path="/tmp/sfhub-desktop.png")
 page.goto(url+"#ampcatalog");page.get_by_role("heading",name="AMPscript function library").wait_for()
 page.locator("#ampQuery").fill("ClaimRow");assert page.locator("#ampResults tbody tr").count()==2
 page.locator("#ampQuery").fill("LookupRowsCS");assert page.locator("#ampResults tbody tr").count()==1
 page.goto(url+"#handbook");page.get_by_role("heading",name="Deep-dive handbook").wait_for()
 assert page.locator(".handbook-card").count()==14
 page.locator(".handbook-card").first.click();page.locator("#handbook-intro").wait_for()
 assert page.locator(".chapter-section table").count()>0
 page.locator("#search").fill("bounce held")
 page.get_by_role("heading",name="Search results").wait_for()
 page.get_by_role("link",name="Bounce, Held and unsubscribe exclusion",exact=False).first.click()
 page.get_by_role("heading",name="Bounce, Held and unsubscribe exclusion").wait_for()
 page.locator("#complete").click();page.locator("#bookmark").click();page.locator("#note").fill("Test saved note")
 page.reload();page.locator("#note").wait_for();assert page.locator("#note").input_value()=="Test saved note"
 assert "Completed" in page.locator("#complete").inner_text()
 page.goto(url+"#labs");page.locator("#runSQL").click();assert "2 rows" in page.locator("#sqlresult").inner_text()
 page.locator("[data-query='1']").click();page.locator("#runSQL").click();assert "4 rows" in page.locator("#sqlresult").inner_text()
 page.locator("[data-query='2']").click();page.locator("#runSQL").click();assert "O2" in page.locator("#sqlresult").inner_text()
 page.locator("#first").fill("");page.locator("#last").fill("");page.locator("#greet").click();assert "Valued Customer" in page.locator("#greeting").inner_text()
 page.locator("#consent").uncheck();page.locator("#runJourney").click();assert "Exit" in page.locator("#journeyresult").inner_text()
 page.locator("#resolve").click();assert "Unified U1" in page.locator("#identityresult").inner_text()
 page.locator("#apiCheck").click();assert "Shape accepted" in page.locator("#apiresult").inner_text()
 page.goto(url+"#quiz");page.locator("input[name=q0][value='1']").check();page.locator("button[type=submit]").click();assert page.locator("#score").inner_text().startswith("1 /")
 page.goto(url+"#bookmarks");assert page.get_by_role("link",name="Bounce, Held and unsubscribe exclusion",exact=False).count()==1
 for route in ["projects","interviews","paths","troubleshoot","updates","coverage","platform/Data%20360"]:
  page.goto(url+"#"+route);assert page.locator("main h1").count()==1
 page.goto(url+"#topic/data-extensions-and-primary-keys")
 page.locator("#types").wait_for()
 assert page.locator("#types details.type-entry").count()==8
 decimal=page.locator("#types details.type-entry").filter(has=page.locator("summary").filter(has_text=__import__("re").compile("^Decimal —")))
 decimal.locator("summary").click()
 assert decimal.get_attribute("open") is not None
 assert decimal.get_by_text("123456.78 fits 8,2",exact=False).is_visible()
 page.goto(url+"#coverage")
 assert page.get_by_text("126 individually explained variants in 20 lessons",exact=False).is_visible()
 page.goto(url+"#topic/data-extensions-and-primary-keys")
 page.locator("#theme").click();assert page.locator("html").get_attribute("data-theme")=="dark"
 page.set_viewport_size({"width":390,"height":844});page.goto(url+"#topic/data-extensions-and-primary-keys");page.locator("#types").wait_for();assert page.evaluate("document.documentElement.scrollWidth <= innerWidth");page.goto(url+"#home");page.screenshot(path="/tmp/sfhub-mobile.png")
 assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
 page.locator("#menu").click();assert "nav-open" in page.locator("body").get_attribute("class")
 assert not errors,errors
 browser.close()
server.shutdown()
print("Browser smoke test passed")
