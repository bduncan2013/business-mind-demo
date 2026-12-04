# int-006 — Jackie, Procore Administrator (ROLE-PLAYED by Bill; fictional company, answers from his Procore experience)
Date: 2026-12-01 · Interviewer: agent (INTERVIEWER.md) · read-back pending

**Agent:** What's your role with Procore at ABC NuCo? Administer, configure, or mainly report?
**Jackie:** I am the administrator. I came in at the tail end of its implementation and have taken it from there.
**Agent:** Which Procore tools do project teams actually use, and which are reliable vs patchy?
**Jackie:** Based on roles the project teams use prime contracts, prime change orders, budgets along with budget changes, subcontractor work orders for construction and purchase orders for equipment and assets. All of these are also set through workflows for approvals based on dollar amounts.

**Agent:** Which budget view do people use to report on a project, who set it up, what columns, and what does "Projected Costs" include?
**Jackie:** We have a couple that we use that were set up by the implementation team. I think they use the default view when reporting up but I would need to confirm.
**Agent:** Change events didn't come up. Are they used, and how do they relate to prime change orders and budget changes?
**Jackie:** Yeah I forgot those we will use those for Prime contracts if we need to move money from one budget code to another or if during construction unforeseen things come up for an already approved commitment.

**Agent:** For a work order or PO: what statuses, at which does money count as committed, who creates it, how soon after the deal?
**Jackie:** it can have pending review, out for signature, approved and void. The money is only commited once it is full approved. Our admin teams create the work orders and procurement writes the purchase orders for the most part. They support one another if things are busy. The budget gets created initially by estimating, which then hands it off for bidding then gets finialized by finiance and Operations. This usually take 3-4 weeks sometime longer based on the project size.
**Agent:** Is Procore connected to NetSuite, and how does a project get its number in each?
**Jackie:** Procore is tied to Netsuite through an integration. Project numbers are assigned once we have funding for the project. This starts in Procore and once a number is assigned it syncs to NetSuite. We try to keep the number throughout the projects life cycle but if it gets changed we manually change it in both systems to keep thing moving.

**Agent:** What does the Procore–NetSuite integration sync beyond project number? Direction, frequency, owner?
**Jackie:** We have customers, vendors,, commitments, commitment change orders, and commitment invoices go Procore to NetSuite. Prime Contracts, Prime Change orders and Direct costs go NetSuite to Procore. We have a cross reference table that consolidates cost codes to GL accounts. Finance does not want all the project level detail messing up accounting. That table is maintained in a database maintained by the data team.
**Agent:** When Procore and NetSuite disagree, how does anyone find out, and who looks into it?
**Jackie:** That ussually comes up during invoicing and the PMs and admins comb back through the records.

**Agent:** If a PM or exec asks for cost to date, which number do they pull from Procore, and does anyone use a different one?
**Jackie:** PMs are strictly in Procore so they would go to their budget and pull cost to date. Depending on the exec they would most likely have finance pull a wip from Netsuite and tailor it for the exec request.
**Agent:** Direct costs come into Procore from NetSuite. How often, and closed periods only or open ones too?
**Jackie:** They come in daily via a Journal entry from NetSuite. They end up being random purchases for the project along with payroll costs.

**Agent:** Do PMs or admins keep spreadsheets next to Procore? Who maintains them?
**Jackie:** Yes they all still do. Most track deliveries some export commitments out of Procore and report from their excel files. Really kind of a mess if you ask me. It is hard to get everyone on the same page.
**Agent:** What questions take too long or have given wrong numbers? What would you want an agent to answer?
**Jackie:** Maybe the biggest one I see is having an agent tell the PM how the project is going from a numbers perspective. cost- to-date, cost-to-complete, projected budget over runs, delivery delays. They need that help
