from ai.healer import healed_locator

def self_heal(page, locator):
    try:
        element = page.locator(locator)
        element.wait_for(state="visible", timeout=5000)
        return element
    except Exception:
        dom = page.content()
        healed = healed_locator(locator, dom)
        print(f"{healed}")
        element = page.locator(healed)
        element.wait_for(state="visible", timeout=5000)
        return element