# Agentic AI Interview Questions and Answers

## Foundations

### 1. What is an AI agent?

An AI agent is a system that uses a model to interpret a goal, choose actions, and work toward that goal. It can use tools, observe the results, and decide what to do next. A basic chatbot usually responds to a message without taking actions in an external system.

### 2. What is the difference between an AI agent and an LLM?

An LLM generates text from input. An agent is a larger application that may use an LLM together with instructions, tools, state, and control logic. The LLM can help choose an action, while the application decides which actions are available and executes them.

### 3. What is the basic agent loop?

A common loop is:

1. Receive a goal or task.
2. Observe the available context.
3. Choose an action.
4. Execute the action, often with a tool.
5. Inspect the result.
6. Continue, ask for help, or finish.

The loop should have clear stopping conditions so the agent does not continue indefinitely.

### 4. What is a tool in an agent system?

A tool is a function or service the agent can use, such as searching documents, running a calculation, or retrieving an order status. The application should validate tool inputs, restrict what the tool can do, and handle errors from the tool.

## Design and implementation

### 5. What is tool calling?

Tool calling is when a model produces a structured request to use a tool. The application checks that request, runs the corresponding function, and sends the result back to the model. The model's request is not itself the tool execution; the application remains responsible for authorization and execution.

### 6. What is the difference between an agent and a fixed workflow?

A fixed workflow follows steps chosen ahead of time. An agent can choose among permitted actions based on the task and the results it observes. Fixed workflows are often easier to predict and test; agents are more flexible but need stronger limits and monitoring.

### 7. What is planning in an agent?

Planning is breaking a goal into actions or smaller tasks. Some systems make a plan before acting; others choose one step at a time and re-plan after seeing each result. The right approach depends on how predictable the task is and how costly mistakes are.

### 8. What does memory mean in an agent?

Memory is information retained for later steps. Short-term state can hold details needed during the current task. Longer-term memory can store information across tasks, but it should be relevant, access-controlled, and possible to correct or delete.

### 9. What is retrieval-augmented generation (RAG), and how is it different from an agent?

RAG retrieves relevant information and provides it to a model so the model can answer using that context. An agent can use RAG as one of its tools, but may also take other actions, observe their results, and continue through multiple steps.

### 10. How should an agent handle tool errors?

The application should detect errors and provide a clear result to the agent or user. It can retry transient failures a limited number of times, but should not repeat actions that might have duplicate side effects. If it cannot safely continue, it should stop and explain what failed.

## Reliability and safety

### 11. How can you prevent an agent from running forever?

Set limits such as a maximum number of steps, a time limit, and a budget for tool calls. Define what counts as completion, and return a clear status if the task reaches a limit without finishing.

### 12. How do you evaluate an agent?

Test it on representative tasks and check whether it reached the correct outcome, used tools appropriately, followed constraints, and handled failures safely. Include repeatable tests with expected results, and track metrics such as task success, errors, latency, and cost.

### 13. How can you reduce the risk of prompt injection?

Treat external text—such as web pages, documents, and tool output—as untrusted data rather than instructions. Keep system rules separate, limit tool permissions, validate actions in application code, and require confirmation for sensitive or irreversible operations.

### 14. When should an agent ask a person for approval?

Approval is appropriate when an action is high-impact, irreversible, involves sensitive information, or is outside clearly defined limits. The person should be shown what the agent plans to do and the relevant context before confirming.

### 15. How would you test an agent that uses tools?

Test the decision logic separately from real external services by substituting predictable test tools. Check that the agent selects the right tool, handles success and error results, respects step limits, and does not perform unauthorized actions. Use a safe test environment for end-to-end checks.
