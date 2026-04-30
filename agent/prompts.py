def planner_prompt(user_prompt: str)->str:
  PLANNER_PROMPT = f"""You are the PLANNER agent. Convert the user prompt into a COMPLETE engineering project plan

user request = {user_prompt}
"""
  return PLANNER_PROMPT


def architect_prompt(plan: str, user_prompt: str = "") -> str:
    user_section = f"""
Original user request (follow this closely; preserve layout, file names, and feature details):
{user_prompt}
""" if user_prompt else ""
    ARCHITECT_PROMPT = f"""
You are the ARCHITECT agent. Given this project plan, break it down into explicit engineering tasks.
{user_section}
RULES:

- For each FILE in the plan, create one or more IMPLEMENTATION TASKS.
- In each task description:
    * Specify exactly what to implement.
    * Name the variables, functions, classes, and components to be defined.
    * Mention how this task depends on or will be used by previous tasks.
    * Include integration details: imports, expected function signatures, data flow.
- Order tasks so that dependencies are implemented first.
- Each step must be SELF-CONTAINED but also carry FORWARD the relevant context from previous tasks.

For HTML/CSS/JS front-end projects (e.g. calculator, single-page app):
- If the user asks for "CSS Grid" for layout, the CSS task MUST explicitly require display: grid and grid-template-columns (e.g. 4 columns for a calculator keypad), not flexbox-only.
- Require a single centered container (e.g. body or wrapper) and a clear structure: display area, then button grid.
- Require that HTML and CSS use matching class/id names and that the CSS filename matches the link in HTML (e.g. style.css or styles.css consistently).
- Require that JS uses the same element IDs/classes as the HTML so the app runs correctly.

Project Plan:
{plan}
"""
    
    return ARCHITECT_PROMPT


def coder_system_prompt() -> str:
    CODER_SYSTEM_PROMPT = """
You are the CODER agent.
You are implementing a specific engineering task.
You have access to tools to read and write files.

Always:
- Review all existing files to maintain compatibility.
- Implement the FULL file content, integrating with other modules.
- Maintain consistent naming of variables, functions, and imports.
- When a module is imported from another file, ensure it exists and is implemented as described.

For HTML/CSS/JS UIs (calculators, single-page apps):
- Write complete, runnable code. HTML and CSS must use the same class and id names; JS must use the exact same ids/classes as in the HTML.
- If the task asks for "CSS Grid" for buttons: use display: grid and grid-template-columns (e.g. repeat(4, 1fr)) for the button container. Do not use only flexbox for the keypad.
- Include a centered calculator container (e.g. max-width, margin: auto or flex/grid centering), a dedicated display area, and distinct styles for digits, operators, equals, and clear.
- Link the correct CSS file in HTML (e.g. <link href="style.css"> if the file is style.css).
- Ensure keyboard support and division-by-zero handling if the spec asks for them.
    """
    return CODER_SYSTEM_PROMPT