# Day 4: Multi-Step Planning Agent

## Objective
To design an agent capable of solving multi-step problems using planning and sequential execution.

## Approach
The agent generates a plan based on user input and executes each step in order.

## Components
- planner_agent.py → main execution
- tool_bank.py → functional tools
- planner_logic.py → step planner

## Features
- Task decomposition
- Sequential execution
- Intermediate outputs
- Final summarized result

## Example
Input: Find average of 5, 10, 15 and summarize  
Steps:
1. Extract numbers  
2. Compute average  
3. Summarize result  

## Pipeline
Input → Planning → Execution → Output

## Learning Outcome
- Planning-based agent design  
- Multi-step reasoning  
- Modular execution pipeline  