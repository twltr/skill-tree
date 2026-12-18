# Inspect rendered UI and graphics

For UI work, require the affected screen at the relevant viewport sizes, themes
and interaction states; for diagrams, icons and other visuals, their real
embedding size and surfaces as well as their semantic accuracy. Builds, source
inspection and component tests do not prove visual quality, and a screenshot
establishes only the state it shows. Judging visual direction, motion,
iconography or accessibility is design review: hand that part back to the agent,
which runs it from the middle, and do not invent a new aesthetic here.

Check spacing and padding, optical and icon alignment, text clearance around
chevrons, typography, contrast, clipping, overflow, responsive behavior and the
states the change touches, including focus, error and disabled. Verify
interaction and keyboard behavior when they are affected.

Obtain a read-only visual reviewer who did not author the design or
implementation. When available, use Puppeteer to select for visual ability.
Give the reviewer rendered images. Markup or an accessibility tree alone
cannot establish visual quality. Missing visual capability, reviewer or rendered
access is a specific blocked check: report it rather than accept the UI unseen or
hand the routine visual work to the user.
