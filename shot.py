import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        for name,w,h in [("mobile",390,844),("tablet",820,1100),("desktop",1440,900)]:
            pg = await b.new_page(viewport={"width":w,"height":h})
            await pg.goto("file:///workspace/opc/landing/index.html")
            await pg.screenshot(path=f"screenshots/{name}-full.png", full_page=True)
            ov = await pg.evaluate("document.documentElement.scrollWidth>window.innerWidth")
            print(name,"overflow-x:",ov)
        pg = await b.new_page(viewport={"width":1200,"height":630})
        await pg.goto("file:///workspace/opc/landing/src/og.html")
        await pg.screenshot(path="og.png")
        await b.close()
asyncio.run(main())
