**-----Fully Implemented Modules-----**

**Event Management Module (System A):**

* Full CRUD (Create, Read, Delete) operations.
* Automatic ID generation logic (TE001 - T002).
* Real-time data broadcasting via Port 5001.
* User Authentication: A login system for administrators is planned for the final phase.
* Database Persistence: Integration with a SQL database is implemented.
* Reporting Dashboard: Exporting ticket sales to PDF or Excel is added.


**Ticketing System Module (System B):**

* Automated Ticket ID generation (T001 - T002).
* Buyer information capture and storage.
* Automatic event-linkage via dropdown selection.
* Ticket Layout that can be exported to png or pdf added.

**Integration & Synchronization Bridge:**

* Success: Automatic slot deduction (inventory control) works between servers.
* Success: Real-time validation (Server B queries Server A before issuing tickets).
* Success: Cross-Origin Resource Sharing (CORS) implemented for browser communication.


**Pending / Future Modules (Planned Features)**
* OPEN FOR FEATURE SUGGESTIONS FOR FUTURE UPDATES 
* 


<<<<<<< HEAD
Known Bugs

* BUG-01: Ghost Event in Cache: If an event is deleted in System 1 (5001), it may still appear in the Ticket System (5002) dropdown until the page is manually refreshed.
* BUG-02: Date Format Inconsistency: In some browsers, the MySQL date format (YYYY-MM-DD) displays as a raw timestamp string in the "Current Events List" table.
* BUG-03: Duplicate Ticket ID on Race Condition: If two tickets are sold at the exact same millisecond, there is a theoretical risk of an ID collision (planned fix: implement database-level AUTO_INCREMENT or UUID).
=======
**Known Bugs**

* BUG-01: Ghost Event in Cache: If an event is deleted in System 1 (5001), it may still appear in the Ticket System (5002) dropdown until the page is manually refreshed.
* BUG-02: Date Format Inconsistency: In some browsers, the MySQL date format (YYYY-MM-DD) displays as a raw timestamp string in the "Current Events List" table.
* BUG-03: Duplicate Ticket ID on Race Condition: If two tickets are sold at the exact same millisecond, there is a theoretical risk of an ID collision (planned fix: implement database-level AUTO_INCREMENT or UUID).

>>>>>>> 048292ecbd2b0702e016d4536e0dc3c6a814f982
