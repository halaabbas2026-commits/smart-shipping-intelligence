# Smart Shipping Intelligence System (Python)

This class project is a fictional, rule-based shipping operations and customer complaints system. It does **not** connect to any real shipping company, and its prioritization is not trained AI.

## Project files
- `Smart_Shipping_V1.py` — original tested reporting-only project.
- `Smart_Shipping_V2.py` — extended project with shipment management, complaints, priority scoring, KPIs, recommendations, and an interactive menu.
- `Smart_Shipping_V2_sample_output.txt` — example output captured from V2 in demo mode.

## W3Schools: demo mode (recommended first)
1. Go to https://www.w3schools.com/python/python_compiler.asp and open the online compiler editor.
2. Open `Smart_Shipping_V2.py` using Notepad on Windows. Press Ctrl+A, then Ctrl+C.
3. In the editor on the left, press Ctrl+A then Ctrl+V. Click **Run**.
4. The code is set to `DEMO_MODE = True`. It reports sample shipping statistics, prioritizes complaints, adds a sample shipment, and registers a sample complaint automatically.

## W3Schools: menu mode
1. Change the near-top setting to `DEMO_MODE = False`.
2. Open the compiler's **Input** tab. Supply each input value on a new line, **before** pressing Run.
3. For example, this sequence tracks a shipment, shows KPIs, and quits:

```text
2
SH102
7
0
```

4. To test registering a complaint and reviewing ranked complaints:

```text
5
SH102
Late Delivery
2
6
0
```

5. The menu supports:
   - 1 View shipments; 2 Track shipment; 3 Add shipment; 4 Update status;
   - 5 Register complaint; 6 Analyze complaints; 7 View KPIs;
   - 8 Management recommendations; 9 Resolve complaint; 0 Exit.

## Running with Python on Windows (optional)
In a terminal where Python is installed, navigate to the folder and run:

```text
python Smart_Shipping_V2.py
```

Set `DEMO_MODE = False` to type menu answers one at a time interactively in a terminal.

## Key business KPIs
- On-time delivery rate = on-time delivered shipments / all delivered shipments × 100.
- Active overdue rate = overdue undelivered shipments / undelivered shipments × 100.
- Complaint-linked shipment rate = distinct shipments with recorded complaints / all shipments × 100.
- Total listed fees = sum of the shipment fee values (not confirmed revenue).

## Important scope note
The records are stored in memory; data added during one run is not automatically saved to disk. The script's sample data reappears on the next run. The initial demo includes 6 shipments and 4 complaints. Dates are relative to the day of execution.
