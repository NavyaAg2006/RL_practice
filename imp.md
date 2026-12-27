# Important Notes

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