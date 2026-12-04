# Shipment Summary

This project reads `orders.csv` and creates a shipment report. It totals shipped revenue for each warehouse, counts pending and cancelled orders, and identifies the warehouse with the most pending orders.

## How to open the page

1. Keep all five project files together in the same folder.
2. Publish the folder with GitHub Pages, or open `index.html` through a local web server.
3. Make sure you have an internet connection so the page can load Pyodide.
4. Press **Run the summary** to see the report.
5. Press **Download summary.txt** to save the report after it has run.

The page runs Python in your browser using Pyodide.

## How to change the order data

Open `orders.csv` in a text editor or spreadsheet program. Keep the column names in the first row:

`order_id,warehouse,item,quantity,unit_price,status`

Add, edit, or remove rows below the header. Use `Shipped`, `Pending`, or `Cancelled` for the status. Save the file as `orders.csv` in the same folder, then refresh the page.
