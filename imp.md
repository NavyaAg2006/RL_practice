# Important Notes

---
## Huggingface Deep RL Course
### UNIT 1

- The goal of any RL agent is to maximize its *expected cumulative reward* (also called *expected return*)
- Discounting is the idea that a reward you get in the future is worth a little less than a reward you can get right now as they are more likely to happen as they are more predictable.
- Gamma is a number between 0 and 1 that controls how much we care about future rewards compared to immediate rewards.
- There are two ways to find your optimal policy:  
By training your policy directly: **policy-based methods**.  (a policy at a given stage will always return the same action)  
![Screenshot 2026-12-27 at 11.35.47 PM.png](Screenshot%202026-12-27%20at%2011.35.47%E2%80%AFPM.png)  
By training a value function that tells us the expected return the agent will get at each state and use this function to define our policy: **value-based methods**.
![Screenshot 2026-12-26 at 6.12.00 PM.png](Screenshot%202026-12-26%20at%206.12.00%E2%80%AFPM.png)  

- *Markov Property* : action taken by agent is conditional on present state and is independent of past states and actions.

---

## Tool calling guides
### OpenAI

**Tool Calling – Basic Terminology:**

- **Tool:** Functionality made available to the model (e.g., `get_weather`).
- **Tool call:** Model's request to use a tool, including required arguments.
- **Tool call output:** Result returned by the tool to the model, linked using `call_id`.
- **Function:** A type of tool defined using a JSON schema, allowing the model to pass data to your application code.

**Basic flow:** Tool definition → Model generates tool call → Application executes tool → Result returned to model → Final response.

**Tool search:** If you need to give the model access to a large ecosystem of tools, you can defer loading some or all of those tools with tool_search. The tool_search tool lets the model search for relevant tools, add them to the model context, and then use them.

---
- *tool_choice* parameter: Auto, required, forced(tool_choice: {"type": "function", "name": "get_weather"}), allowed tools.  
- *parallel function calling* : The model may choose to call multiple functions in a single turn. You can prevent this by setting parallel_tool_calls to false, which ensures exactly zero or one tool is called.  
- *Strict mode* : Setting strict to true will ensure function calls reliably adhere to the function schema, instead of being best effort.
  - requirements:
    - additionalProperties must be set to false for each object in the parameters.
    - All fields in properties must be marked as required.
- *Streaming* : receiving the model's response piece by piece. It can be used to show progress while the model is generating a function call.
  - model's response is received in **chunks**. 
  - the new info received is called **delta**. 
  - all are stringed to call the function, this is called **accumulation**.

---