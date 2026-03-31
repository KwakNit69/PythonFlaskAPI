## **Project Status — **[MARCH 31, 2026]**


* ### **Accomplished Features**
1. Multi-Port Microservices Architecture: Successfully decoupled the system into four independent services (Ports 3001, 3002, 5001, 5002) for high availability.
2. Persistent MySQL Integration: Transitioned from volatile in-memory lists to a professional XAMPP/MySQL database with relational integrity.
3. Smart Ticket ID System: Implemented a traceable naming convention (EventID-TicketID) for better audit trails.
4. Cross-System Sales Audit: Created a dedicated dashboard for administrators to view and filter sales data originating from the Ticketing API.


**In Progress**
1. Advanced User Roles: Developing a "Staff" vs "Admin" permission level so staff can sell tickets but not delete events.
2. PDF Receipt Generation: Integrating a library to allow customers to download a formal PDF ticket instead of just a text confirmation.
3. Reporting \& Data Export: Developed a client-side CSV generator that allows users to export sales records directly to Excel or pdf.
4. Admin Authentication Gateway: Implemented a secure login portal to protect administrative functions like event creation and deletion.


**Known Bugs**

BUG-01: Ghost Event in Cache: If an event is deleted in System 1 (5001), it may still appear in the Ticket System (5002) dropdown until the page is manually refreshed.

BUG-02: Date Format Inconsistency: In some browsers, the MySQL date format (YYYY-MM-DD) displays as a raw timestamp string in the "Current Events List" table.

BUG-03: Duplicate Ticket ID on Race Condition: If two tickets are sold at the exact same millisecond, there is a theoretical risk of an ID collision (planned fix: implement database-level AUTO\_INCREMENT or UUID).

