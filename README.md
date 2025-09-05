# Mastering-IFrames-Keyboard-Automation-with-Selenium
I’m thrilled to share a recent automation script I developed using Python and Selenium WebDriver! This project demonstrates how to handle nested iFrames, perform keyboard actions, and efficiently manage dynamic web interactions.

# Workflow Breakdown:

# Navigated to the iFrames page:

Started from the registration page and navigated via SwitchTo → Frames to reach the iFrames demo.

# Handled a single iFrame:

Switched into the singleframe, typed “HELLO SIR”, and returned to the main document.

# Managed nested iFrames:

Clicked through to the “iFrame within an iFrame” section.

Navigated first into the parent frame, then into a child frame, and sent the message “Good morning”.

# Reset context & re-entered a single iFrame:

Used switch_to.default_content() to reset.

Navigated to Single Iframe again, cleared existing text using CONTROL + A + BACKSPACE, and sent the updated text: "THANK YOU SIR".

# Cleaned up:

Closed the browser cleanly with driver.quit().

# Why This Matters:

Versatile Frame Handling: Demonstrates effective use of .switch_to.frame() alongside parent_frame() and default_content()—critical tools for complex UI automation.

Advanced Interactions: Leveraged keyboard commands via Keys.CONTROL + A and Keys.BACKSPACE for precision control when modifying input fields.

Automation Excellence: These techniques are essential for robust UI testing, interaction with third-party widgets, and maintaining clean, reliable automation scripts.
