#!/usr/bin/env python3
"""Issue #3: pixel-level GFXCMD_DRAWTEXTURED colour-modulation regression.

The transport is synthetic, but the production Canvas renderer and browser
compositor are real. This does not substitute for Ken's STV Light-mode retest.
"""
import importlib.util
import os
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
WEB = Path(os.environ.get("SAGETV_WEBAPP_ROOT", ROOT / "src/main/webapp"))
spec = importlib.util.spec_from_file_location("display", ROOT / "tests/browser-vibe-display-smoke.py")
fixture = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixture)


def pixel(page, x, y):
    return page.locator("#gfxCanvas").evaluate(
        "(c,p)=>[...c.getContext('2d').getImageData(p[0],p[1],1,1).data]", [x, y]
    )


def near(actual, expected, tolerance=2):
    assert len(actual) == len(expected) and all(
        abs(a - b) <= tolerance for a, b in zip(actual, expected)
    ), (actual, expected)


def run(page):
    page.evaluate("""() => {
      TEST.texture=(handle,pixels)=>{
        const source=document.createElement('canvas');source.width=source.height=2;
        const ctx=source.getContext('2d'),data=ctx.createImageData(2,2);
        data.data.set(pixels.flat());ctx.putImageData(data,0,0);
        const png=Uint8Array.from(atob(source.toDataURL().split(',')[1]),c=>c.charCodeAt(0));
        const bytes=new Uint8Array(12+png.length),view=new DataView(bytes.buffer);
        bytes[0]=34;view.setInt32(4,handle);view.setInt32(8,png.length);bytes.set(png,12);
        TEST.emit({type:'gfx',cmd:34,assignedHandle:handle,payload:btoa(String.fromCharCode(...bytes))});
      };
      TEST.draw=(handle,blend,x=20,y=20,w=2,h=2)=>{
        TEST.emit(TEST.gfx(31));TEST.emit(TEST.gfx(24,x,y,w,h,handle,0,0,2,2,blend));TEST.emit(TEST.gfx(30));
      };
      TEST.texture(901,[[255,255,255,255],[255,255,255,128],[0,0,0,0],[200,100,50,255]]);
      TEST.draw(901,0xff1b2736);
    }""")
    page.wait_for_timeout(350)
    near(pixel(page, 20, 20), [27, 39, 54, 255])
    near(pixel(page, 21, 20), [27, 39, 54, 128])
    near(pixel(page, 20, 21), [0, 0, 0, 0])
    near(pixel(page, 21, 21), [21, 15, 11, 255])
    page.evaluate("TEST.draw(901,0xffffffff)")
    page.wait_for_timeout(100)
    near(pixel(page, 20, 20), [255, 255, 255, 255])
    near(pixel(page, 21, 21), [200, 100, 50, 255])
    page.evaluate("""() => {
      TEST.emit(TEST.gfx(31));
      TEST.emit(TEST.gfx(17,10,10,6,6,0xffff0000,0xffff0000,0xffff0000,0xffff0000));
      TEST.emit(TEST.gfx(24,11,11,2,-2,901,0,0,2,2,0x801b2736));
      TEST.emit(TEST.gfx(30));
    }""")
    page.wait_for_timeout(100)
    near(pixel(page, 10, 10), [255, 0, 0, 255])
    near(pixel(page, 11, 11), [27, 39, 54, 128])
    near(pixel(page, 12, 11), [27, 39, 54, 64], tolerance=3)
    near(pixel(page, 11, 12), [0, 0, 0, 0])
    page.evaluate("TEST.draw(901,0xff1b2736,20,20,-2,2)")
    page.wait_for_timeout(100)
    near(pixel(page, 20, 20), [27, 39, 54, 255])
    near(pixel(page, 21, 20), [27, 39, 54, 128])

    # Replacing/freeing a reused handle must not return its old tinted atlas.
    page.evaluate("""() => {
      TEST.texture(901,[[0,255,0,255],[0,255,0,255],[0,0,0,0],[0,255,0,255]]);
      TEST.draw(901,0xffff80ff);
    }""")
    page.wait_for_timeout(150)
    near(pixel(page, 20, 20), [0, 128, 0, 255])
    page.evaluate("""() => {
      TEST.emit(TEST.gfx(27,901));
      TEST.texture(901,[[0,0,255,255],[0,0,255,255],[0,0,0,0],[0,0,255,255]]);
      TEST.draw(901,0xff80ffff);
    }""")
    page.wait_for_timeout(150)
    near(pixel(page, 20, 20), [0, 0, 255, 255])

    # Line uploads can mutate a previously tinted texture in place.
    page.evaluate("""() => {
      const allocated=TEST.gfx(26,2,2,0);allocated.assignedHandle=902;TEST.emit(allocated);
      TEST.line=(line,rgba)=>{
        const bytes=new Uint8Array(16+rgba.length),view=new DataView(bytes.buffer);
        bytes[0]=32;view.setInt32(4,902);view.setInt32(8,line);view.setInt32(12,rgba.length);
        bytes.set(rgba,16);TEST.emit({type:'gfx',cmd:32,payload:btoa(String.fromCharCode(...bytes))});
      };
      TEST.line(0,[255,255,255,255,255,255,255,255]);
      TEST.draw(902,0xffff0000);
    }""")
    page.wait_for_timeout(100)
    near(pixel(page, 20, 20), [255, 0, 0, 255])
    page.evaluate("""() => {
      TEST.line(0,[255,0,0,255,255,0,0,255]);
      TEST.draw(902,0xffff0000);
    }""")
    page.wait_for_timeout(100)
    near(pixel(page, 20, 20), [0, 0, 0, 255])

    # A retained surface is mutable; its tinted pixels must not be cached.
    page.evaluate("""() => {
      const surface=TEST.gfx(37,20,20);surface.assignedHandle=903;TEST.emit(surface);
      TEST.emit(TEST.gfx(38,903));
      TEST.emit(TEST.gfx(17,0,0,20,20,0xffffffff,0xffffffff,0xffffffff,0xffffffff));
      TEST.emit(TEST.gfx(38,0));TEST.draw(903,0xff102030,30,30,20,20);
    }""")
    page.wait_for_timeout(100)
    near(pixel(page, 30, 30), [16, 32, 48, 255])
    page.evaluate("""() => {
      TEST.emit(TEST.gfx(38,903));
      TEST.emit(TEST.gfx(17,0,0,20,20,0xff80ff80,0xff80ff80,0xff80ff80,0xff80ff80));
      TEST.emit(TEST.gfx(38,0));TEST.draw(903,0xff102030,30,30,20,20);
    }""")
    page.wait_for_timeout(100)
    near(pixel(page, 30, 30), [8, 32, 24, 255])
    page.evaluate("TEST.resize(700,350);TEST.draw(903,0xff102030,30,30,20,20)")
    page.wait_for_timeout(180)
    near(pixel(page, 30, 30), [8, 32, 24, 255])


with sync_playwright() as playwright:
    for name in ("chromium", "webkit"):
        options = {"headless": True}
        if name == "chromium" and os.name == "nt":
            options["executable_path"] = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
        elif name == "chromium":
            options.update(executable_path="/usr/local/bin/vibe-chromium", args=["--no-sandbox"])
        browser = getattr(playwright, name).launch(**options)
        context, page, errors = fixture.load(browser, WEB, size=(852, 393))
        run(page)
        assert not errors, errors
        print(f"PASS {name} RGB texture modulation")
        context.close()
        browser.close()
