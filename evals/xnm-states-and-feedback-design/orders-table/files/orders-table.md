# Orders table (web app) – only this state is designed
Columns: Order, Customer, Total, Status, Updated. 12 rows of sample data. Filters: status, date. Row action: Cancel order (irreversible once shipped). Export CSV button (large exports take about 40 seconds on the server). Data comes from two services: orders and payments; payments is sometimes down. Viewers can see orders but may not cancel.
