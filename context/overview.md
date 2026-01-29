This BurcherBuild (BB) a webapp designed to help manage a construction project. 

Its main goals include.

1. Help the project manager track what has happened on the project.
2. Help the project manager plan and communicate the schedule. 
3. Track the budget and expected costs for the project.

This app will primarily have 1 main page where all the information is shown in different sections (overview, files, daily logs, schedules, budget) Some sections will only be
visiable to the owner. All the sections except the log are markdown textfiles that get updated by ai interpreting the users intent. 


1. A main webpage to present the information. 
2. An email address where files can be sent and instructions for updates can be made. 
3. Authentication will be email based. 


How updates are made. 

A user request will be given to an orcestration agent that will determine the next steps to make. 

Each section will have its own agent that defines how the agent should update the section. Here are the agents for each section. 

1. ProjectScheduler - Responsible for answering questions about the project schedule and updating it. 
2. Project Budgeter - Updates the budget and answers budget related questions. 
3. BidManager - Collects and compares bids for different aspects of the projects. 
3. MaterialsCoordinator - Tracks materials needed and their delivery date. 


To make this work we need data structures that are easy to update with LLM agents. Here are the current suggestions.

Project Quantities. 
A text document with a list of all the quantities of the building like slab on grade (sf), 6" drain pipe, 

Schedule Data Format: 
A json format that gives a start date, end date, relevant parties, description of task to be completed, tasks this is dependant on (can't start before)

Budget
A json format that has the task name, total labor cost, total material cost, total cost, paid status, expected pay date.

Overview
This is just a markdown document that gives an overview of the project.  


User updates could be something like. 

Bob (excavation company) sends a project bid for the excavation work to the PM.  >> BB should call the BidManager agent to record the new bid for excavation scope of work. 
PM sends email to log that the concrete was poured for the slab today. >> BB records a log that the contrete was poured for the slab. 
PM sends email the the Mechanical contractor is not availible until Dec. >> BB updates the schedule to reflet these changes. 


