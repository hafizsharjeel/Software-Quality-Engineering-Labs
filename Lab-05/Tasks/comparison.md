# Implicit Wait vs Explicit Wait — Observed Behavior Comparison

| Feature | Implicit Wait (`implicitly_wait`) | Explicit Wait (`WebDriverWait` + `EC`) |
| :--- | :--- | :--- |
| **Scope** | Applied globally to all `find_element` calls in the session. | Applied locally to a specific element and condition. |
| **Condition Checked** | Only checks if the element is present in the DOM (not whether it is clickable or visible). | Waits for an exact state such as `element_to_be_clickable` or `visibility_of_element_located`. |
| **Observed Behavior on DemoQA** | Located `visibleAfter` in ~5.0–5.3s once added to DOM, but for `enableAfter` (already in DOM, disabled for 5s) it returns immediately before the button is clickable. | Waited ~5.0–5.5s until `enableAfter` and `visibleAfter` were both visible and enabled before interacting. |
| **Reliability** | Can cause `ElementNotInteractableException` on disabled elements. | Much safer and more predictable for dynamic UI elements. |