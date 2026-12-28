# Sprint Plans — AutoCare

The assignment requests two sprints, each lasting two weeks. The dates below are an example schedule; enter the team's actual start and finish dates before submission.

## Scrum team

| Scrum responsibility | Team member | Main responsibility |
|---|---|---|
| Product Owner | [Name] | Own product goal and backlog; clarify priorities and accept completed stories. |
| Scrum Master | [Name] | Facilitate Scrum events, remove blockers and help the team follow Scrum practices. |
| Developer 1 | [Name] | Backend, database and authentication. |
| Developer 2 | [Name] | Frontend, UI and customer workflows. |
| Developer 3 | [Name] | Machine-learning feature and integration. |
| Developer 4 (if available) | [Name] | Booking, notifications, testing and documentation. |

For a four-member team, combine one development responsibility with either frontend or testing. Keep Product Owner and Scrum Master responsibilities clear; one person may support development as agreed by the team.

## Sprint 1 — Customer foundation and vehicle records

**Duration:** Two weeks (10 working days)  
**Sprint goal:** A customer can create an account, sign in and maintain a vehicle profile with service-history records.  
**Selected stories:** US-01, US-02, US-03, US-04, US-05.  
**Planned effort:** 19 story points (team should re-estimate after discussing capacity).

| Work item | Tasks | Suggested owner | Target |
|---|---|---|---|
| Project setup | Agree scope, repository, UI style, database design and Definition of Done. | Whole team / Scrum Master | Days 1–2 |
| Authentication | Registration form, validation, password hashing, login/logout and protected pages. | Developer 1 | Days 2–5 |
| Database | Users, cars and service-record tables; foreign keys and seed data. | Developer 1 | Days 2–5 |
| Vehicle UI | Dashboard, add vehicle, vehicle list and detail page. | Developer 2 | Days 3–7 |
| Service history | Add completed service form and validate date/odometer. | Developers 1 + 2 | Days 6–8 |
| Testing and demo | Test registration, login, ownership and vehicle/history validation; prepare review demo. | Whole team | Days 9–10 |

### Sprint 1 daily Scrum focus

Each working day, each member briefly shares: (1) progress towards the Sprint Goal, (2) next work, and (3) blockers. Keep the Daily Scrum time-boxed to 15 minutes and update the task board afterwards.

### Sprint 1 review

Demonstrate a new customer registration, sign-in, vehicle creation, vehicle list and adding a completed service record. Ask the Product Owner/stakeholders whether the data captured is sufficient for maintenance recommendations. Record feedback as backlog changes.

### Sprint 1 exit checks

- User can register, sign in and sign out.
- Customer cannot view another customer's vehicle by changing a URL.
- Vehicle details persist after restarting the application.
- Service-history date and odometer validation work.
- Product Backlog is updated based on review feedback.

## Sprint 2 — AI recommendations and service booking

**Duration:** Two weeks (10 working days)  
**Sprint goal:** A customer can see AI maintenance suggestions, request an available service appointment and receive status notifications; an administrator can manage the request.  
**Selected stories:** US-06 to US-13.  
**Planned effort:** 35 story points; reduce scope if this exceeds the team's actual capacity.

| Work item | Tasks | Suggested owner | Target |
|---|---|---|---|
| AI dataset/model | Generate illustrative labelled data; train/evaluate a scikit-learn classifier per service; document limitations. | Developer 3 | Days 1–4 |
| AI integration | Connect vehicle/history features to model; show due probability, recommendation and reason. | Developer 3 + Developer 1 | Days 4–6 |
| Service catalogue | Display available maintenance packages and prices clearly marked as illustrative. | Developer 2 | Days 2–4 |
| Booking workflow | Generate future slots, check availability, validate request and save booking. | Developer 1 + Developer 2 | Days 4–7 |
| Notifications | Create booking/status notifications and upcoming appointment reminders. | Developer 1 | Days 6–8 |
| Admin workflow | Admin dashboard, booking table, status updates and access restriction. | Developer 2 + Developer 4 | Days 6–8 |
| Integration testing | Test complete customer-to-admin workflow, validation, duplicate slot attempts and responsive UI. | Whole team | Days 8–9 |
| Review preparation | Fix high-priority defects; demo AI, booking and status update; finalise docs. | Whole team | Day 10 |

### Sprint 2 review

Demonstrate an existing customer vehicle, add a service record, open AI recommendations, book a slot, sign in as admin, confirm the booking, and return to the customer account to view the notification. Present the AI dataset, features and limitations.

### Sprint 2 exit checks

- AI model trains from the bundled CSV and returns results for each service category.
- Recommendations show input context and a visible educational-use warning.
- A slot already occupied at the same centre/date/time cannot be booked again.
- Customer cannot update another customer's booking or access the admin dashboard.
- Admin status changes create a customer notification.
- Both sprint retrospective records and final documentation are reviewed.

## Scrum event cadence

| Event | When | Purpose / output |
|---|---|---|
| Sprint Planning | First day of each sprint | Agree Sprint Goal, selected stories and task plan. |
| Daily Scrum | Each working day | Inspect progress and adapt the plan. |
| Sprint Review | Last day of each sprint | Demonstrate the increment; gather stakeholder feedback; adapt backlog. |
| Sprint Retrospective | After each review | Agree one or more practical improvements for the next sprint. |

The Scrum Master records decisions, blockers and action owners. The Product Owner keeps the backlog ordered. The Development Team owns estimates and how to deliver the increment.
