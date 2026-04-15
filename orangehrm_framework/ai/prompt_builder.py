def build_prompt(failed_locator, dom):
    return f"""Fix this broken XPath: {failed_locator}
DOM (first 2000 chars): {dom[:2000]}
Return ONLY a new XPath, nothing else."""